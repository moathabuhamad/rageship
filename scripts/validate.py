"""Check the repository with Python's standard library only."""
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "rageship"
MARKDOWN_LINK = re.compile(r"\[[^\]\n]+\]\(([^\s)]+)\)")


class LandingPage(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.urls = []

    def handle_starttag(self, tag, attrs):
        attrib = dict(attrs)
        if "id" in attrib:
            self.ids.append(attrib["id"])
        for attr in ("href", "src"):
            if attrib.get(attr):
                self.urls.append(attrib[attr])


def validate_landing(errors):
    site = ROOT / "site"
    page = LandingPage()
    page.feed((site / "index.html").read_text(encoding="utf-8"))
    if len(set(page.ids)) != len(page.ids):
        errors.append("site/index.html: duplicate element IDs")
    repo_prefix = "/moathabuhamad/rageship/blob/main/"
    for value in page.urls:
        url = urlsplit(value)
        if url.scheme or url.netloc:
            if url.scheme != "https":
                errors.append(f"site/index.html: expected HTTPS link: {value}")
            if url.netloc == "github.com" and url.path.startswith(repo_prefix):
                target = ROOT / unquote(url.path.removeprefix(repo_prefix))
                if not target.is_file():
                    errors.append(f"site/index.html: missing repository documentation: {value}")
            continue
        if url.path:
            target = (site / unquote(url.path)).resolve()
            if not target.is_relative_to(site) or not target.is_file():
                errors.append(f"site/index.html: broken local asset: {value}")
        elif url.fragment and unquote(url.fragment) not in page.ids:
            errors.append(f"site/index.html: broken section link: {value}")
    for name in ("rageship-mark.svg", "rageship-mark-dark.svg", "rageship-hero.svg"):
        original, copy = ROOT / "docs" / "assets" / name, site / "assets" / name
        if not original.is_file() or not copy.is_file() or original.read_bytes() != copy.read_bytes():
            errors.append(f"Site artwork is missing or out of sync: {name}")
    return len(page.urls)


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
    site_links = validate_landing(errors)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Skill metadata, JSON, and {links} local Markdown links and {site_links} site URLs checked.", flush=True)
    return subprocess.call(
        [sys.executable, "-B", "-m", "unittest", "discover", "-s", "rageship/tests", "-v"],
        cwd=ROOT,
    )


if __name__ == "__main__":
    sys.exit(main())
