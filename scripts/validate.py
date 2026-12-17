"""Check the portable RageShip skill and its documentation."""
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

import yaml


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "rageship"


def check_package():
    entries = [p for p in ROOT.rglob("SKILL.md")
               if not any(part.startswith(".") for part in p.relative_to(ROOT).parts)]
    if entries != [SKILL / "SKILL.md"]:
        raise ValueError("Expected one skill at rageship/SKILL.md")
    header, data, body = (SKILL / "SKILL.md").read_text(encoding="utf-8").split("---\n", 2)
    meta = yaml.safe_load(data)
    if header or not body.strip() or not isinstance(meta, dict) or meta.get("name") != SKILL.name:
        raise ValueError("Invalid skill entry point")
    description = meta.get("description")
    if not isinstance(description, str) or not 1 <= len(description.strip()) <= 1024:
        raise ValueError("Missing or invalid skill description")

    version = meta["metadata"]["version"]
    if f"## {version}" not in (ROOT / "CHANGELOG.md").read_text(encoding="utf-8").splitlines():
        raise ValueError("Skill and changelog must agree")

    for path in ROOT.rglob("*"):
        if path.is_relative_to(SKILL) and path.is_file() and path.suffix != ".md":
            raise ValueError(f"{path.relative_to(ROOT)}: the installed skill is Markdown only")
        if any(part.startswith(".") for part in path.relative_to(ROOT).parts):
            continue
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
    print("RageShip skill and local links are valid.")
