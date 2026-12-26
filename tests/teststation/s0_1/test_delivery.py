import copy
import unittest

from teststation.s0_1.delivery import reconcile_delivery_attempts


def report(report_id="R-1", outcome="PASS", digest="a" * 64, confidence="SUPPORTED"):
    return {
        "record_type": "ReportSnapshot",
        "record_id": "record-" + report_id,
        "report_id": report_id,
        "outcome": outcome,
        "report_digest": digest,
        "diagnostic_confidence": confidence,
        "synthetic": True,
    }


def attempt(record_id="A-1", delivery_id="D-1", report_id="R-1", number=1, status="PRINTED"):
    return {
        "record_type": "DeliveryAttempt",
        "record_id": record_id,
        "delivery_id": delivery_id,
        "report_id": report_id,
        "attempt_number": number,
        "status": status,
        "time_quality": "UNKNOWN",
        "synthetic": True,
    }


class ReportDeliveryTests(unittest.TestCase):
    def reconcile(self, reports=None, attempts=None):
        return reconcile_delivery_attempts(
            [report()] if reports is None else reports,
            [] if attempts is None else attempts,
        )

    def test_dlv_01_failed_delivery_does_not_change_pass_report(self):
        original = report()
        before = copy.deepcopy(original)
        result = self.reconcile([original], [attempt(status="FAILED")])
        self.assertTrue(result.valid)
        self.assertEqual(original, before)
        self.assertEqual(original["outcome"], "PASS")
        self.assertEqual(result.attempts[0]["status"], "FAILED")

    def test_dlv_02_reprint_is_new_attempt_for_same_immutable_report(self):
        original = report()
        before = copy.deepcopy(original)
        result = self.reconcile([original], [
            attempt(record_id="A-1", number=1, status="FAILED"),
            attempt(record_id="A-2", number=2, status="REPRINT_REQUESTED"),
        ])
        self.assertTrue(result.valid)
        self.assertEqual([x["attempt_number"] for x in result.attempts], [1, 2])
        self.assertTrue(all(x["report_id"] == original["report_id"] for x in result.attempts))
        self.assertEqual(original["report_digest"], before["report_digest"])
        self.assertEqual(original, before)

    def test_dlv_03_exact_attempt_replay_is_idempotent(self):
        item = attempt()
        result = self.reconcile(attempts=[item, copy.deepcopy(item)])
        self.assertTrue(result.valid)
        self.assertEqual(len(result.attempts), 1)
        self.assertEqual(result.attempts[0], item)

    def test_dlv_04_conflicting_reuse_of_attempt_identity_is_rejected(self):
        result = self.reconcile(attempts=[
            attempt(status="FAILED"),
            attempt(status="PRINTED"),
        ])
        self.assertIn("S0_DELIVERY_ATTEMPT_CONFLICT", [x.code for x in result.issues])

    def test_dlv_05_missing_report_reference_is_rejected(self):
        result = self.reconcile(attempts=[attempt(report_id="MISSING")])
        self.assertIn("S0_DELIVERY_REPORT_MISSING", [x.code for x in result.issues])
        self.assertEqual(result.attempts, ())

    def test_dlv_06_uncertain_timeout_is_never_promoted_to_printed(self):
        result = self.reconcile(attempts=[attempt(status="UNCERTAIN")])
        self.assertTrue(result.valid)
        self.assertEqual(result.attempts[0]["status"], "UNCERTAIN")
        self.assertNotEqual(result.attempts[0]["status"], "PRINTED")

    def test_dlv_07_indeterminate_report_remains_indeterminate_when_printed(self):
        original = report(outcome="INDETERMINATE")
        before = copy.deepcopy(original)
        result = self.reconcile([original], [attempt(status="PRINTED")])
        self.assertTrue(result.valid)
        self.assertEqual(original["outcome"], "INDETERMINATE")
        self.assertEqual(original, before)

    def test_dlv_08_delivery_id_cannot_cross_report_boundaries(self):
        result = self.reconcile(
            [report("R-1"), report("R-2", digest="b" * 64)],
            [
                attempt("A-1", "GLOBAL-D", "R-1", 1, "PRINTED"),
                attempt("A-2", "GLOBAL-D", "R-2", 1, "PRINTED"),
            ],
        )
        self.assertIn("S0_DELIVERY_ID_AMBIGUOUS", [x.code for x in result.issues])

    def test_attempt_numbers_must_be_unique_within_delivery_stream(self):
        result = self.reconcile(attempts=[
            attempt("A-1", "D-1", "R-1", 1, "FAILED"),
            attempt("A-2", "D-1", "R-1", 1, "PRINTED"),
        ])
        self.assertIn("S0_DELIVERY_ATTEMPT_NUMBER_CONFLICT", [x.code for x in result.issues])

    def test_attempt_order_does_not_depend_on_wall_clock_or_input_order(self):
        later = attempt("A-2", "D-1", "R-1", 2, "PRINTED")
        earlier = attempt("A-1", "D-1", "R-1", 1, "FAILED")
        later["created_at"] = "1900-01-01T00:00:00Z"
        earlier["created_at"] = "2099-01-01T00:00:00Z"
        result = self.reconcile(attempts=[later, earlier])
        self.assertTrue(result.valid)
        self.assertEqual([x["attempt_number"] for x in result.attempts], [1, 2])

    def test_duplicate_report_identity_with_different_content_is_ambiguous(self):
        result = self.reconcile(
            [report("R-1", digest="a" * 64), report("R-1", digest="b" * 64)],
            [attempt()],
        )
        self.assertIn("S0_DELIVERY_REPORT_AMBIGUOUS", [x.code for x in result.issues])

    def test_invalid_attempt_number_boolean_is_rejected(self):
        result = self.reconcile(attempts=[attempt(number=True)])
        self.assertIn("S0_DELIVERY_ATTEMPT_INVALID", [x.code for x in result.issues])

    def test_malformed_report_outcome_and_delivery_status_are_rejected_without_exception(self):
        bad_report = report()
        bad_report["outcome"] = []
        bad_attempt = attempt()
        bad_attempt["status"] = []
        result = self.reconcile([bad_report], [bad_attempt])
        self.assertIn("S0_DELIVERY_REPORT_INVALID", [x.code for x in result.issues])
        self.assertIn("S0_DELIVERY_ATTEMPT_INVALID", [x.code for x in result.issues])

    def test_report_digest_must_match_schema_sha256_format(self):
        for digest in ("", "abc", "g" * 64, "A" * 64, "a" * 63, "a" * 65, None, 123):
            with self.subTest(digest=digest):
                invalid = report(digest=digest)
                result = self.reconcile([invalid], [attempt()])
                self.assertFalse(result.valid)
                self.assertEqual(result.attempts, ())
                self.assertIn("S0_DELIVERY_REPORT_INVALID", [issue.code for issue in result.issues])

    def test_invalid_report_digest_rejects_otherwise_valid_delivery(self):
        result = self.reconcile(
            [report("R-1", digest="a" * 64), report("R-2", digest="not-a-sha256")],
            [attempt("A-1", "D-1", "R-1"), attempt("A-2", "D-2", "R-2")],
        )
        self.assertFalse(result.valid)
        self.assertEqual(result.attempts, ())

    def test_attempt_number_conflict_rejects_entire_reconciliation(self):
        result = self.reconcile(attempts=[
            attempt("A-1", "D-1", "R-1", 1, "FAILED"),
            attempt("A-2", "D-1", "R-1", 1, "PRINTED"),
            attempt("A-3", "D-2", "R-1", 1, "PRINTED"),
        ])
        self.assertFalse(result.valid)
        self.assertEqual(result.attempts, ())
        self.assertIn("S0_DELIVERY_ATTEMPT_NUMBER_CONFLICT", [issue.code for issue in result.issues])

    def test_cross_report_delivery_id_conflict_rejects_all_attempts(self):
        result = self.reconcile(
            [report("R-1"), report("R-2", digest="b" * 64)],
            [
                attempt("A-1", "GLOBAL-D", "R-1"),
                attempt("A-2", "GLOBAL-D", "R-2"),
                attempt("A-3", "INDEPENDENT-D", "R-1"),
            ],
        )
        self.assertFalse(result.valid)
        self.assertEqual(result.attempts, ())
        self.assertIn("S0_DELIVERY_ID_AMBIGUOUS", [issue.code for issue in result.issues])

    def test_inputs_are_not_mutated(self):
        reports = [report()]
        attempts = [attempt()]
        reports_before = copy.deepcopy(reports)
        attempts_before = copy.deepcopy(attempts)
        self.reconcile(reports, attempts)
        self.assertEqual(reports, reports_before)
        self.assertEqual(attempts, attempts_before)


if __name__ == "__main__":
    unittest.main()


class DiagnosticConfidenceVocabularyTests(unittest.TestCase):
    def test_closed_vocabulary_only(self):
        for confidence in ("CONFIRMED", "SUPPORTED", "HYPOTHESIS", "UNKNOWN"):
            with self.subTest(confidence=confidence):
                result = reconcile_delivery_attempts([report(confidence=confidence)], [attempt()])
                self.assertTrue(result.valid)

    def test_legacy_and_unknown_confidence_values_are_rejected(self):
        for confidence in ("LIKELY", "POSSIBLE", "banana", "", None):
            with self.subTest(confidence=confidence):
                result = reconcile_delivery_attempts([report(confidence=confidence)], [attempt()])
                self.assertFalse(result.valid)
                self.assertEqual(result.attempts, ())
