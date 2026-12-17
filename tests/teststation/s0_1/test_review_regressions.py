import copy
import unittest

from teststation.s0_1.resolver import resolve_snapshot
from teststation.s0_1.validation import validate_snapshot
from test_s0_1 import valid_snapshot


class ReviewRegressionTests(unittest.TestCase):
    def resolve(self, snapshot):
        return resolve_snapshot(snapshot, decided_at="2030-01-02T03:04:05Z", time_quality="TRUSTED")

    def test_factory_rejects_other_manufacturer(self):
        snapshot = valid_snapshot()
        snapshot["station"]["station_type"] = "FACTORY"
        snapshot["operation"]["station_type"] = "FACTORY"
        snapshot["operation"]["dut_manufacturer"] = "OTHER"
        snapshot["dut_profile"]["manufacturer"] = "OTHER"
        decision = self.resolve(snapshot)
        self.assertEqual(decision.disposition, "DENY")
        self.assertIn("S0_DUT_MANUFACTURER_SCOPE", decision.reason_codes)

    def test_factory_rejects_missing_manufacturer(self):
        snapshot = valid_snapshot()
        snapshot["station"]["station_type"] = "FACTORY"
        snapshot["operation"]["station_type"] = "FACTORY"
        snapshot["operation"].pop("dut_manufacturer")
        snapshot["dut_profile"].pop("manufacturer")
        decision = self.resolve(snapshot)
        self.assertEqual(decision.disposition, "DENY")
        self.assertIn("S0_DUT_MANUFACTURER_SCOPE", decision.reason_codes)

    def test_factory_rejects_unknown_manufacturer(self):
        snapshot = valid_snapshot()
        snapshot["station"]["station_type"] = "FACTORY"
        snapshot["operation"]["station_type"] = "FACTORY"
        snapshot["operation"]["dut_manufacturer"] = "UNKNOWN"
        snapshot["dut_profile"]["manufacturer"] = "UNKNOWN"
        decision = self.resolve(snapshot)
        self.assertEqual(decision.disposition, "DENY")
        self.assertIn("S0_DUT_MANUFACTURER_SCOPE", decision.reason_codes)

    def test_field_service_accept_only_exact_explicit_manufacturer(self):
        snapshot = valid_snapshot()
        snapshot["operation"]["dut_manufacturer"] = "OTHER"
        snapshot["dut_profile"]["manufacturer"] = "OTHER"
        self.assertEqual(self.resolve(snapshot).disposition, "ELIGIBILITY_CANDIDATE_ONLY")
        snapshot["operation"]["dut_manufacturer"] = "VAZAO"
        snapshot["dut_profile"]["manufacturer"] = "OTHER"
        self.assertIn("S0_DUT_MANUFACTURER_SCOPE", self.resolve(snapshot).reason_codes)

    def test_non_object_station_denies_without_exception(self):
        snapshot = valid_snapshot()
        snapshot["station"] = "FACTORY"
        decision = self.resolve(snapshot)
        self.assertEqual(decision.disposition, "DENY")
        self.assertIn("S0_INPUT_MALFORMED", decision.reason_codes)

    def test_field_service_rejects_unknown_manufacturer_sentinel(self):
        for manufacturer in ("UNKNOWN", "OTHER"):
            with self.subTest(manufacturer=manufacturer):
                snapshot = valid_snapshot()
                snapshot["operation"]["dut_manufacturer"] = manufacturer
                snapshot["dut_profile"]["manufacturer"] = manufacturer
                decision = self.resolve(snapshot)
                self.assertEqual(decision.disposition, "DENY")
                self.assertIn("S0_DUT_MANUFACTURER_SCOPE", decision.reason_codes)

    def test_float_in_snapshot_denies_without_digest_exception(self):
        snapshot = valid_snapshot()
        snapshot["readiness"]["unexpected_float"] = 0.25
        decision = self.resolve(snapshot)
        self.assertEqual(decision.disposition, "DENY")
        self.assertIn("S0_INPUT_MALFORMED", decision.reason_codes)

    def test_every_known_section_must_be_an_object(self):
        for section in ("operation", "readiness", "authorization", "calibration",
                        "dut_profile", "adapter_fixture", "testpack", "session", "retention"):
            with self.subTest(section=section):
                snapshot = valid_snapshot()
                snapshot[section] = "malformed"
                decision = self.resolve(snapshot)
                self.assertEqual(decision.disposition, "DENY")
                self.assertIn("S0_INPUT_MALFORMED", decision.reason_codes)

    def test_references_string_returns_validation_issue(self):
        from pathlib import Path
        import json
        root = Path(__file__).resolve().parents[3]
        fixture = json.loads((root / "tests/teststation/s0_1/fixtures/snapshot.json").read_text())
        record = copy.deepcopy(fixture["station"])
        record["references"] = "not-a-list"
        issues = validate_snapshot([record])
        self.assertTrue(any(issue.code == "S0_SCHEMA_INVALID" and "references" in issue.path for issue in issues))

    def test_references_list_with_string_returns_validation_issue(self):
        from pathlib import Path
        import json
        root = Path(__file__).resolve().parents[3]
        fixture = json.loads((root / "tests/teststation/s0_1/fixtures/snapshot.json").read_text())
        record = copy.deepcopy(fixture["station"])
        record["references"] = ["not-an-object"]
        issues = validate_snapshot([record])
        self.assertTrue(any(issue.code == "S0_SCHEMA_INVALID" and "references" in issue.path for issue in issues))

    def test_malformed_reference_does_not_prevent_other_issues(self):
        from pathlib import Path
        import json
        root = Path(__file__).resolve().parents[3]
        fixture = json.loads((root / "tests/teststation/s0_1/fixtures/snapshot.json").read_text())
        record = copy.deepcopy(fixture["station"])
        record["references"] = [None, {"record_type": [], "record_id": {}}]
        issues = validate_snapshot([record])
        self.assertGreaterEqual(sum(issue.code == "S0_SCHEMA_INVALID" for issue in issues), 3)

    def test_retention_and_persistence_requests_are_denied(self):
        for field in ("retention_requested", "persistence_requested"):
            with self.subTest(field=field):
                snapshot = valid_snapshot()
                snapshot["retention"] = {field: True}
                decision = self.resolve(snapshot)
                self.assertEqual(decision.disposition, "DENY")
                self.assertIn("S0_RETENTION_UNAPPROVED", decision.reason_codes)

    def test_malformed_retention_request_is_denied(self):
        snapshot = valid_snapshot()
        snapshot["retention"] = {"retention_requested": "yes"}
        decision = self.resolve(snapshot)
        self.assertEqual(decision.disposition, "DENY")
        self.assertIn("S0_RETENTION_UNAPPROVED", decision.reason_codes)

    def test_s0_1_has_no_persistence_by_default(self):
        snapshot = valid_snapshot()
        decision = self.resolve(snapshot)
        self.assertEqual(decision.disposition, "ELIGIBILITY_CANDIDATE_ONLY")
        self.assertNotIn("retention", snapshot)


if __name__ == "__main__":
    unittest.main()
