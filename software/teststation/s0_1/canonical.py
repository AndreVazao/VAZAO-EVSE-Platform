"""Restricted RFC 8785/JCS-compatible canonicalization for S0.1 JSON records.

S0.1 deliberately accepts only null, booleans, strings, arrays, objects and safe
integers. Floating-point values are rejected rather than approximated. Object
keys are ordered by UTF-16 code units as required by JCS.
"""

import hashlib
import json

MAX_SAFE_INTEGER = 9007199254740991


def _string(value: str) -> str:
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def _encode(value):
    if value is None:
        return "null"
    if value is True:
        return "true"
    if value is False:
        return "false"
    if isinstance(value, int) and not isinstance(value, bool):
        if abs(value) > MAX_SAFE_INTEGER:
            raise ValueError("integer outside interoperable JCS safe range")
        return str(value)
    if isinstance(value, float):
        raise ValueError("floating-point numbers are not admitted by S0.1")
    if isinstance(value, str):
        return _string(value)
    if isinstance(value, list):
        return "[" + ",".join(_encode(item) for item in value) + "]"
    if isinstance(value, dict):
        if not all(isinstance(key, str) for key in value):
            raise ValueError("JSON object keys must be strings")
        keys = sorted(value, key=lambda key: key.encode("utf-16-be", "surrogatepass"))
        return "{" + ",".join(_string(key) + ":" + _encode(value[key]) for key in keys) + "}"
    raise ValueError(f"unsupported JSON value type: {type(value).__name__}")


def canonical_bytes(value) -> bytes:
    return _encode(value).encode("utf-8")


def digest_record(record_type: str, value) -> str:
    if not record_type or not isinstance(record_type, str):
        raise ValueError("record_type is required for domain separation")
    domain = ("VAZAO-TESTSTATION-S0.1\0" + record_type + "\0").encode("utf-8")
    return hashlib.sha256(domain + canonical_bytes(value)).hexdigest()
