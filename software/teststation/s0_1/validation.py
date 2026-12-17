"""Strict schema and cross-record validation; no persistence or external I/O."""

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
    issues = []
    if not isinstance(records, list):
        return [ValidationIssue("S0_SCHEMA_INVALID", "$", "snapshot must be a list")]
    seen = set()
    ids_by_type = {}
    for index, record in enumerate(records):
        path = f"$[{index}]"
        if not isinstance(record, dict):
            issues.append(ValidationIssue("S0_SCHEMA_INVALID", path, "record must be an object"))
            continue
        record_type = record.get("record_type")
        registry = _load_registry()
        if not isinstance(record_type, str) or record_type not in registry["records"]:
            issues.append(ValidationIssue("S0_UNKNOWN_RECORD_TYPE", path, str(record_type)))
            continue
        if record.get("schema_version") not in registry["records"][record_type]:
            issues.append(ValidationIssue("S0_UNKNOWN_SCHEMA_VERSION", path + "/schema_version", str(record.get("schema_version"))))
            continue
        schema = _load_schema(record_type)
        validator = Draft202012Validator(schema)
        for error in sorted(validator.iter_errors(record), key=lambda e: list(map(str, e.absolute_path))):
            loc = path + "".join(f"/{part}" for part in error.absolute_path)
            issues.append(ValidationIssue("S0_SCHEMA_INVALID", loc, error.message))
        identity = (record_type, record.get("record_id"))
        if identity in seen:
            issues.append(ValidationIssue("S0_DUPLICATE_ID", path + "/record_id", str(identity)))
        seen.add(identity)
        ids_by_type.setdefault(record_type, set()).add(record.get("record_id"))
    for index, record in enumerate(records):
        if not isinstance(record, dict):
            continue
        for ref in record.get("references", []):
            target_type, target_id = ref.get("record_type"), ref.get("record_id")
            if target_id not in ids_by_type.get(target_type, set()):
                issues.append(ValidationIssue("S0_DANGLING_REFERENCE", f"$[{index}]/references", f"{target_type}:{target_id}"))
    return issues
