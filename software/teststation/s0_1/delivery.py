"""Pure synthetic reconciliation for immutable reports and delivery attempts.

This module validates record relationships only. It does not persist records,
communicate with a printer, schedule retries, or infer physical print success.
"""

from copy import deepcopy
from dataclasses import dataclass
import re
from typing import Any


REPORT_OUTCOMES = frozenset({"PASS", "FAIL", "INDETERMINATE", "NOT_RUN", "BLOCKED"})
DELIVERY_STATUSES = frozenset({"PRINTED", "FAILED", "UNCERTAIN", "REPRINT_REQUESTED"})
DIAGNOSTIC_CONFIDENCE = frozenset({"CONFIRMED", "SUPPORTED", "HYPOTHESIS", "UNKNOWN"})


@dataclass(frozen=True)
class DeliveryIssue:
    code: str
    path: str
    detail: str


@dataclass(frozen=True)
class DeliveryReconciliation:
    attempts: tuple[dict[str, Any], ...]
    issues: tuple[DeliveryIssue, ...]

    @property
    def valid(self) -> bool:
        return not self.issues


def reconcile_delivery_attempts(
    report_snapshots: list[dict[str, Any]],
    delivery_attempts: list[dict[str, Any]],
) -> DeliveryReconciliation:
    """Deduplicate exact replays and validate report/delivery identity invariants.

    Attempt ordering is defined by positive integer attempt_number; wall-clock
    timestamps and their quality are never used to order attempts. A delivery_id
    is globally bound to one report_id in this S0.1 contract.
    """
    issues: list[DeliveryIssue] = []
    if not isinstance(report_snapshots, list):
        return DeliveryReconciliation((), (
            DeliveryIssue("S0_DELIVERY_INPUT_INVALID", "$.reports", "reports must be a list"),
        ))
    if not isinstance(delivery_attempts, list):
        return DeliveryReconciliation((), (
            DeliveryIssue("S0_DELIVERY_INPUT_INVALID", "$.attempts", "attempts must be a list"),
        ))

    reports: dict[str, dict[str, Any]] = {}
    ambiguous_reports: set[str] = set()
    for index, report in enumerate(report_snapshots):
        path = f"$.reports[{index}]"
        if not isinstance(report, dict) or report.get("record_type") != "ReportSnapshot":
            issues.append(DeliveryIssue("S0_DELIVERY_REPORT_INVALID", path, "expected ReportSnapshot object"))
            continue
        report_id = report.get("report_id")
        if not isinstance(report_id, str) or not report_id:
            issues.append(DeliveryIssue("S0_DELIVERY_REPORT_INVALID", path + ".report_id", "report_id must be a non-empty string"))
            continue
        outcome = report.get("outcome")
        digest = report.get("report_digest")
        confidence = report.get("diagnostic_confidence")
        if (
            not isinstance(outcome, str)
            or outcome not in REPORT_OUTCOMES
            or not isinstance(digest, str)
            or re.fullmatch(r"[0-9a-f]{64}", digest) is None
        ):
            issues.append(DeliveryIssue(
                "S0_DELIVERY_REPORT_INVALID",
                path,
                "report outcome or digest is invalid; report_digest must be 64 lowercase hexadecimal characters",
            ))
            continue
        if not isinstance(confidence, str) or confidence not in DIAGNOSTIC_CONFIDENCE:
            issues.append(DeliveryIssue("S0_DELIVERY_REPORT_INVALID", path, "diagnostic confidence is invalid"))
            continue
        previous = reports.get(report_id)
        if previous is not None and previous != report:
            ambiguous_reports.add(report_id)
            issues.append(DeliveryIssue("S0_DELIVERY_REPORT_AMBIGUOUS", path + ".report_id", report_id))
        elif previous is None:
            reports[report_id] = deepcopy(report)

    unique_attempts: dict[str, dict[str, Any]] = {}
    for index, attempt in enumerate(delivery_attempts):
        path = f"$.attempts[{index}]"
        if not isinstance(attempt, dict) or attempt.get("record_type") != "DeliveryAttempt":
            issues.append(DeliveryIssue("S0_DELIVERY_ATTEMPT_INVALID", path, "expected DeliveryAttempt object"))
            continue
        record_id = attempt.get("record_id")
        if not isinstance(record_id, str) or not record_id:
            issues.append(DeliveryIssue("S0_DELIVERY_ATTEMPT_INVALID", path + ".record_id", "record_id must be a non-empty string"))
            continue
        previous = unique_attempts.get(record_id)
        if previous is not None:
            if previous != attempt:
                issues.append(DeliveryIssue("S0_DELIVERY_ATTEMPT_CONFLICT", path + ".record_id", record_id))
            continue

        delivery_id = attempt.get("delivery_id")
        report_id = attempt.get("report_id")
        attempt_number = attempt.get("attempt_number")
        status = attempt.get("status")
        if not isinstance(delivery_id, str) or not delivery_id:
            issues.append(DeliveryIssue("S0_DELIVERY_ATTEMPT_INVALID", path + ".delivery_id", "delivery_id must be a non-empty string"))
            continue
        if not isinstance(report_id, str) or not report_id:
            issues.append(DeliveryIssue("S0_DELIVERY_ATTEMPT_INVALID", path + ".report_id", "report_id must be a non-empty string"))
            continue
        if isinstance(attempt_number, bool) or not isinstance(attempt_number, int) or attempt_number < 1:
            issues.append(DeliveryIssue("S0_DELIVERY_ATTEMPT_INVALID", path + ".attempt_number", "attempt_number must be a positive integer"))
            continue
        if not isinstance(status, str) or status not in DELIVERY_STATUSES:
            issues.append(DeliveryIssue("S0_DELIVERY_ATTEMPT_INVALID", path + ".status", "unknown delivery status"))
            continue
        if report_id in ambiguous_reports:
            issues.append(DeliveryIssue("S0_DELIVERY_REPORT_AMBIGUOUS", path + ".report_id", report_id))
            continue
        if report_id not in reports:
            issues.append(DeliveryIssue("S0_DELIVERY_REPORT_MISSING", path + ".report_id", report_id))
            continue
        unique_attempts[record_id] = deepcopy(attempt)

    delivery_report: dict[str, str] = {}
    grouped: dict[str, list[dict[str, Any]]] = {}
    for item in unique_attempts.values():
        delivery_id = item["delivery_id"]
        report_id = item["report_id"]
        bound_report = delivery_report.get(delivery_id)
        if bound_report is not None and bound_report != report_id:
            issues.append(DeliveryIssue(
                "S0_DELIVERY_ID_AMBIGUOUS",
                "$.attempts",
                f"delivery_id {delivery_id!r} is bound to multiple reports",
            ))
            continue
        delivery_report[delivery_id] = report_id
        grouped.setdefault(delivery_id, []).append(item)

    accepted: list[dict[str, Any]] = []
    for delivery_id in sorted(grouped):
        items = sorted(grouped[delivery_id], key=lambda item: (item["attempt_number"], item["record_id"]))
        seen_numbers: set[int] = set()
        for item in items:
            number = item["attempt_number"]
            if number in seen_numbers:
                issues.append(DeliveryIssue(
                    "S0_DELIVERY_ATTEMPT_NUMBER_CONFLICT",
                    "$.attempts",
                    f"delivery_id {delivery_id!r} repeats attempt_number {number}",
                ))
                continue
            seen_numbers.add(number)
            # Status is preserved verbatim. UNCERTAIN is never promoted to PRINTED.
            accepted.append(deepcopy(item))

    # Reconciliation is atomic at the public boundary: never expose a usable-looking
    # partial subset when any report or attempt relationship is invalid.
    return DeliveryReconciliation(tuple(accepted) if not issues else (), tuple(issues))
