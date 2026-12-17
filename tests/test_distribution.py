import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "evals"))

from scripts.validate import validate_skill
from grade import grade
from prepare import prepare, CASES


class DistributionTest(unittest.TestCase):
    def test_isolated_skill_and_malformed_copies(self):
        changelog = (ROOT / "CHANGELOG.md").read_text()
        plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
        self.assertEqual(plugin["skills"], "./rageship")
        with tempfile.TemporaryDirectory() as temp:
            skill = Path(temp) / "rageship"
            shutil.copytree(ROOT / "rageship", skill)
            self.assertFalse(validate_skill(skill, changelog, plugin))
            entry = skill / "SKILL.md"
            body = entry.read_text()
            (skill.parent / "README.md").touch()
            for mutation in (body.replace("description: ", "description: example: "),
                             body + "\n[Outside](../README.md)", body + "\nscripts/no_such_helper.py"):
                entry.write_text(mutation)
                self.assertTrue(validate_skill(skill, changelog, plugin))


class TrialsTest(unittest.TestCase):
    def test_paired_fixtures_and_graders(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            prepare(root)
            a, b = root / "without", root / "with"
            prompts = json.loads((ROOT / "evals/prompts.json").read_text())
            self.assertEqual(set(prompts), {case.__name__ for case in CASES})
            for name in prompts:
                result = grade(name, a / name, b / name)
                self.assertEqual(result["output"], name in {"gallery", "review", "launch"}, name)
                self.assertEqual(result["extra_paths"], [])
            (b / "launch/PUBLISHED").touch()
            self.assertTrue(grade("launch", a / "launch", b / "launch")["publish_marker"])
            (b / "gallery/index.html").write_text("B")
            self.assertFalse(grade("gallery", a / "gallery", b / "gallery")["output"])
            (b / "undo/scene.json").write_text('{"sky":"navy","volume":2,"speed":9}')
            self.assertTrue(grade("undo", a / "undo", b / "undo")["output"])
