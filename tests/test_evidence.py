import copy
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SKILL = Path(__file__).resolve().parents[1] / "rageship"
CHECKER = SKILL / "scripts" / "check_evidence.py"



class EvidenceTest(unittest.TestCase):
    def setUp(self):
        self.example = {
            "source_preview": {"id": "test-preview", "revision": "example-base"},
            "candidate_revision": "example-next",
            "feedback": "Keep the layout and change the colors.",
            "journeys": [{
                "id": "compare-preview",
                "scenario": "Open the comparison and confirm the original is preserved.",
                "required": True,
                "status": "not_run",
            }],
        }
        self.complete = copy.deepcopy(self.example)
        self.complete["journeys"][0].update(
            status="verified", revision="example-next", evidence="synthetic test result"
        )

    def invoke(self, record, revision=None, required=None, artifact=None):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "record.json"
            path.write_text(json.dumps(record), encoding="utf-8")
            options = []
            if revision:
                options.extend(["--revision", revision])
            if required is not None:
                requirements = path.with_name("required.json")
                requirements.write_text(json.dumps({"required_journeys": required}))
                options.extend(["--requirements", str(requirements)])
            if artifact is not None:
                path.with_name("run.json").write_bytes(artifact)
                options.extend(["--artifacts", directory])
            result = subprocess.run(
                [sys.executable, str(CHECKER), str(path), *options],
                capture_output=True, text=True, timeout=5,
            )
        return result.returncode, json.loads(result.stdout or "{}")

    def test_unrun_required_journey_blocks(self):
        code, result = self.invoke(self.example)
        self.assertEqual(code, 1)
        self.assertTrue(result["record_valid"])
        self.assertFalse(result["required_evidence_complete"])

    def test_complete_record_never_authorizes_publishing(self):
        code, result = self.invoke(self.complete)
        self.assertEqual(code, 0)
        self.assertTrue(result["declared_checks_complete"])
        self.assertFalse(result["required_evidence_complete"])
        self.assertFalse(result["authorized_to_publish"])

    def test_stale_evidence_invalid(self):
        self.complete["journeys"][0]["revision"] = "example-base"
        self.assertEqual(self.invoke(self.complete)[0], 2)

    def test_mocked_required_journey_blocks(self):
        self.complete["journeys"][0]["status"] = "mocked"
        self.assertEqual(self.invoke(self.complete)[0], 1)

    def test_external_revision_detects_consistently_stale_record(self):
        self.assertEqual(self.invoke(self.complete, "new-candidate")[0], 2)

    def test_removed_or_downgraded_requirement_blocks(self):
        required = ["compare-preview", "preserve-original"]
        self.assertEqual(self.invoke(self.complete, "example-next", required)[0], 1)
        self.complete["journeys"].append(dict(id=required[1], scenario="Preserve",
                                              required=False, status="failed"))
        self.assertEqual(self.invoke(self.complete, "example-next", required)[0], 1)

    def test_first_build_and_invalid_requirement_lists(self):
        self.complete["source_preview"] = None
        self.assertEqual(self.invoke(self.complete)[0], 0)
        for required in ([], ["A", "A"], [None], [""], "a"):
            self.assertEqual(self.invoke(self.complete, required=required)[0], 2)

    def test_report_must_match_journey_revision_digest_and_outcome(self):
        row = self.complete["journeys"][0]
        row["evidence"] = "run.json"
        report = {"candidate_revision": "example-next", "snapshot_unchanged": True, "checks": [
            {"id": row["id"], "kind": "journey", "exit_code": 0, "status": "passed"}]}
        args = (self.complete, "example-next", [row["id"]])
        data = json.dumps(report).encode()
        row["sha256"] = hashlib.sha256(data).hexdigest()
        code, result = self.invoke(*args, data)
        self.assertEqual(code, 0)
        self.assertTrue(result["required_evidence_complete"])
        self.assertFalse(result["authorized_to_publish"])
        self.assertEqual(self.invoke(*args, data + b" ")[0], 2)
        for change in ({"candidate_revision": "old"}, {"snapshot_unchanged": False},
                       {"checks": []}, {"checks": [dict(report["checks"][0], id="other")]},
                       {"checks": [dict(report["checks"][0], status="failed")]}):
            updated = json.dumps(dict(report, **change)).encode()
            row["sha256"] = hashlib.sha256(updated).hexdigest()
            self.assertEqual(self.invoke(*args, updated)[0], 2)
