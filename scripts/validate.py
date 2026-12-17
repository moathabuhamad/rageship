"""Check the skill package and optional Claude plugin."""
import json
from pathlib import Path
import re
import sys
import unittest
from urllib.parse import unquote, urlsplit

import yaml


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "rageship"


def check_package():
    header, data, body = (SKILL / "SKILL.md").read_text(encoding="utf-8").split("---\n", 2)
    meta = yaml.safe_load(data)
    if header or not body.strip() or not isinstance(meta, dict) or meta.get("name") != SKILL.name:
        raise ValueError("Invalid skill entry point")
    description = meta.get("description")
    if not isinstance(description, str) or not 1 <= len(description.strip()) <= 1024:
        raise ValueError("Missing or invalid skill description")

    plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
    version = meta["metadata"]["version"]
    if (plugin["skills"] != "./rageship" or plugin["version"] != version
            or f"## {version}" not in (ROOT / "CHANGELOG.md").read_text(encoding="utf-8").splitlines()):
        raise ValueError("Skill, plugin and changelog must agree")

    for path in ROOT.rglob("*"):
        if any(part.startswith(".") and part != ".claude-plugin" for part in path.relative_to(ROOT).parts):
            continue
        if path.suffix == ".json":
            json.loads(path.read_text(encoding="utf-8"))
        if path.suffix != ".md":
            continue
        boundary = SKILL if path.is_relative_to(SKILL) else ROOT
        for link in re.findall(r"\[[^\]\n]+\]\(([^\s)]+)\)", path.read_text(encoding="utf-8")):
            url = urlsplit(link)
            if url.scheme or url.netloc or not url.path:
                continue
            target = (path.parent / unquote(url.path)).resolve()
            if not target.is_relative_to(boundary) or not target.exists():
                raise ValueError(f"{path.relative_to(ROOT)}: unavailable link {link}")


if __name__ == "__main__":
    check_package()
    tests = unittest.defaultTestLoader.discover(str(ROOT / "tests"))
    sys.exit(not unittest.TextTestRunner().run(tests).wasSuccessful())
