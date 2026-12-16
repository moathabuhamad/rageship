# RageShip

**Talk big. Ship right.**

RageShip is an open-source agent skill for creators who want to describe a game or app in plain language, see a playable preview, and steer the next version. The agent turns your feedback into a testable change and leaves the project in a state an engineering team can pick up.

- **Keep the vision.** Ask for the whole city, not just one street. The agent can split the engineering work without shrinking what you asked to see.
- **Compare before committing.** Put variations side by side, save the originals, and apply feedback to the exact preview you meant.
- **Verify what actually works.** Replay the user journey and call out mocked features and missing checks. Liking a preview is not permission to publish.
- **Hand off the project, not the chat.** Keep requirements, key architecture decisions, evidence, and recovery steps in the repo.

## Quickstart

Requires Git and a coding agent that loads project skills. Python 3 is only needed for the optional local checkers and repository tests. The skill itself has no service, API key, or package dependencies.

From the root of **the project you want to work on**, run the block below. Change the first line to `host_dir=.claude/skills` for Claude Code. The guard avoids replacing an existing install.

```sh
host_dir=.agents/skills
(
  set -eu
  if [ -e "$host_dir/rageship" ] || [ -L "$host_dir/rageship" ]; then
    printf '%s\n' "RageShip already exists at $host_dir/rageship. Review it before replacing it." >&2
    exit 1
  fi
  tmp=$(mktemp -d)
  trap 'rm -rf -- "$tmp"' EXIT
  git clone --depth 1 https://github.com/moathabuhamad/rageship.git "$tmp/source"
  mkdir -p "$host_dir"
  cp -R "$tmp/source/rageship" "$host_dir/rageship"
)
```

Open the project in [Codex](https://learn.chatgpt.com/docs/build-skills) or [Claude Code](https://code.claude.com/docs/en/skills). In Codex, invoke `$rageship`; in Claude Code, use `/rageship`. Then try:

> Build a private preview of a countdown screen for a game jam. Put two visual styles side by side so I can compare them. Use fake event data and don't publish anything. Show me what you actually tested.

Follow with: “In the preview you just showed, keep A's layout, use B's colors, and keep both originals.”

Use a submitted typed prompt or a voice turn your host explicitly submits. RageShip does not provide a microphone, hosting, isolation, deployment permissions, or a Roblox Studio integration. If the host cannot confirm a capability or run a check, the skill should say so rather than imply success. Review the [skill instructions](rageship/SKILL.md) before installing any agent skill into a repo with sensitive access.

## Checks and evidence

Run `python3 scripts/validate.py` from this repository's root. The checkers validate local records; they do not prove that the linked evidence is genuine or grant release approval. See the [synthetic example](examples/README.md), [what we've measured](docs/evidence.md) and [contributing](CONTRIBUTING.md).

[MIT License](LICENSE).
