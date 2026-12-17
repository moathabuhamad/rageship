# RageShip

**Build out loud. Stay in control.**

![RageShip garage zine: a hand-built robot gets a salvaged wheel under the note “Give it B’s wheels.”](docs/assets/rageship-hero.svg)

RageShip is a free, open-source skill for coding agents. Describe the software you want in your own words, even if you don't code. Try it privately, tell the agent what feels off, and decide what to keep or ship. The agent handles the engineering and leaves a project someone else can pick up.

> **You:** “I want a whole robot city. Put three robot designs in a garage. Give C the wheels from B. Keep the lighting. Don’t publish it.”
>
> **RageShip:** Keep the city as the goal. Make a new robot without overwriting the originals. Check the wheels and lighting on the new preview. Leave publishing alone.

*Illustrative example, not a recorded run.* [Install](#install) · [How it works](#how-it-works) · [Inside the skill](#inside-the-skill)

## Install

From your project directory, with Node.js and [Vercel's Skills CLI](https://github.com/vercel-labs/skills):

```sh
npx skills add moathabuhamad/rageship --skill rageship
```

Choose your coding agent when prompted. This installs the portable skill. Python 3.9+ runs the optional checks. Open the project and ask for what you want as usual. [Codex](https://learn.chatgpt.com/docs/build-skills) and [Claude Code](https://code.claude.com/docs/en/skills) can pick up RageShip when the request fits. Use the project-scoped setup prompt below if you want it to be the default for this project. If your agent misses it, use **`$rageship`** in Codex or **`/rageship`** in Claude Code. No separate commands for design, review, or handoff.

To make it the default for this project, paste the following request into your agent.

> Install RageShip for this project from https://github.com/moathabuhamad/rageship. Add one line to this project’s agent instructions (AGENTS.md for Codex or CLAUDE.md for Claude Code): “Use the installed RageShip skill when I ask to build, change, review, or ship this product.” Preserve existing instructions and don’t change global settings.

### Optional Claude Code plugin

For an extra release prompt, direct credential-file protection and a read-only reviewer, use the plugin instead of installing the bare skill twice. Review [what the hooks do](docs/claude-code.md) first. In a compatible Claude Code session run

```text
/plugin install rageship --marketplace moathabuhamad/rageship
```

Invoke `/rageship:rageship` or ask for the `rageship:reviewer` agent. Codex uses the portable skill above. Installing the plugin grants no deployment access.

## How it works

1. **Say what you want.** Type or submit a voice turn through your coding agent. You don't need a spec. RageShip turns the brief into something the team can build and check without shrinking the idea.
2. **Try it, change it, keep what works.** The agent applies the checks your change needs and shows a private preview when your tools support one. Small fixes stay small. It flags a gotcha only when it matters to your project. Use an in-preview chooser when supported, or compare labeled options by text or voice. Borrow a detail, keep the original, or say “undo that.” It's your call, not the agent's.
3. **Check it and decide what ships.** The agent tests the actual path and tells you what passed, what was simulated, and what it couldn't verify. Liking a preview doesn't publish it. Publishing needs separate approval for the exact build and destination.

[Creator control contract](rageship/references/creator-control.md) · [How RageShip gives advice](rageship/references/creator-advice.md) · [Review gallery](rageship/references/review-gallery.md)

## What counts as ready

A solo creator can finish a local prototype or a low-risk site with working checks. A shared service adds access, load and recovery checks. For real payments, personal data and other high-risk operations, the agent builds a working test version and prepares a focused review for a qualified person before live use.

- [Engineering defaults](rageship/references/engineering.md) cover common stacks, authorization, retries, pagination, backups and failure tests.
- [Local verification](rageship/references/preview-evidence.md) runs approved tests and user journeys, scans for selected secret patterns and can call an installed dependency auditor with permission.
- [Release tiers](rageship/references/quality-and-release.md) and [deployment paths](rageship/references/deploy.md) cover static sites, apps, stores, games and downloadable tools.
- [Ten paired trials](evals/README.md) show exactly what we tested and where the skill helped. Both groups passed the coding probes. The observed difference was preview navigation.

## Inside the skill

| Job | What RageShip asks the agent to do |
| --- | --- |
| **Product & requirements** | Turn a messy brief into a user journey, constraints, and acceptance checks. Ask one question when the answer changes the build; otherwise work from an explicit assumption. [Requirements & creator experience](rageship/references/creator-experience.md) |
| **Software architect** | Pick a design that fits the constraints, define component boundaries and data flow, and record tradeoffs as architecture decision records. Divide the engineering without cutting the creator’s scope. [Architecture & clean code](rageship/references/architecture.md) |
| **Design & feedback** | Label variations, keep the originals, and apply feedback to the exact preview the creator meant. Give the creator something to try, not a list of implementation details. [Review gallery](rageship/references/review-gallery.md) |
| **Project memory** | Keep the brief, last accepted preview, decisions, and test evidence in Markdown in the repo. A fresh agent can pick up where you left off without an old chat or a hosted wiki. Raw voice and secrets stay out. [Project memory](rageship/references/project-memory.md) |
| **Domain research** | Reuse applicable rules. Check primary sources when a platform, version or business boundary is uncertain. [Domain research](rageship/references/domain-research.md) |
| **Agent management** | Choose relevant design, engineering and review capabilities. Parallelize independent tasks only when the host can enforce limits. One coordinator keeps the project moving and checks the combined result. [Adaptive coordination](rageship/references/coordination.md) · [Task template](rageship/assets/templates/task.json) |
| **Engineering & verification** | Work with Git checkpoints. Re-run the actual user journey on the exact revision. Set performance budgets and seek independent defensive review for sensitive changes. Show what's verified, mocked, or still untested. [Preview evidence](rageship/references/preview-evidence.md) · [Security](rageship/references/security-review.md) · [Performance](rageship/references/performance.md) |
| **Release & handoff** | Leave setup, specs, decisions, verification, and recovery instructions behind. Keep deployment and publishing separate from approving a preview. [Quality & release](rageship/references/quality-and-release.md) · [Team handoff](rageship/references/team-handoff.md) |

Use text or a voice turn your host explicitly submits. RageShip does not listen to background audio, install a Roblox integration, host your app, or grant access to publish. The host enforces permissions. No workflow guarantees security, performance or capacity.

[Technical architecture and diagrams](docs/how-rageship-works.md) · [Skill instructions](rageship/SKILL.md) · [Sources](docs/sources.md) · [Landing page source and deploy guide](site/README.md) · [Brand kit](docs/brand.md) · [Contributing](CONTRIBUTING.md) · [Security policy](SECURITY.md) · [Changelog](CHANGELOG.md) · [MIT license](LICENSE)
