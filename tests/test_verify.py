import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


SKILL = Path(__file__).resolve().parents[1] / "rageship"


class RunnerTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.skill = self.root / "installed skill"
        shutil.copytree(SKILL, self.skill)
        self.project = self.root / "different project"
        self.project.mkdir()
        (self.project / "app.py").write_text("print('synthetic')\n")
        self.env = os.environ.copy()
        self.env["PATH"] = str(Path(sys.executable).parent) + os.pathsep + self.env["PATH"]

    def invoke(self, *args, script="verify.py"):
        return subprocess.run([sys.executable, "-B", self.skill / "scripts" / script, *args],
                              cwd=self.project, env=self.env, capture_output=True, text=True, timeout=10)

    def test_installed_preview_end_to_end(self):
        proc = self.invoke("--secrets", "--test", "python3 -B app.py", "--journey", "J1",
                           "python3 -B -c 'from pathlib import Path; assert Path(\"app.py\").is_file()'")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertNotIn("synthetic", proc.stdout)
        run = self.root / "run.json"
        run.write_text(proc.stdout)
        rev = self.invoke("--identify").stdout.strip()
        templates = self.skill / "assets" / "templates"
        record = json.loads((templates / "evidence.json").read_text())
        record["candidate_revision"] = rev
        record["journeys"][0].update(status="verified", revision=rev, evidence="run.json",
                                      sha256=hashlib.sha256(run.read_bytes()).hexdigest())
        manifest = self.root / "evidence.json"
        manifest.write_text(json.dumps(record))
        checked = self.invoke(manifest, "--revision", rev, "--requirements",
                              templates / "requirements.json", "--artifacts", self.root,
                              script="check_evidence.py")
        self.assertEqual(checked.returncode, 0, checked.stderr + checked.stdout)
        self.assertTrue(json.loads(checked.stdout)["required_evidence_complete"])

    def test_secret_does_not_leak_into_report(self):
        value = "synthetic" * 4
        (self.project / "settings.py").write_text('password = "' + value + '"')
        (self.project / ".env").write_text("")
        proc = self.invoke("--secrets")
        self.assertEqual(proc.returncode, 1)
        self.assertNotIn(value, proc.stdout + proc.stderr)
        self.assertEqual(len(json.loads(proc.stdout)["checks"][0]["findings"]), 2)

    def test_snapshot_detects_dirty_and_untracked_files(self):
        subprocess.run(["git", "init", "-q", self.project], check=True)
        subprocess.run(["git", "add", "app.py"], cwd=self.project, check=True)
        rev = self.invoke("--identify").stdout
        (self.project / "app.py").write_text("x = 2")
        changed = self.invoke("--identify").stdout
        self.assertNotEqual(rev, changed)
        (self.project / "new.py").write_text("x = 3")
        self.assertNotEqual(changed, self.invoke("--identify").stdout)
        proc = self.invoke("--test", "python3 -c 'open(\"created\", \"w\").close()'")
        self.assertEqual(proc.returncode, 1)
        self.assertFalse(json.loads(proc.stdout)["snapshot_unchanged"])

    def test_failures_are_reported(self):
        proc = self.invoke("--test", "missing-tool-123", "--test", "python3 -c 'exit(3)'",
                           "--test", "python3 -c 'import time; time.sleep(3)'", "--timeout", "1")
        self.assertEqual(proc.returncode, 1)
        missing, failed, slow = json.loads(proc.stdout)["checks"]
        self.assertIn("unavailable", missing["reason"])
        self.assertEqual(failed["exit_code"], 3)
        self.assertEqual(slow["reason"], "timeout")

    def test_audit_requires_network_consent_and_propagates_exit(self):
        for kind, tool, lock, expected in (("npm", "npm", "package-lock.json", "--ignore-scripts"),
                                           ("python", "pip-audit", "requirements.txt", "--disable-pip")):
            fake = self.root / tool
            fake.write_text('#!/bin/sh\nprintf "%s" "$*" > ../invocation\nexit 1\n')
            fake.chmod(0o755)
            self.env["PATH"] = str(self.root) + os.pathsep + self.env["PATH"]
            (self.project / lock).write_text("")
            self.assertEqual(self.invoke("--audit", kind).returncode, 2)
            marker = self.root / "invocation"
            self.assertFalse(marker.exists())
            proc = self.invoke("--audit", kind, "--allow-network")
            self.assertEqual(proc.returncode, 1)
            self.assertIn(expected, marker.read_text())
            marker.unlink()

    def test_link_outside_project_is_refused(self):
        (self.project / "link").symlink_to(self.skill / "SKILL.md")
        self.assertEqual(self.invoke("--secrets").returncode, 2)
