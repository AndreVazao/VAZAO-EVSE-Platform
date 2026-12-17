"""Strict schema and cross-record validation; malformed JSON values return issues."""

from dataclasses import dataclass
from pathlib import Path
import json

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[3]
SCHEMA_ROOT = ROOT / "schemas" / "teststation" / "s0_1"


@dataclass(frozen=True)
class ValidationIssue:
    code: str
    path: str
    detail: str


def _load_registry():
    return json.loads((SCHEMA_ROOT / "registry.json").read_text(encoding="utf-8"))


def _load_schema(record_type):
    manifest = json.loads((SCHEMA_ROOT / "records" / "manifest.json").read_text(encoding="utf-8"))
    item = manifest["records"].get(record_type)
    if item is None:
        return None
    return json.loads((SCHEMA_ROOT / item["schema_path"]).read_text(encoding="utf-8"))


def validate_snapshot(records):
    """Return ValidationIssue entries for malformed values; never dereference malformed references."""
    issues = []
    if not isinstance(records, list):
        return [ValidationIssue("S0_SCHEMA_INVALID", "$", "snapshot must be a list")]

    try:
        registry = _load_registry()
    except (OSError, ValueError, TypeError, KeyError) as exc:
        return [ValidationIssue("S0_SCHEMA_INVALID", "$", f"schema registry unavailable: {type(exc).__name__}")]

    seen = set()
    ids_by_type = {}
    valid_records = []

    for index, record in enumerate(records):
        path = f"$[{index}]"
        if not isinstance(record, dict):
            issues.append(ValidationIssue("S0_SCHEMA_INVALID", path, "record must be an object"))
            continue

        record_type = record.get("record_type")
        if not isinstance(record_type, str) or record_type not in registry["records"]:
            issues.append(ValidationIssue("S0_UNKNOWN_RECORD_TYPE", path, str(record_type)))
            continue
        if record.get("schema_version") not in registry["records"][record_type]:
            issues.append(ValidationIssue("S0_UNKNOWN_SCHEMA_VERSION", path + "/schema_version", str(record.get("schema_version"))))
            continue

        try:
            schema = _load_schema(record_type)
            validator = Draft202012Validator(schema)
            errors = sorted(validator.iter_errors(record), key=lambda error: list(map(str, error.absolute_path)))
            for error in errors:
                loc = path + "".join(f"/{part}" for part in error.absolute_path)
                issues.append(ValidationIssue("S0_SCHEMA_INVALID", loc, error.message))
        except (OSError, ValueError, TypeError, KeyError) as exc:
            issues.append(ValidationIssue("S0_SCHEMA_INVALID", path, f"schema validation unavailable: {type(exc).__name__}"))
            continue

        record_id = record.get("record_id")
        if isinstance(record_id, str):
            identity = (record_type, record_id)
            if identity in seen:
                issues.append(ValidationIssue("S0_DUPLICATE_ID", path + "/record_id", str(identity)))
            seen.add(identity)
            ids_by_type.setdefault(record_type, set()).add(record_id)
        valid_records.append((index, record))

    for index, record in valid_records:
        references = record.get("references", [])
        if not isinstance(references, list):
            # The schema issue above is sufficient; do not iterate a malformed container.
            continue
        for ref_index, ref in enumerate(references):
            ref_path = f"$[{index}]/references[{ref_index}]"
            if not isinstance(ref, dict):
                issues.append(ValidationIssue("S0_SCHEMA_INVALID", ref_path, "reference must be an object"))
                continue
            target_type = ref.get("record_type")
            target_id = ref.get("record_id")
            if not isinstance(target_type, str) or not isinstance(target_id, str) or not target_id:
                issues.append(ValidationIssue("S0_SCHEMA_INVALID", ref_path, "reference requires string record_type and non-empty record_id"))
                continue
            if target_id not in ids_by_type.get(target_type, set()):
                issues.append(ValidationIssue("S0_DANGLING_REFERENCE", ref_path, f"{target_type}:{target_id}"))

    return issues
