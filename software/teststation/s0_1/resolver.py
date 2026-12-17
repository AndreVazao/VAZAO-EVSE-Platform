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


_SECTIONS = (
    "station", "operation", "readiness", "authorization", "calibration",
    "dut_profile", "adapter_fixture", "testpack", "session", "retention",
)


def _contains_non_json_number(value):
    if isinstance(value, float):
        return True
    if isinstance(value, int) and not isinstance(value, bool):
        return abs(value) > 9007199254740991
    if isinstance(value, dict):
        return any(not isinstance(key, str) or _contains_non_json_number(item) for key, item in value.items())
    if isinstance(value, list):
        return any(_contains_non_json_number(item) for item in value)
    return not (value is None or isinstance(value, (str, bool, int, dict, list)))


def _safe_digest_value(value):
    """Produce deterministic JSON-safe evidence for malformed input without accepting it."""
    if value is None or isinstance(value, (str, bool)):
        return value
    if isinstance(value, int) and not isinstance(value, bool):
        return value if abs(value) <= 9007199254740991 else {"$invalid_type": "unsafe_integer"}
    if isinstance(value, float):
        return {"$invalid_type": "float"}
    if isinstance(value, list):
        return [_safe_digest_value(item) for item in value]
    if isinstance(value, dict):
        pairs = []
        for key, item in value.items():
            safe_key = key if isinstance(key, str) else "$invalid_key:" + type(key).__name__
            pairs.append((safe_key, _safe_digest_value(item)))
        return {key: item for key, item in sorted(pairs, key=lambda pair: pair[0])}
    return {"$invalid_type": type(value).__name__}


def resolve_snapshot(snapshot, *, decided_at, time_quality):
    """Resolve one operation. No clock, randomness, I/O, network, persistence or dispatch."""
    if (not isinstance(decided_at, str) or not decided_at.strip()
            or not isinstance(time_quality, str)
            or time_quality not in {"TRUSTED", "DEGRADED", "UNKNOWN"}):
        raise ValueError("S0_DECISION_TIME_INVALID")

    reasons = []
    if not isinstance(snapshot, dict):
        snapshot = {"$malformed_snapshot": _safe_digest_value(snapshot)}
        reasons.append("S0_INPUT_MALFORMED")
    else:
        if _contains_non_json_number(snapshot):
            reasons.append("S0_INPUT_MALFORMED")
        for key in _SECTIONS:
            if key in snapshot and not isinstance(snapshot[key], dict):
                reasons.append("S0_INPUT_MALFORMED")

    def section(name):
        value = snapshot.get(name)
        return value if isinstance(value, dict) else {}

    # Fixed precedence: input/scope -> readiness -> owner policy -> DUT/adapter -> retention -> TestPack.
    station = section("station")
    operation = section("operation")
    if station.get("station_type") not in {"FIELD", "SERVICE", "FACTORY"}:
        reasons.append("S0_SCOPE_UNKNOWN")
    elif operation.get("station_type") != station.get("station_type"):
        reasons.append("S0_SCOPE_MISMATCH")
    if operation.get("access_mode") not in {"ONLINE", "OFFLINE"}:
        reasons.append("S0_SCOPE_UNKNOWN")

    readiness = section("readiness")
    if readiness.get("state") != "READY" or readiness.get("blockers"):
        reasons.append("S0_READINESS_BLOCKED")

    authorization = section("authorization")
    if authorization.get("policy_status") != "OWNER_APPROVED" or authorization.get("decision") != "ALLOW":
        reasons.append("S0_AUTHORIZATION_UNDECIDED")
    if operation.get("access_mode") == "OFFLINE" and authorization.get("offline_policy_status") != "OWNER_APPROVED":
        reasons.append("S0_OFFLINE_AUTHORIZATION_UNDECIDED")
    if authorization.get("role_matrix_status") != "OWNER_APPROVED" or authorization.get("approval_separation_status") != "OWNER_APPROVED":
        reasons.append("S0_ROLE_APPROVAL_UNDECIDED")

    calibration = section("calibration")
    if (calibration.get("acceptance_status") != "OWNER_APPROVED"
            or calibration.get("issuer_policy_status") != "OWNER_APPROVED"
            or calibration.get("exception_policy_status") != "OWNER_APPROVED"
            or calibration.get("state") != "CALIBRATION_VALID"):
        reasons.append("S0_CALIBRATION_ACCEPTANCE_UNDECIDED")

    profile = section("dut_profile")
    if profile.get("lifecycle") != "RELEASED":
        reasons.append("S0_DUT_PROFILE_NOT_RELEASED")
    if profile.get("release_policy_status") != "OWNER_APPROVED":
        reasons.append("S0_DUT_RELEASE_POLICY_UNDECIDED")
    manufacturer = profile.get("manufacturer")
    requested_manufacturer = operation.get("dut_manufacturer")
    if (not isinstance(manufacturer, str) or not manufacturer.strip()
            or not isinstance(requested_manufacturer, str) or not requested_manufacturer.strip()
            or manufacturer != requested_manufacturer
            or manufacturer.strip().upper() in {"UNKNOWN", "OTHER"}
            or (station.get("station_type") == "FACTORY" and manufacturer != "VAZAO")):
        reasons.append("S0_DUT_MANUFACTURER_SCOPE")

    session = section("session")
    if session.get("aggregate_requested") is True and session.get("aggregation_policy_status") != "OWNER_APPROVED":
        reasons.append("S0_SESSION_AGGREGATION_UNDECIDED")

    adapter = section("adapter_fixture")
    if adapter.get("lifecycle") != "RELEASED" or adapter.get("identity_match") is not True:
        reasons.append("S0_ADAPTER_NOT_RELEASED")

    retention = section("retention")
    if any(key in retention and retention[key] is not False for key in ("retention_requested", "persistence_requested")):
        reasons.append("S0_RETENTION_UNAPPROVED")

    testpack = section("testpack")
    allowed_operations = {"SCHEMA_VALIDATE", "REFERENCE_VALIDATE", "PURE_EVALUATE", "REPORT_MODEL_VALIDATE", "DELIVERY_CONTRACT_VALIDATE"}
    operations = testpack.get("operations")
    if (testpack.get("descriptor_validated") is not True or not isinstance(operations, list)
            or not operations or any(not isinstance(item, str) or item not in allowed_operations for item in operations)):
        reasons.append("S0_TESTPACK_NON_EXECUTABLE")

    reasons = tuple(dict.fromkeys(reasons))
    disposition = "DENY" if reasons else "ELIGIBILITY_CANDIDATE_ONLY"
    digest_input = _safe_digest_value(snapshot) if _contains_non_json_number(snapshot) else snapshot
    try:
        input_digest = digest_record("ResolverInput", digest_input)
    except (TypeError, ValueError):
        input_digest = digest_record("ResolverInputMalformed", {"reason": "S0_INPUT_MALFORMED"})
        if "S0_INPUT_MALFORMED" not in reasons:
            reasons = tuple(dict.fromkeys((*reasons, "S0_INPUT_MALFORMED")))
            disposition = "DENY"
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
