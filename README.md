# RageShip

![RageShip: Talk big. Ship right. A voice prompt leads to a preview and a verification check.](docs/assets/rageship-hero.svg)

**Describe the game or app you want. Play the preview. Change what feels wrong.**

RageShip is an open-source skill for coding agents. You direct the work in plain language; the agent turns your feedback into testable changes and leaves a handoff for the next engineer.

[Install](#install) · [See the workflow](#what-rageship-adds) · [Read the evidence](docs/evidence.md)

## “Keep A’s layout. Give it B’s colors.”

*Illustrative dialogue using fake game-jam data. This is not a recorded run or a benchmark result.*

> **You:** Build a private countdown screen for a game jam. Put two styles side by side so I can compare them. Don't publish anything.
>
> **Agent:** Preview A has a big countdown; B uses brighter colors. Both are still private.
>
> **You:** Keep A’s layout, use B’s colors, and keep both originals.
>
> **Agent:** The hybrid is preview C. A and B are unchanged. I replayed “open the comparison and switch between all three.” That passed locally. A real-device check is still open; nothing was published.

## Install

From the root of **the project you want to work on**, use the matching folder and invocation:

| Host | Set `host_dir` to | Invoke |
| --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `.agents/skills` | `$rageship` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills` | `/rageship` |

The Git and POSIX shell commands below copy **v0.6.1** into that project only. They do not execute downloaded scripts or replace an existing install. For Claude Code, change the first line before running.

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
  git clone --depth 1 --branch v0.6.1 https://github.com/moathabuhamad/rageship.git "$tmp/source"
  mkdir -p "$host_dir"
  cp -R "$tmp/source/rageship" "$host_dir/rageship"
)
```

Open the project in your coding agent, invoke the skill, and try the first prompt above. You can type or use a voice turn your host explicitly submits. RageShip does not supply a microphone or interpret recordings on its own.

## What RageShip adds

1. **Keep the vision.** If the goal is a whole city, the agent can split up the engineering without shrinking the preview to a single street.
2. **Compare before changing.** Label variations, preserve the originals, and tie feedback to the exact preview you meant.
3. **Check the real journey.** Replay what a user does, distinguish working features from mocks and skipped checks, and keep publishing a separate decision.
4. **Leave a handoff, not a chat log.** Keep requirements, architectural decisions, evidence, and recovery steps in the repo.

RageShip is [instructions for a coding agent](rageship/SKILL.md), not hosting, isolation, a permission boundary, or a Roblox Studio integration. Review skills before installing them into a project with sensitive access. The skill has no service, API key, or package dependencies. Python 3 is only needed for the optional local checkers and tests.

## Evidence and limits

In [an exploratory cold-handoff pilot](docs/evidence.md), builds with and without RageShip tied on checklist and game behavior. RageShip left more complete handoff notes, but did not show a reliable speed advantage. No human team, live voice, or production deployment was tested.

Run `python3 scripts/validate.py` from this repository's root. The local checkers validate [record structure](examples/README.md); they don't verify that referenced evidence is genuine or grant approval to release.

[Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Changelog](CHANGELOG.md) · [MIT License](LICENSE)
