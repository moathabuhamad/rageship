import json
from pathlib import Path
import shlex
import subprocess
import tempfile
import unittest

import yaml


ROOT = Path(__file__).resolve().parents[1]


class PluginTest(unittest.TestCase):
    def hook(self, tool, **args):
        config = json.loads((ROOT / "hooks/hooks.json").read_text())
        hook = config["hooks"]["PreToolUse"][0]
        self.assertRegex(tool, hook["matcher"])
        command = hook["hooks"][0]["command"].replace("${CLAUDE_PLUGIN_ROOT}", str(ROOT))
        event = {"tool_name": tool, "tool_input": args, "cwd": str(ROOT)}
        proc = subprocess.run(shlex.split(command), input=json.dumps(event), text=True, timeout=5,
                              capture_output=True, check=True)
        if proc.stdout:
            response = json.loads(proc.stdout)["hookSpecificOutput"]
            self.assertEqual(response["hookEventName"], "PreToolUse")
            return response["permissionDecision"]

    def test_reviewer_is_read_only(self):
        details = yaml.safe_load((ROOT / "agents/reviewer.md").read_text().split("---", 2)[1])
        self.assertEqual(set(map(str.strip, details["tools"].split(","))), {"Read", "Grep", "Glob"})

    def test_direct_credential_access(self):
        for tool in ("Read", "Edit", "Write", "MultiEdit"):
            self.assertEqual(self.hook(tool, file_path="app/.env.local"), "deny")
        with tempfile.TemporaryDirectory() as tmp:
            link = Path(tmp) / "config"
            link.symlink_to(Path(tmp) / ".env")
            self.assertEqual(self.hook("Read", file_path=str(link)), "deny")
        self.assertIsNone(self.hook("Edit", file_path=".env.example"))
        self.assertIsNone(self.hook("Read", file_path="README.md"))

    def test_release_commands_request_host_decision(self):
        for command in ("git push origin main", "wrangler pages deploy dist", "gh release create v1",
                        "npm publish", "docker push test", "terraform apply", "render deploys create srv",
                        "vercel --prod", "vercel deploy", "vercel"):
            self.assertEqual(self.hook("Bash", command=command), "ask")
        self.assertIsNone(self.hook("Bash", command="git status"))
        self.assertIsNone(self.hook("Bash", command="vercel inspect"))
        self.assertEqual(self.hook("Bash"), "deny")
