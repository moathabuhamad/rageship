"""Check the portable RageShip skill and its documentation."""
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

import yaml


ROOT = Path(__file__).resolve().parents[1]


def local_links(path, text):
    """Read the repository's inline Markdown links, skipping code examples."""
    text = re.sub(r"^ {0,3}(`{3,}|~{3,})[^\n]*\n.*?^ {0,3}\1[ \t]*$",
                  "", text, flags=re.MULTILINE | re.DOTALL)
    text = re.sub(r"`[^`\n]*`", "code", text)
    text = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)
    for image, link in re.findall(r'(!?)\[[^\]\n]*\]\(([^\s)]+)(?: +"[^"\n]*")?\)', text):
        url = urlsplit(link)
        if not (url.scheme or url.netloc) and url.path:
            yield link, (path.parent / unquote(url.path)).resolve(), bool(image)


def check_package(root=ROOT):
    skill = root / "rageship"
    entry = skill / "SKILL.md"
    entries = [p for p in root.rglob("SKILL.md")
               if not any(part.startswith(".") for part in p.relative_to(root).parts)]
    if entries != [entry]:
        raise ValueError("Expected one skill at rageship/SKILL.md")
    text = entry.read_text(encoding="utf-8")
    if len(text.splitlines()) >= 500:
        raise ValueError("Keep rageship/SKILL.md under 500 lines. Move detail to a playbook.")
    header, data, body = text.split("---\n", 2)
    meta = yaml.safe_load(data)
    if header or not body.strip() or not isinstance(meta, dict) or meta.get("name") != skill.name:
        raise ValueError("Invalid skill entry point")
    description = meta.get("description")
    if not isinstance(description, str) or not 1 <= len(description.strip()) <= 1024:
        raise ValueError("Missing or invalid skill description")

    version = meta["metadata"]["version"]
    if f"## {version}" not in (root / "CHANGELOG.md").read_text(encoding="utf-8").splitlines():
        raise ValueError("Skill and changelog must agree")

    blank = skill / "assets" / "project-folder"
    guide = (blank / "CONTEXT.md").read_text(encoding="utf-8")
    unnamed = [p.name for p in sorted(blank.glob("*.md"))
               if p.name != "CONTEXT.md" and f"`{p.name}`" not in guide]
    if unnamed:
        raise ValueError(f"Name these blank pages in {blank.name}/CONTEXT.md: {', '.join(unnamed)}")

    playbooks = set((skill / "references").rglob("*.md"))
    routed = set()
    for path in root.rglob("*"):
        relative = path.relative_to(root)
        if path.is_relative_to(skill) and path.is_file() and path.suffix != ".md":
            raise ValueError(f"{relative}: the installed skill is Markdown only")
        if any(part.startswith(".") for part in relative.parts):
            continue
        if path.suffix != ".md":
            continue
        boundary = skill if path.is_relative_to(skill) else root
        markdown = body if path == entry else path.read_text(encoding="utf-8")
        for link, target, image in local_links(path, markdown):
            if not target.is_relative_to(boundary) or not target.exists():
                raise ValueError(f"{relative}: unavailable link {link}")
            if boundary == skill and target in playbooks and not image:
                if path != entry:
                    raise ValueError(f"{relative}: route {link} only from rageship/SKILL.md")
                routed.add(target)

    missing = sorted(str(p.relative_to(skill)) for p in playbooks - routed)
    if missing:
        raise ValueError(f"Link these playbooks from rageship/SKILL.md: {', '.join(missing)}")


if __name__ == "__main__":
    check_package()
    print("RageShip skill, playbook routes and local links are valid.")
