# RageShip

**Build out loud. Stay in control.**

![RageShip garage illustration showing a robot with a salvaged wheel](docs/assets/rageship-hero.svg)

RageShip is a skill for coding agents. Describe what you want to build or change, try a private version, and decide what to keep. The agent uses your existing project tools to make and check the change.

> “Give C the wheels from B. Keep the lighting. Let me try it before anything goes live.”

The agent keeps both originals, makes a new version and checks the wheels and lighting together. Trying a design leaves your saved choice alone. Keeping it still leaves the project private.

## Install

From your project directory, use Node.js and the [Skills CLI](https://github.com/vercel-labs/skills).

```sh
npx skills add moathabuhamad/rageship --skill rageship
```

Choose your coding agent and open the project. Ask in your own words. If your agent misses the skill, use `$rageship` in Codex or `/rageship` in Claude Code. The portable skill needs no Python runtime.

To make it the default for this project, ask your agent to add the following line to the project's `AGENTS.md` or `CLAUDE.md` while preserving existing instructions.

> Use the installed RageShip skill when I ask to build, change, review, or ship this product.

### Optional Claude Code plugin

For a read-only reviewer and permission prompts on common release commands, choose the [Claude Code plugin](docs/claude-code.md). It includes the same skill. Its hooks require Python 3.9+.

```text
/plugin marketplace add moathabuhamad/rageship
/plugin install rageship@rageship-tools
```

Invoke `/rageship:rageship` or ask for the `rageship:reviewer` agent.

## How it works

- **Build or fix.** Small edits stay focused. Larger changes use [engineering defaults](rageship/references/engineering.md) and [coordination](rageship/references/coordination.md) where needed.
- **Try and revise.** Compare [labeled previews](rageship/references/review-gallery.md), mix details, undo a change or keep a specific version. [Creator control](rageship/references/creator-control.md) explains how your choices carry forward.
- **Check the result.** The agent uses the project's tests and tries the affected path. It tells you what worked, what was simulated and what remains unchecked.
- **Ship or hand off.** [Release guidance](rageship/references/quality-and-release.md) covers risk and recovery. Publishing needs separate approval for the build and destination. [Team handoff](rageship/references/team-handoff.md) uses existing project docs.

Your coding host supplies the tools, preview capabilities and permissions. RageShip provides instructions. It doesn't host your project or grant access to publish.

[Skill](rageship/SKILL.md) · [Technical guide](docs/how-rageship-works.md) · [Sources](docs/sources.md) · [Brand kit](docs/brand.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Changelog](CHANGELOG.md) · [MIT license](LICENSE)
