import copy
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

    def invoke(self, record):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "record.json"
            path.write_text(json.dumps(record), encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(CHECKER), str(path)],
                capture_output=True, text=True, timeout=5,
            )
        return result.returncode, json.loads(result.stdout)

    def test_unrun_required_journey_blocks(self):
        code, result = self.invoke(self.example)
        self.assertEqual(code, 1)
        self.assertTrue(result["record_valid"])
        self.assertFalse(result["required_evidence_complete"])

    def test_complete_record_never_authorizes_publishing(self):
        code, result = self.invoke(self.complete)
        self.assertEqual(code, 0)
        self.assertTrue(result["required_evidence_complete"])
        self.assertFalse(result["authorized_to_publish"])

    def test_stale_evidence_invalid(self):
        self.complete["journeys"][0]["revision"] = "example-base"
        self.assertEqual(self.invoke(self.complete)[0], 2)

    def test_mocked_required_journey_blocks(self):
        self.complete["journeys"][0]["status"] = "mocked"
        self.assertEqual(self.invoke(self.complete)[0], 1)
