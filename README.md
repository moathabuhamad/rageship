# RageShip

![RageShip garage zine: a scrappy robot wears a salvaged wheel under the note “Give it B’s wheels.”](docs/assets/rageship-hero.svg)

**You're the creative director. Your coding agent is the engineering team.**

Describe the thing you want in your own words. RageShip is an open-source skill that gives your coding agent a way to turn that brief into a design, a private build you can play with, and a repo someone else can actually take over.

> **You:** “I want a whole robot city. Put the three builds in a garage. Give C the wheels from B. Don’t publish it.”
>
> **RageShip:** Keep the whole city in scope. Split the engineering, not the vision. Save the original variants, build a new revision, and replay the garage visit in that revision before saying it works.

*Illustrative prompt, not a recorded run.* [Install](#install) · [What the skill does](#what-the-skill-does) · [What we've tested](#what-weve-tested)

## Install

From your project directory, with Node.js and [Vercel's Skills CLI](https://github.com/vercel-labs/skills):

```sh
npx skills add moathabuhamad/rageship --skill rageship
```

Choose your coding agent when prompted. Invoke **`$rageship`** in [Codex](https://learn.chatgpt.com/docs/build-skills) or **`/rageship`** in [Claude Code](https://code.claude.com/docs/en/skills). Try the prompt above, or describe something of your own.

No Node.js? Download the [tagged source ZIP](https://github.com/moathabuhamad/rageship/releases/tag/v0.6.1), unzip it, and copy the inner `rageship/` folder to `.agents/skills/` for Codex or `.claude/skills/` for Claude Code. Review the [skill instructions](rageship/SKILL.md) before installing into a project with sensitive access.

## What the skill does

| Job | What RageShip asks the agent to do |
| --- | --- |
| **Product & requirements** | Turn a messy brief into a user journey, constraints, and acceptance checks. Ask one question when the answer changes the build; otherwise work from an explicit assumption. [Requirements & creator experience](rageship/references/creator-experience.md) |
| **Software architect** | Pick a design that fits the constraints, define component boundaries and data flow, and record tradeoffs as architecture decision records. Divide the engineering without cutting the creator’s scope. [Architecture & clean code](rageship/references/architecture.md) |
| **Design & feedback** | Label variations, keep the originals, and apply feedback to the exact preview the creator meant. Give the creator something to try, not a list of implementation details. [Review gallery](rageship/references/review-gallery.md) |
| **Project memory** | Keep the brief, last accepted preview, decisions, and test evidence in Markdown in the repo. A fresh agent can pick up where you left off without an old chat or a hosted wiki. Raw voice and secrets stay out. [Project memory](rageship/references/project-memory.md) |
| **Agent management** | Pick specialists for the job: product, design, 3D, engineering, or security. Parallelize independent tasks only when the host can enforce limits. One coordinator integrates and verifies; otherwise work sequentially. [Specialist team](rageship/references/team.md) · [Swarm playbook](rageship/references/swarm.md) |
| **Engineering & verification** | Work with Git checkpoints. Re-run the actual user journey on the exact revision. Set performance budgets and seek independent defensive review for sensitive changes. Show what's verified, mocked, or still untested. [Preview evidence](rageship/references/preview-evidence.md) · [Security](rageship/references/security-review.md) · [Performance](rageship/references/performance.md) |
| **Release & handoff** | Leave setup, specs, decisions, verification, and recovery instructions behind. Keep deployment and publishing separate from approving a preview. [Quality & release](rageship/references/quality-and-release.md) · [Team handoff](rageship/references/team-handoff.md) |

Use text or a voice turn your host explicitly submits. RageShip does not listen to background audio, install a Roblox integration, host your app, or grant access to publish. It is workflow guidance, not a security boundary.

## What we've tested

In a [small blind takeover pilot](docs/evidence.md), AI reviewers with and without RageShip completed the same web and game changes. The builds with RageShip left more complete handoff notes. The pilot did **not** show a reliable speed advantage or test a human team, live voice, or a production rollout.

The [local checkers](examples/README.md) validate record structure, not the truth of the underlying evidence. Run `python3 scripts/validate.py` from the repository root to test them.

[Contributing](CONTRIBUTING.md) · [Security policy](SECURITY.md) · [Changelog](CHANGELOG.md) · [MIT license](LICENSE)
