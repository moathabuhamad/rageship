# RageShip

**Describe what you want to build. RageShip figures out what it takes, assembles the right expertise, researches the best way to build it, and manages delivery while you remain in creative control.**

![RageShip garage illustration showing a robot with a salvaged wheel](docs/assets/rageship-hero.svg)

RageShip is a skill for your coding agent. You talk to one product lead who learns how your field works and adapts as your idea changes. You can start with an empty folder and a problem in your own words.

## What it feels like

> “I teach pottery on Saturdays. I have six seats and keep getting too many bookings.”

RageShip works out how reservations should behave, builds a private page and checks what happens when two students try to book the last seat. You try the page and tell it what feels off.

> “Actually, I want to take a deposit.”

That brings payment and booking expertise into the work. RageShip checks the provider's rules and prepares a test checkout. You might hear **“If someone leaves before paying, how long should we hold their seat?”** You never have to pick a database, recruit a team or read a test log.

**Try** a version, **keep** the one you like, or ask for a change. Keeping a version leaves it private. When you want to **publish**, RageShip guides you through any account steps and confirms exactly what will go live and who can see it.

## Install

Open your project folder in your coding agent. You can ask it to set things up for you.

> Install the RageShip skill from moathabuhamad/rageship for this project and use it when I ask to build, change, review or ship this product. Preserve my other project instructions.

For manual setup, run the [Skills CLI](https://github.com/vercel-labs/skills) with Node.js in your project folder and choose your coding agent.

```sh
npx skills add moathabuhamad/rageship --skill rageship
```

Reopen your project. Ask in your own words. If your agent misses the skill, use `$rageship` in Codex or `/rageship` in Claude Code. A standing instruction in `AGENTS.md` or `CLAUDE.md` can make RageShip the default for this project.

### Optional Claude Code plugin

The [Claude Code plugin](docs/claude-code.md) includes the same skill, a read-only reviewer, project reminders and permission checks for common commands. Choose one installation method. The plugin hooks require Python 3.9+.

```text
/plugin marketplace add moathabuhamad/rageship
/plugin install rageship@rageship-tools
```

Invoke `/rageship:rageship` to start explicitly.

## Behind the scenes

- The agent [researches your industry](rageship/references/domain-research.md) before deciding who and what the project needs. It saves relevant practices in your project so future contributors can use them.
- [Specialists](rageship/references/coordination.md) work from those same decisions. The team changes when the work changes. If your host cannot delegate, one agent covers the responsibilities in sequence.
- RageShip [sets up missing tools and tests](rageship/references/bootstrap.md), checks the combined result and explains what works, what is simulated and what remains uncertain. Small edits stay small.
- You keep [creative control](rageship/references/creator-control.md). [Release guidance](rageship/references/quality-and-release.md) covers risk, recovery and when a qualified human needs to review a sensitive operation.

Your coding host supplies research access, agents, previews and execution permissions. The skill itself needs no runtime. It cannot guarantee current advice, compliance or defect-free software. It tells you when a limitation affects what you can try or safely launch.

[Skill](rageship/SKILL.md) · [Technical guide](docs/how-rageship-works.md) · [Sources](docs/sources.md) · [Brand kit](docs/brand.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Changelog](CHANGELOG.md) · [MIT license](LICENSE)
