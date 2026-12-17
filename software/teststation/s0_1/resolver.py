"""Pure deny-first eligibility resolver over caller-captured immutable snapshots."""

from dataclasses import dataclass
from typing import Tuple

from .canonical import digest_record


@dataclass(frozen=True)
class Decision:
    disposition: str
    reason_codes: Tuple[str, ...]
    decided_at: str
    time_quality: str
    input_digest: str
    decision_digest: str


def resolve_snapshot(snapshot, *, decided_at, time_quality):
    """Resolve one operation. No clock, randomness, I/O, network or dispatch."""
    if not isinstance(decided_at, str) or not decided_at.strip() or time_quality not in {"TRUSTED", "DEGRADED", "UNKNOWN"}:
        raise ValueError("S0_DECISION_TIME_INVALID")
    reasons = []
    if not isinstance(snapshot, dict):
        raise TypeError("snapshot must be a captured mapping")
    # Fixed precedence: scope -> readiness -> owner policy -> profile/adapter -> TestPack.
    station = snapshot.get("station") or {}
    operation = snapshot.get("operation") or {}
    if station.get("station_type") not in {"FIELD", "SERVICE", "FACTORY"}:
        reasons.append("S0_SCOPE_UNKNOWN")
    elif operation.get("station_type") != station.get("station_type"):
        reasons.append("S0_SCOPE_MISMATCH")
    if operation.get("access_mode") not in {"ONLINE", "OFFLINE"}:
        reasons.append("S0_SCOPE_UNKNOWN")
    readiness = snapshot.get("readiness") or {}
    if readiness.get("state") != "READY" or readiness.get("blockers"):
        reasons.append("S0_READINESS_BLOCKED")
    authorization = snapshot.get("authorization") or {}
    if authorization.get("policy_status") != "OWNER_APPROVED" or authorization.get("decision") != "ALLOW":
        reasons.append("S0_AUTHORIZATION_UNDECIDED")
    if operation.get("access_mode") == "OFFLINE" and authorization.get("offline_policy_status") != "OWNER_APPROVED":
        reasons.append("S0_OFFLINE_AUTHORIZATION_UNDECIDED")
    if authorization.get("role_matrix_status") != "OWNER_APPROVED" or authorization.get("approval_separation_status") != "OWNER_APPROVED":
        reasons.append("S0_ROLE_APPROVAL_UNDECIDED")
    calibration = snapshot.get("calibration") or {}
    if (calibration.get("acceptance_status") != "OWNER_APPROVED" or calibration.get("issuer_policy_status") != "OWNER_APPROVED" or calibration.get("exception_policy_status") != "OWNER_APPROVED" or calibration.get("state") != "CALIBRATION_VALID"):
        reasons.append("S0_CALIBRATION_ACCEPTANCE_UNDECIDED")
    profile = snapshot.get("dut_profile") or {}
    if profile.get("lifecycle") != "RELEASED":
        reasons.append("S0_DUT_PROFILE_NOT_RELEASED")
    if profile.get("release_policy_status") != "OWNER_APPROVED":
        reasons.append("S0_DUT_RELEASE_POLICY_UNDECIDED")
    session = snapshot.get("session") or {}
    if session.get("aggregate_requested") is True and session.get("aggregation_policy_status") != "OWNER_APPROVED":
        reasons.append("S0_SESSION_AGGREGATION_UNDECIDED")
    adapter = snapshot.get("adapter_fixture") or {}
    if adapter.get("lifecycle") != "RELEASED" or adapter.get("identity_match") is not True:
        reasons.append("S0_ADAPTER_NOT_RELEASED")
    testpack = snapshot.get("testpack") or {}
    allowed_operations = {"SCHEMA_VALIDATE", "REFERENCE_VALIDATE", "PURE_EVALUATE", "REPORT_MODEL_VALIDATE", "DELIVERY_CONTRACT_VALIDATE"}
    operations = testpack.get("operations")
    if testpack.get("descriptor_validated") is not True or not isinstance(operations, list) or not operations or any(item not in allowed_operations for item in operations):
        reasons.append("S0_TESTPACK_NON_EXECUTABLE")
    # S0.1 has no session aggregation contract; this resolver only decides a single operation.
    reasons = tuple(dict.fromkeys(reasons))
    disposition = "DENY" if reasons else "ELIGIBILITY_CANDIDATE_ONLY"
    input_digest = digest_record("ResolverInput", snapshot)
    payload = {
        "schema_version": "1.0.0",
        "disposition": disposition,
        "reason_codes": list(reasons),
        "decided_at": decided_at,
        "time_quality": time_quality,
        "input_digest": input_digest,
    }
    decision_digest = digest_record("ResolverDecision", payload)
    return Decision(disposition, reasons, decided_at, time_quality, input_digest, decision_digest)
