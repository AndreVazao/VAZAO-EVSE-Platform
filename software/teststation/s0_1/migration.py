"""Conservative, non-destructive assessment of legacy diagnostic confidence."""

from dataclasses import dataclass
from typing import Mapping

CONFIDENCE_VALUES = {"CONFIRMED", "SUPPORTED", "HYPOTHESIS", "UNKNOWN"}


@dataclass(frozen=True)
class MigrationAssessment:
    original_value: object
    confidence: str
    disposition: str
    reason_code: str


def assess_legacy_confidence(original_value, *, explicit_mapping: Mapping | None = None, source_equivalence_proven: bool = False):
    """Never promote a legacy value without an explicit, proven one-to-one mapping."""
    if explicit_mapping is None:
        return MigrationAssessment(original_value, "UNKNOWN", "REVIEW_REQUIRED", "S0_LEGACY_MAPPING_REVIEW_REQUIRED")
    try:
        mapped = original_value in explicit_mapping
    except TypeError:
        mapped = False
    if not mapped:
        return MigrationAssessment(original_value, "UNKNOWN", "REVIEW_REQUIRED", "S0_LEGACY_MAPPING_REVIEW_REQUIRED")
    target = explicit_mapping[original_value]
    if isinstance(target, (list, tuple, set)):
        return MigrationAssessment(original_value, "UNKNOWN", "QUARANTINE", "S0_LEGACY_MAPPING_AMBIGUOUS")
    if not isinstance(target, str) or target not in CONFIDENCE_VALUES:
        return MigrationAssessment(original_value, "UNKNOWN", "QUARANTINE", "S0_LEGACY_MAPPING_INVALID")
    if source_equivalence_proven is not True:
        return MigrationAssessment(original_value, "UNKNOWN", "REVIEW_REQUIRED", "S0_LEGACY_MAPPING_UNPROVEN")
    return MigrationAssessment(original_value, target, "AUTO_SAFE", "S0_LEGACY_MAPPING_EXACT")
