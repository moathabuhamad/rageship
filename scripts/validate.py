"""Check the repository with Python's standard library only."""
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "rageship"
MARKDOWN_LINK = re.compile(r"\[[^\]\n]+\]\(([^\s)]+)\)")


def main():
    errors = []
    entrypoint = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    fields = entrypoint.split("---\n", 2)
    if len(fields) != 3 or fields[0] or not re.search(r"^name: rageship$", fields[1], re.M):
        errors.append("SKILL.md must identify the rageship skill")
    else:
        desc = re.search(r"^description: (.+)$", fields[1], re.M)
        if not desc or not 1 <= len(desc[1].strip()) <= 1024:
            errors.append("SKILL.md must include a discoverable description")
        version = re.search(r'^  version: "(\d+\.\d+\.\d+)"$', fields[1], re.M)
        if not version or f"## {version[1]}\n" not in (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"):
            errors.append("The skill version must appear in CHANGELOG.md")

    links = 0
    for doc in ROOT.rglob("*.md"):
        if any(part.startswith(".") for part in doc.relative_to(ROOT).parts):
            continue
        for match in MARKDOWN_LINK.finditer(doc.read_text(encoding="utf-8")):
            url = urlsplit(match[1])
            if url.scheme or url.netloc or not url.path:
                continue
            target = (doc.parent / unquote(url.path)).resolve()
            if not target.is_relative_to(ROOT) or not target.exists():
                errors.append(f"{doc.relative_to(ROOT)}: broken local link: {match[1]}")
            links += 1
    for doc in ROOT.rglob("*.json"):
        if any(part.startswith(".") for part in doc.relative_to(ROOT).parts):
            continue
        try:
            json.loads(doc.read_text(encoding="utf-8"))
        except (UnicodeError, ValueError) as exc:
            errors.append(f"{doc.relative_to(ROOT)}: {exc}")
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Skill metadata, JSON, and {links} local Markdown links checked.", flush=True)
    return subprocess.call(
        [sys.executable, "-B", "-m", "unittest", "discover", "-s", "rageship/tests", "-v"],
        cwd=ROOT,
    )


if __name__ == "__main__":
    sys.exit(main())
