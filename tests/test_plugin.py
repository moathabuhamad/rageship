import json
from pathlib import Path
import shlex
import subprocess
import tempfile
import unittest

import yaml


ROOT = Path(__file__).resolve().parents[1]


class PluginTest(unittest.TestCase):
    def invoke(self, name, cwd, **fields):
        config = json.loads((ROOT / "hooks/hooks.json").read_text())
        hook = config["hooks"][name][0]
        if "matcher" in hook:
            self.assertRegex(fields["tool_name"], hook["matcher"])
        command = hook["hooks"][0]["command"].replace("${CLAUDE_PLUGIN_ROOT}", str(ROOT))
        event = {"hook_event_name": name, "cwd": str(cwd), **fields}
        proc = subprocess.run(shlex.split(command), input=json.dumps(event), text=True, timeout=5,
                              capture_output=True, check=True)
        if proc.stdout:
            response = json.loads(proc.stdout)["hookSpecificOutput"]
            self.assertEqual(response["hookEventName"], name)
            return response

    def hook(self, tool, **args):
        response = self.invoke("PreToolUse", ROOT, tool_name=tool, tool_input=args)
        if response:
            return response["permissionDecision"]

    def test_session_reminder_uses_only_fixed_paths(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / ".rageship"
            self.assertIsNone(self.invoke("SessionStart", tmp))
            folder.mkdir()
            (folder / "now.md").write_text("INJECTED")
            (folder / "domain.md").write_text("INJECTED")
            context = self.invoke("SessionStart", tmp)["additionalContext"]
            self.assertIn(".rageship/now.md", context)
            self.assertIn(".rageship/domain.md", context)
            self.assertNotIn("INJECTED", context)
            (folder / "now.md").unlink()
            (folder / "now.md").symlink_to(folder / "domain.md")
            self.assertNotIn("now.md", self.invoke("SessionStart", tmp)["additionalContext"])
            folder.rename(Path(tmp) / "notes")
            folder.symlink_to(Path(tmp) / "notes", target_is_directory=True)
            self.assertIsNone(self.invoke("SessionStart", tmp))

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

    def test_shell_credential_arguments(self):
        for command in ("cat .env", "head 'a folder/.env.local'", "cat<.npmrc", "cat ~/.ssh/id_rsa",
                        "git add .env && git push", "tool --config=keys/credentials.json",
                        "git check-ignore .env && cat .env"):
            self.assertEqual(self.hook("Bash", command=command), "deny", command)
        for command in ("cat .env.example", "cp .env.sample .env.template", "python3 -m unittest",
                        "git check-ignore -v .env"):
            self.assertIsNone(self.hook("Bash", command=command), command)

    def test_release_commands_request_host_decision(self):
        for command in ("git push origin main", "wrangler pages deploy dist", "gh release create v1",
                        "npm publish", "docker push test", "terraform apply", "render deploys create srv",
                        "vercel --prod", "vercel deploy", "vercel", "fly deploy", "flyctl launch",
                        "firebase deploy --only hosting", "railway up", "gcloud run deploy example",
                        "aws s3 sync dist s3://example", "supabase db push", "gh pr merge 1"):
            self.assertEqual(self.hook("Bash", command=command), "ask", command)
        self.assertIsNone(self.hook("Bash", command="git status"))
        self.assertIsNone(self.hook("Bash", command="vercel inspect"))
        self.assertEqual(self.hook("Bash"), "deny")
