import json
import unittest
from pathlib import Path

from teststation.s0_1.migration import assess_legacy_confidence

ROOT = Path(__file__).resolve().parents[3]
FIXTURES = ROOT / "tests/teststation/s0_1/fixtures"


class LegacyConfidenceMigrationTests(unittest.TestCase):
    def test_unmapped_legacy_value_is_preserved_and_quarantined_for_review(self):
        result = assess_legacy_confidence("LEGACY_UNMAPPED")
        self.assertEqual(result.original_value, "LEGACY_UNMAPPED")
        self.assertEqual((result.confidence, result.disposition), ("UNKNOWN", "REVIEW_REQUIRED"))

    def test_mapping_without_semantic_proof_does_not_promote(self):
        result = assess_legacy_confidence("old", explicit_mapping={"old": "CONFIRMED"})
        self.assertEqual((result.confidence, result.disposition), ("UNKNOWN", "REVIEW_REQUIRED"))
        self.assertEqual(result.reason_code, "S0_LEGACY_MAPPING_UNPROVEN")

    def test_ambiguous_mapping_is_quarantined(self):
        result = assess_legacy_confidence("old", explicit_mapping={"old": ["CONFIRMED", "SUPPORTED"]}, source_equivalence_proven=True)
        self.assertEqual((result.confidence, result.disposition), ("UNKNOWN", "QUARANTINE"))

    def test_invalid_mapping_target_is_quarantined(self):
        result = assess_legacy_confidence("old", explicit_mapping={"old": {"unexpected": "object"}}, source_equivalence_proven=True)
        self.assertEqual((result.confidence, result.disposition), ("UNKNOWN", "QUARANTINE"))
        self.assertEqual(result.reason_code, "S0_LEGACY_MAPPING_INVALID")

    def test_exact_mapping_requires_proven_equivalence_and_matches_golden_vector(self):
        result = assess_legacy_confidence("old", explicit_mapping={"old": "CONFIRMED"}, source_equivalence_proven=True)
        self.assertEqual((result.confidence, result.disposition), ("CONFIRMED", "AUTO_SAFE"))
        vectors = json.loads((FIXTURES / "golden-vectors.json").read_text(encoding="utf-8"))
        vector = next(item for item in vectors["vectors"] if item["id"] == "S0-GV-008")
        expected = vector["expected_assessment"]
        unmapped = assess_legacy_confidence(vector["input"]["legacy_confidence"])
        self.assertEqual((unmapped.confidence, unmapped.disposition, unmapped.reason_code), (expected["confidence"], expected["disposition"], expected["reason_code"]))
        self.assertTrue(expected["original_value_preserved"])


if __name__ == "__main__":
    unittest.main()
