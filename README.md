# RageShip

![RageShip. Your idea. The right team behind it. A potter directs her booking page while three little robots research, design and check it.](docs/assets/rageship-studio.jpg)

**Describe what you want to build. RageShip figures out what it takes, assembles the right expertise, researches the best way to build it, and manages delivery while you remain in creative control.**

RageShip is a single [Agent Skill](https://agentskills.io/specification) for Codex, Claude Code and other compatible coding agents. It turns your agent into a product partner who learns how your work gets done. You can start with an empty folder or a half-built app, even if you’ve never written code.

[Get started](#get-started) · [One-page overview](docs/assets/rageship-overview.pdf) · [How it works](docs/how-rageship-works.md)

## Start with the problem

Imagine you run a pottery studio.

> **You** — I have six wheels. Last Saturday seven people turned up. Can you make me a booking page?

> **RageShip** — Can students book all six wheels, or do you keep one for demonstrations?

> **You** — I use one for demos. The other five are for students.

That detail changes the whole page. RageShip builds a private version with five places and checks what happens when two students try to take the last one at the same time. You can try it from a student’s point of view.

> **You** — I’d also like to take a deposit.

Now the booking rules and the payment flow have to work together. RageShip checks the payment provider’s guidance and brings in the expertise to handle interrupted payments. One question might come back to you.

> **RageShip** — While someone is paying, how long should we hold their wheel before another student can book it?

That’s your call. RageShip handles the timer, the payment checks and the test for the last wheel. You can try it with pretend payments before anyone is charged.

## The expertise follows the idea

| What you want to build | What RageShip figures out behind the scenes |
| --- | --- |
| A repair shop app | How the customer approves a revised estimate and which version the mechanic sees. |
| A multiplayer racing game | How steering, animation and sound work together, and what happens when a player reconnects mid-race. |
| A restaurant ordering system | How a sold-out dish disappears from ordering while the kitchen keeps the orders it already accepted. |

RageShip starts with how you work, [researches your field](rageship/references/domain-research.md) and keeps the useful findings in your project. When your idea changes, it revisits the affected decisions and [brings in new expertise](rageship/references/coordination.md). You keep talking to the same agent. If the host can’t run separate specialists, that agent covers the work in sequence.

## You decide what ships

- **Try it.** Open a private preview. Ask for a change, compare versions or undo an edit.
- **Keep it.** Save the version you like. It stays private.
- **Publish it.** Decide which version goes live, where and for whom. RageShip walks you through any personal account steps and checks the live result when it has access.
- **Look after it.** When you return to a live project, RageShip [checks for problems](rageship/references/upkeep.md) such as missed backups or a broken booking flow. Alerts between sessions need a monitoring service.

RageShip handles setup, design, testing, security and performance checks. It tells you what worked, what’s simulated and what still needs attention. Your coding agent supplies the tools and permissions. If a decision needs expertise you don’t have, a private preview can help you show the question to someone who does. [High-risk operations](rageship/references/quality-and-release.md) require qualified human review before launch.

<a id="install"></a>

## Get started

Open a project folder in your coding agent and ask it to set up RageShip. The skill is entirely Markdown. Your agent can read it without installing a programming language or creating a sample project.

> Install the RageShip skill from moathabuhamad/rageship for this project. Check that you can find it and use it when I ask to build, change, review or ship this product. Preserve my other project instructions.

Then tell it what you want to make. If you need to call the skill directly, type `$rageship` in Codex or `/rageship` in Claude Code.

<details>
<summary>Manual installation and setup for multiple agents</summary>

Without Node.js or Git, [download the repository ZIP](https://github.com/moathabuhamad/rageship/archive/refs/heads/main.zip), extract it and copy the entire [`rageship/` folder](rageship/) into your agent’s skills directory. Keep `SKILL.md`, `references/` and `assets/` together. The project paths are [`.agents/skills/rageship/` for Codex](https://learn.chatgpt.com/docs/build-skills) and [`.claude/skills/rageship/` for Claude Code](https://code.claude.com/docs/en/skills). Reopen the project if needed.

With Node.js, run the [Skills CLI](https://github.com/vercel-labs/skills) in your project folder and choose your coding agent. For Claude Code, make sure the project has a `.claude/skills/` folder first.

```sh
npx skills add moathabuhamad/rageship --skill rageship
```

To set up both Codex and Claude Code in a fresh project, run these two commands.

```sh
mkdir -p .claude/skills
npx skills add moathabuhamad/rageship --skill rageship --agent codex claude-code
```

</details>

## Explore the project

[Skill](rageship/SKILL.md) · [Technical guide](docs/how-rageship-works.md) · [Sources](docs/sources.md) · [Brand kit](docs/brand.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Changelog](CHANGELOG.md) · [MIT license](LICENSE)
