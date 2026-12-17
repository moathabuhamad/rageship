import copy
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SKILL = Path(__file__).resolve().parents[1] / "rageship"
SCRIPT = SKILL / "scripts" / "check_handoff.py"
TEMPLATE = SKILL / "assets" / "templates" / "handoff-evidence.json"
REV = "candidate-a"


class HandoffTest(unittest.TestCase):
    def setUp(self):
        self.example = json.loads(TEMPLATE.read_text())
        self.record = copy.deepcopy(self.example)
        self.record["candidate_revision"] = REV
        for row in self.record["checks"]:
            row.update(status="verified", revision=REV, evidence="ci://synthetic/check",
                       reviewer="synthetic-reviewer", environment="isolated fixture")

    def invoke(self, record, revision=REV, artifact=None):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "manifest.json"
            path.write_text(json.dumps(record))
            options = []
            if artifact is not None:
                path.with_name("proof.txt").write_bytes(artifact)
                options = ["--artifacts", directory]
            proc = subprocess.run([sys.executable, str(SCRIPT), str(path), "--revision", revision, *options],
                                  capture_output=True, text=True, timeout=5)
        return proc.returncode, json.loads(proc.stdout)

    def test_complete_is_not_authorization(self):
        code, result = self.invoke(self.record)
        self.assertEqual(code, 0)
        self.assertTrue(result["declared_checks_complete"])
        self.assertFalse(result["artifact_contents_verified"])
        self.assertFalse(result["authorized_to_share_or_deploy"])

    def test_template_is_not_proof(self):
        code, result = self.invoke(self.example, self.example["candidate_revision"])
        self.assertEqual(code, 1)
        self.assertEqual(len(result["blockers"]), 9)

    def test_wrong_candidate(self):
        self.assertEqual(self.invoke(self.record, "new-candidate")[0], 2)

    def test_stale_row(self):
        self.record["checks"][0]["revision"] = "previous"
        self.assertEqual(self.invoke(self.record)[0], 2)

    def test_mocked_and_failed_and_blocked(self):
        for state in ("mocked", "failed", "blocked", "not_run"):
            with self.subTest(state=state):
                self.record["checks"][0]["status"] = state
                self.assertEqual(self.invoke(self.record)[0], 1)

    def test_missing_check(self):
        self.record["checks"].pop()
        self.assertEqual(self.invoke(self.record)[0], 1)

    def test_duplicate_check(self):
        self.record["checks"].append(self.record["checks"][0])
        self.assertEqual(self.invoke(self.record)[0], 2)

    def test_verified_without_evidence(self):
        del self.record["checks"][0]["evidence"]
        self.assertEqual(self.invoke(self.record)[0], 2)

    def test_wrong_type(self):
        self.assertEqual(self.invoke([])[0], 2)

    def test_handoff_artifact_digests_and_containment(self):
        data = b"synthetic consolidated report"
        for row in self.record["checks"]:
            row.update(evidence="proof.txt", sha256=hashlib.sha256(data).hexdigest())
        code, result = self.invoke(self.record, artifact=data)
        self.assertEqual(code, 0)
        self.assertTrue(result["artifact_digests_matched"])
        self.assertFalse(result["artifact_contents_verified"])
        self.assertFalse(result["authorized_to_share_or_deploy"])
        self.assertEqual(self.invoke(self.record, artifact=b"changed")[0], 2)
        for ref in ("../proof.txt", "/etc/hosts", "missing.txt"):
            self.record["checks"][0]["evidence"] = ref
            self.assertEqual(self.invoke(self.record, artifact=data)[0], 2)
