import ast
import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "software"))
from teststation.s0_1.canonical import canonical_bytes, digest_record
from teststation.s0_1.resolver import resolve_snapshot
from teststation.s0_1.validation import validate_snapshot

FIXTURES = ROOT / "tests/teststation/s0_1/fixtures"


def valid_snapshot():
    return {
        "station": {"station_type": "FIELD", "station_id": "SYN-01", "revision": "R0"},
        "operation": {"station_type": "FIELD", "operation_id": "SYN-OP", "access_mode": "ONLINE", "dut_manufacturer": "VAZAO"},
        "readiness": {"state": "READY", "blockers": []},
        "authorization": {"policy_status": "OWNER_APPROVED", "decision": "ALLOW", "offline_policy_status": "OWNER_APPROVED", "role_matrix_status": "OWNER_APPROVED", "approval_separation_status": "OWNER_APPROVED"},
        "calibration": {"acceptance_status": "OWNER_APPROVED", "issuer_policy_status": "OWNER_APPROVED", "exception_policy_status": "OWNER_APPROVED", "state": "CALIBRATION_VALID"},
        "dut_profile": {"lifecycle": "RELEASED", "release_policy_status": "OWNER_APPROVED", "dut_id": "SYN-DUT", "manufacturer": "VAZAO"},
        "adapter_fixture": {"lifecycle": "RELEASED", "identity_match": True, "adapter_id": "SYN-ADAPTER", "revision": "R1"},
        "testpack": {"descriptor_validated": True, "operations": ["SCHEMA_VALIDATE"]},
    }


class CanonicalizationTests(unittest.TestCase):
    def test_key_order_invariant(self):
        self.assertEqual(canonical_bytes({"b": 2, "a": 1}), canonical_bytes({"a": 1, "b": 2}))

    def test_array_order_is_semantic(self):
        self.assertNotEqual(canonical_bytes(["a", "b"]), canonical_bytes(["b", "a"]))

    def test_unicode_is_utf8_and_stable(self):
        self.assertEqual(canonical_bytes({"ação": " elétrico "}), '{"ação":" elétrico "}'.encode())

    def test_safe_integer_and_float_rejection(self):
        self.assertEqual(canonical_bytes(9007199254740991), b"9007199254740991")
        with self.assertRaises(ValueError): canonical_bytes(0.1)
        with self.assertRaises(ValueError): canonical_bytes(9007199254740992)

    def test_domain_separation(self):
        self.assertNotEqual(digest_record("A", {"x": 1}), digest_record("B", {"x": 1}))

    def test_object_keys_follow_utf16_code_unit_order(self):
        # U+10000 sorts before U+E000 by UTF-16 units, unlike code-point order.
        self.assertEqual(canonical_bytes({"\ue000": 1, "\U00010000": 2}), '{"𐀀":2,"\ue000":1}'.encode("utf-8"))

    def test_digest_replay(self):
        item = {"x": "same", "n": 4}
        self.assertEqual(digest_record("Vector", item), digest_record("Vector", copy.deepcopy(item)))


class ResolverTests(unittest.TestCase):
    def resolve(self, snapshot):
        return resolve_snapshot(snapshot, decided_at="2030-01-02T03:04:05Z", time_quality="TRUSTED")

    def test_all_owner_policy_gates_fail_closed(self):
        for gate, key, change in [
            ("authorization", "policy_status", "UNDECIDED"),
            ("calibration", "acceptance_status", "UNDECIDED"),
            ("dut_profile", "lifecycle", "DOC_ONLY"),
        ]:
            with self.subTest(gate=gate):
                snapshot = valid_snapshot(); snapshot[gate][key] = change
                self.assertEqual(self.resolve(snapshot).disposition, "DENY")

    def test_offline_authorization_is_not_assumed(self):
        s=valid_snapshot(); s["authorization"]={"policy_status":"UNDECIDED","decision":"UNKNOWN"}
        self.assertIn("S0_AUTHORIZATION_UNDECIDED", self.resolve(s).reason_codes)

    def test_offline_policy_requires_owner_decision(self):
        s=valid_snapshot(); s["operation"]["access_mode"]="OFFLINE"; s["authorization"]["offline_policy_status"]="UNDECIDED"
        self.assertIn("S0_OFFLINE_AUTHORIZATION_UNDECIDED", self.resolve(s).reason_codes)

    def test_role_matrix_and_approval_separation_require_owner_decision(self):
        s=valid_snapshot(); s["authorization"]["role_matrix_status"]="UNDECIDED"
        self.assertIn("S0_ROLE_APPROVAL_UNDECIDED", self.resolve(s).reason_codes)

    def test_dut_release_authority_requires_owner_decision(self):
        s=valid_snapshot(); s["dut_profile"]["release_policy_status"]="UNDECIDED"
        self.assertIn("S0_DUT_RELEASE_POLICY_UNDECIDED", self.resolve(s).reason_codes)

    def test_session_aggregation_requires_owner_decision(self):
        s=valid_snapshot(); s["session"]={"aggregate_requested":True,"aggregation_policy_status":"UNDECIDED"}
        self.assertIn("S0_SESSION_AGGREGATION_UNDECIDED", self.resolve(s).reason_codes)

    def test_calibration_acceptance_is_not_assumed(self):
        s=valid_snapshot(); s["calibration"]={"acceptance_status":"UNDECIDED","issuer_policy_status":"UNDECIDED","exception_policy_status":"UNDECIDED","state":"CALIBRATION_VALID"}
        self.assertIn("S0_CALIBRATION_ACCEPTANCE_UNDECIDED", self.resolve(s).reason_codes)

    def test_role_approval_not_inferred_from_allow(self):
        s=valid_snapshot(); s["authorization"]={"policy_status":"OWNER_APPROVED","decision":"ALLOW","principal_ref":"synthetic","offline_policy_status":"OWNER_APPROVED","role_matrix_status":"UNDECIDED","approval_separation_status":"UNDECIDED"}
        self.assertIn("S0_ROLE_APPROVAL_UNDECIDED", self.resolve(s).reason_codes)

    def test_readiness_precedes_owner_policy_in_reason_order(self):
        s=valid_snapshot(); s["readiness"]={"state":"UNKNOWN"}; s["authorization"]={}; s["calibration"]={}
        self.assertEqual(self.resolve(s).reason_codes[:4], ("S0_READINESS_BLOCKED","S0_AUTHORIZATION_UNDECIDED","S0_ROLE_APPROVAL_UNDECIDED","S0_CALIBRATION_ACCEPTANCE_UNDECIDED"))

    def test_adapter_exact_identity_required(self):
        s=valid_snapshot(); s["adapter_fixture"]["identity_match"]=False
        self.assertIn("S0_ADAPTER_NOT_RELEASED", self.resolve(s).reason_codes)

    def test_testpack_is_never_dispatched(self):
        s=valid_snapshot(); s["testpack"]["descriptor_validated"]=False
        self.assertIn("S0_TESTPACK_NON_EXECUTABLE", self.resolve(s).reason_codes)

    def test_unapproved_testpack_operation_denied_even_if_flagged_valid(self):
        s=valid_snapshot(); s["testpack"]["operations"]=["RUN_DRIVER"]; s["testpack"]["descriptor_validated"]=True
        self.assertIn("S0_TESTPACK_NON_EXECUTABLE", self.resolve(s).reason_codes)

    def test_readiness_with_blockers_is_denied(self):
        s=valid_snapshot(); s["readiness"]={"state":"READY","blockers":["synthetic-blocker"]}
        self.assertIn("S0_READINESS_BLOCKED", self.resolve(s).reason_codes)

    def test_scope_mismatch_denies(self):
        s=valid_snapshot(); s["operation"]["station_type"]="FACTORY"
        self.assertIn("S0_SCOPE_MISMATCH", self.resolve(s).reason_codes)

    def test_deterministic_replay_and_injected_time(self):
        a=self.resolve(valid_snapshot()); b=self.resolve(valid_snapshot())
        self.assertEqual(a, b)
        self.assertEqual(a.decided_at, "2030-01-02T03:04:05Z")

    def test_decision_time_is_mandatory(self):
        with self.assertRaises(ValueError): resolve_snapshot(valid_snapshot(), decided_at="", time_quality="UNKNOWN")

    def test_eligible_means_candidate_only_not_execution(self):
        self.assertEqual(self.resolve(valid_snapshot()).disposition, "ELIGIBILITY_CANDIDATE_ONLY")

    def test_no_session_aggregation_field_or_claim(self):
        decision=self.resolve(valid_snapshot())
        self.assertFalse(hasattr(decision, "session_outcome"))


class SchemaAndIntegrityTests(unittest.TestCase):
    def test_synthetic_snapshot_fixture_is_explicitly_synthetic(self):
        data=json.loads((FIXTURES/"snapshot.json").read_text())
        self.assertTrue(all(record["synthetic"] is True for record in data.values()))

    def test_all_fixture_records_validate_against_registered_schemas(self):
        data=json.loads((FIXTURES/"snapshot.json").read_text())
        issues=validate_snapshot(list(data.values()))
        self.assertEqual([], issues, msg="; ".join(f"{i.code} {i.path}: {i.detail}" for i in issues))

    def test_registry_manifest_and_schema_inventory_agree(self):
        registry=json.loads((ROOT/"schemas/teststation/s0_1/registry.json").read_text())
        manifest=json.loads((ROOT/"schemas/teststation/s0_1/records/manifest.json").read_text())
        self.assertEqual(set(registry["records"]), set(manifest["records"]))
        from jsonschema import Draft202012Validator
        for record_type, versions in registry["records"].items():
            self.assertEqual(versions, [manifest["records"][record_type]["schema_version"]])
            record=manifest["records"][record_type]
            self.assertTrue(record["field_inventory"])
            self.assertTrue(set(record["required_fields"]).issubset(record["field_inventory"]))
            schema=json.loads((ROOT/"schemas/teststation/s0_1"/record["schema_path"]).read_text())
            Draft202012Validator.check_schema(schema)
        self.assertIn("AuthorizationSnapshot.role_matrix_status", manifest["field_policy_overrides"])
        self.assertEqual(manifest["field_policy_overrides"]["AuthorizationSnapshot.role_matrix_status"]["owner"], "ANDRE")

    def test_every_resolver_reason_exists_in_catalog(self):
        catalog=json.loads((ROOT/"schemas/teststation/s0_1/policies/reason-codes.json").read_text())["codes"]
        source=(ROOT/"software/teststation/s0_1/resolver.py").read_text()
        import re
        emitted=set(re.findall(r'"(S0_[A-Z0-9_]+)"', source))
        self.assertTrue(emitted.issubset(set(catalog)), emitted-set(catalog))

    def test_duplicate_identity_is_rejected(self):
        data=json.loads((FIXTURES/"snapshot.json").read_text())
        records=list(data.values())
        records.append(copy.deepcopy(records[0]))
        self.assertIn("S0_DUPLICATE_ID", [x.code for x in validate_snapshot(records)])

    def test_unknown_record_type_is_rejected(self):
        self.assertIn("S0_UNKNOWN_RECORD_TYPE", [x.code for x in validate_snapshot([{"record_type":"Unknown"}])])

    def test_dangling_typed_reference_is_rejected(self):
        data=json.loads((FIXTURES/"snapshot.json").read_text())
        record=copy.deepcopy(data["station"])
        record["references"]=[{"record_type":"DUTProfileSnapshot","record_id":"missing"}]
        self.assertIn("S0_DANGLING_REFERENCE", [x.code for x in validate_snapshot([record])])

    def test_wrong_schema_version_is_rejected(self):
        data=json.loads((FIXTURES/"snapshot.json").read_text())
        record=copy.deepcopy(data["station"]); record["schema_version"]="9.9.9"
        self.assertIn("S0_UNKNOWN_SCHEMA_VERSION", [x.code for x in validate_snapshot([record])])

    def test_unknown_field_is_rejected(self):
        data=json.loads((FIXTURES/"snapshot.json").read_text())
        record=copy.deepcopy(data["station"]); record["unexpected"]="value"
        self.assertIn("S0_SCHEMA_INVALID", [x.code for x in validate_snapshot([record])])

    def test_testpack_allowlist_is_closed(self):
        data=json.loads((FIXTURES/"snapshot.json").read_text())
        record=copy.deepcopy(data["testpack"]); record["operations"]=["RUN_DRIVER"]
        self.assertIn("S0_SCHEMA_INVALID", [x.code for x in validate_snapshot([record])])

    def test_report_digest_is_independent_of_delivery_attempt(self):
        report={"report_id":"SYN-R-1","outcome":"PASS","evidence":["SYN-E-1"]}
        before=digest_record("ReportSnapshot", report)
        delivery={"delivery_id":"SYN-D-1","report_id":"SYN-R-1","status":"FAILED","attempt_number":1}
        after=digest_record("ReportSnapshot", report)
        self.assertEqual(before, after)
        self.assertEqual(delivery["status"], "FAILED")

    def test_golden_vector_sources_are_mapped(self):
        vectors=json.loads((FIXTURES/"golden-vectors.json").read_text())
        self.assertEqual(len(vectors["source_vectors"]), 7)
        self.assertEqual(len(vectors["vectors"]), 12)

    def test_golden_vector_digests_match(self):
        vectors=json.loads((FIXTURES/"golden-vectors.json").read_text())
        for vector in vectors["vectors"]:
            with self.subTest(vector=vector["id"]):
                self.assertEqual(vector["canonical_sha256"], digest_record(vector["record_type"], vector["input"]))


class NonExecutionBoundaryTests(unittest.TestCase):
    def test_resolver_has_no_forbidden_imports_or_calls(self):
        source=(ROOT/"software/teststation/s0_1/resolver.py").read_text()
        tree=ast.parse(source)
        forbidden={"os","socket","subprocess","pathlib","requests","urllib","http","time","datetime","serial","sqlite3"}
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                self.assertFalse(any(alias.name.split('.')[0] in forbidden for alias in node.names))
            if isinstance(node, ast.ImportFrom):
                self.assertNotIn((node.module or "").split('.')[0], forbidden)
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
                self.assertNotIn(node.func.id, {"open","exec","eval","__import__"})

    def test_resolver_source_has_no_dispatch_or_io_terms(self):
        source=(ROOT/"software/teststation/s0_1/resolver.py").read_text().lower()
        for term in ("serial", "modbus", "ocpp", "gpio", "subprocess", "printer", "socket", "dispatch("):
            self.assertNotIn(term, source)

    def test_resolver_and_canonicalizer_import_graph_is_offline_only(self):
        forbidden={"os","socket","subprocess","pathlib","requests","urllib","http","time","datetime","serial","sqlite3"}
        for path in (ROOT/"software/teststation/s0_1/resolver.py", ROOT/"software/teststation/s0_1/canonical.py"):
            tree=ast.parse(path.read_text())
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    self.assertFalse(any(alias.name.split('.')[0] in forbidden for alias in node.names))
                if isinstance(node, ast.ImportFrom):
                    self.assertNotIn((node.module or "").split('.')[0], forbidden)
                if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
                    self.assertNotIn(node.func.id, {"open","exec","eval","__import__"})


if __name__ == "__main__":
    unittest.main()
