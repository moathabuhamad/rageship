"""Claude Code PreToolUse filter for direct file access and common release commands."""
import json
from pathlib import Path
import re
import sys


RELEASE = re.compile(
    r"\b(?:git\s+(?:-\S+\s+\S+\s+)*push|gh\s+release\s+(?:create|upload|edit|delete)"
    r"|(?:npm|pnpm|yarn)\s+publish|docker\s+push|wrangler\s+(?:pages\s+)?deploy"
    r"|vercel(?=\s+(?:deploy\b|--prod\b)|\s*$)|netlify\s+deploy|render\s+deploys\s+create"
    r"|kubectl\s+(?:apply|delete)|terraform\s+(?:apply|destroy))\b"
)
SENSITIVE = {".env", ".npmrc", ".pypirc", "id_rsa", "id_ed25519", "credentials.json"}


def sensitive(name):
    name = name.lower()
    return (name in SENSITIVE or name.endswith((".key", ".p12", ".pfx", ".pem"))
            or (name.startswith(".env.") and name not in {".env.example", ".env.template", ".env.sample"}))


def decision(event):
    tool, args = event["tool_name"], event["tool_input"]
    if not isinstance(args, dict):
        raise ValueError()
    if tool in {"Read", "Write", "Edit", "MultiEdit"}:
        path = Path(args["file_path"])
        if not path.is_absolute():
            path = Path(event["cwd"]) / path
        if sensitive(path.name) or sensitive(path.resolve().name):
            return "deny", "Keep credential files private. Use a sanitized example or the host secret store."
    if tool == "Bash" and RELEASE.search(args["command"]):
        return "ask", "Confirm the exact build, destination, audience and recovery plan for this operation."
    return None


def main():
    try:
        result = decision(json.load(sys.stdin))
    except (OSError, KeyError, TypeError, ValueError, RuntimeError):
        result = ("deny", "RageShip could not validate the tool input.")
    if result:
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "PreToolUse", "permissionDecision": result[0],
            "permissionDecisionReason": result[1],
        }}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
