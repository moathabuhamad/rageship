# RageShip

![RageShip. Born from rageprompting. Built for shipping. A fierce paper boat with a lightning bolt sail faces three calm robots working on a racing game, a print shop and a project board.](docs/assets/rageship-hero.svg)

**RageShip helps you build software with a coding agent, even if you've never written code.**

Say you're making a racing game. You like the way the car drifts, but the camera tips every time you turn. You can tell your agent exactly that. It can steady the camera, replay the turn and check that the car still drifts the way you like.

RageShip is one [Agent Skill](https://agentskills.io/specification) for Codex, Claude Code and other compatible coding agents. It guides your agent as it researches how people will use your software, figures out what expertise the job calls for and builds a private version you can try. You can start with an empty folder or bring an existing project. You decide what goes live.

[Install](#install) · [Try it](#try-it-in-an-empty-folder) · [How it works](docs/how-rageship-works.md) · [Technical reference](docs/technical-reference.md)

<a id="get-started"></a>

## Install

Open a project folder in your coding agent. Paste this into the chat.

```text
Install the RageShip skill from https://github.com/moathabuhamad/rageship
for this project. Check that you can use it here. Keep my other
project instructions intact.
```

For the first request, type `$rageship` in Codex or `/rageship` in Claude Code, then describe your idea. After that, talk normally. If your agent misses the skill in a new session, call it by name again.

<details>
<summary>Install it yourself</summary>

With [Node.js 22.20 or newer](https://github.com/vercel-labs/skills#quick-start), run the Skills CLI in your project folder and choose your coding agent. For Claude Code, create the `.claude/skills/` folder first.

```sh
npx skills add moathabuhamad/rageship --skill rageship
```

To set up both Codex and Claude Code in a fresh project, run these two commands.

```sh
mkdir -p .claude/skills
npx skills add moathabuhamad/rageship --skill rageship --agent codex claude-code
```

Without Node.js or Git, [download the repository ZIP](https://github.com/moathabuhamad/rageship/archive/refs/heads/main.zip), extract it and copy the whole [`rageship/` folder](rageship/) into your agent's skills directory. Keep `SKILL.md`, `references/` and `assets/` together. The project paths are [`.agents/skills/rageship/` for Codex](https://learn.chatgpt.com/docs/build-skills) and [`.claude/skills/rageship/` for Claude Code](https://code.claude.com/docs/en/skills). Reopen the project if the agent doesn't see it.

The skill is Markdown only. It starts no background service. See [installation and troubleshooting](docs/technical-reference.md#install-update-and-remove) to check where it landed, update it or remove it.

</details>

## Try it in an empty folder

```text
Build a private shop for my photos. I print 25 copies of each photo
and set two aside for my gallery. Use sample photos and pretend payments.
```

Open a photo in the preview. It should show **23 copies for sale**. Buy one with a pretend payment and refresh the page. You should see 22.

Now tell your agent, **“I also sell at art fairs.”** Do those sales come out of the same 23? If so, try selling the last print at the fair while someone buys it online. Only one sale should go through. [See how that decision changes the build](docs/how-rageship-works.md#check-the-rule-and-the-software-separately).

## Where the name comes from

Rageprompting is what happens on the third try. You asked for one change, the agent changed four things, and now you're typing in capitals.

> Make the cars feel heavier.
>
> WHY DID YOU MAKE THEM SLOWER?
>
> NOW THE DRIFTING IS BROKEN. I TOLD YOU TO KEEP THE OLD HANDLING!

“Heavier” could mean the way the car leans, brakes or sounds. Here's one way to try out the lean.

> **You** — Make the cars feel heavier. Keep the speed and the drift.
>
> **RageShip** — Try the harbor lap. A is the car you kept yesterday. B leans into the turn a little more. I checked the top speed and when the drift starts. Both match A.
>
> **You** — B feels better. Keep that lean, but the camera should stay still.
>
> **RageShip** — The car still leans and the camera stays level. Try the hairpin again. Yesterday's version is still saved.

When the agent [replays the same lap](docs/technical-reference.md#how-intent-travels), it can see whether the camera keeps swinging after the car straightens out. If two fixes miss, it [checks what both attempts assumed](docs/how-rageship-works.md#when-a-fix-keeps-missing) before trying a third.

Suppose the camera code changes how much the car skids. The agent can give the camera just the lean angle it needs to draw the view. Then it can [save a test for the next change](docs/technical-reference.md#how-a-correction-survives-the-next-change). That test should catch the lost drift on the old version and pass on the repair.

<a id="the-expertise-follows-the-product"></a>

## What your agent needs to figure out

You can describe a game, a shop or a tool for your team without knowing which specialists you'd need to build it.

| You say | What RageShip has to work out |
| --- | --- |
| "A racing game where my friends and I build cars and race each other." | How do steering, animation and sound affect the feel of a turn? What happens when a player reconnects? How do you settle a disputed finish? |
| "A site where photographers sell limited-edition prints." | How long should checkout hold a print? What if two people pay at once? Who needs to hear when an edition sells out? |
| "A feedback tracker for small creative agencies." | Which version did the client approve? Who can sign off, which comments stay private and what closes a round of feedback? |

Your agent looks at [how people work today](rageship/references/discovery.md), checks current sources where it can and [chooses tools that fit](rageship/references/practice.md). It saves the rules, sources and decisions [in your project](docs/technical-reference.md#records-written-in-the-creators-project) so you can pick up where you left off. When you add something like sales at fairs, it [works out what else needs attention](rageship/references/aspects.md).

You can stay in one conversation. If your tools support other agents, the one you're talking to can split up the work. Otherwise it handles each part in turn and tells you when it reviewed its own work.

If you say “I want to finish it tomorrow,” the agent should [check that your work survives](docs/how-rageship-works.md#what-finish-it-tomorrow-means) a restart, a failed save and an edit in another window.

## You decide what ships

- **Try.** Open a private preview. Ask for changes, compare versions or undo an edit.
- **Keep.** Save the version you like. It stays private and recoverable.
- **Publish.** You approve the exact version, the destination and who can use it. RageShip walks you through account setup and checks the live result when it has access.
- **Look after it.** When you come back, RageShip [checks for errors, backup problems and security advisories](rageship/references/experts/operations.md). Alerts between sessions need a monitoring service.

## How big can the idea be?

Start with one playable race, one sale or one round of feedback. Try it, keep what works and build out the rest from there.

RageShip [matches launch checks to risk](rageship/references/release.md). A simple portfolio with no accounts or tracking can go live after basic checks. A product with sign-in or hosted checkout needs tests, a recovery plan and a rehearsal first. Features that handle card numbers directly, sensitive health or financial records, or children's data stay in a private test version until independent review and sign-off from a qualified person.

### What depends on your coding agent

- Your agent's settings and your project's permissions control which tools the agent can use. RageShip gives the agent instructions but can't block a tool call.
- Without web access, the agent relies on what you tell it and what it can find in your project. It flags assumptions it still needs to check.
- If neither you nor a reliable source can settle a question that needs professional judgment, the agent tells you who to ask and helps you phrase the question.

## For technical readers

| If you want | Read |
| --- | --- |
| Follow a request from idea to release | [How RageShip works](docs/how-rageship-works.md) |
| Inspect how the agent chooses expertise and shares decisions | [Intent and corrections](docs/technical-reference.md#how-intent-travels) · [Routing](docs/technical-reference.md#how-a-request-is-routed) · [Project files](docs/technical-reference.md#records-written-in-the-creators-project) · [Technology choices](docs/technical-reference.md#how-technology-gets-chosen) |
| Check the last-print example or prepare a release | [Rule to test](docs/technical-reference.md#tracing-a-rule-to-a-check) · [Release tiers](docs/technical-reference.md#tiers) · [Host controls](docs/technical-reference.md#controls-to-add-around-it) |
| The instructions the agent reads | [`rageship/SKILL.md`](rageship/SKILL.md) and [`rageship/references/`](rageship/references/) |
| The reasoning and sources behind the design | [Sources](docs/sources.md) |

[Brand kit](docs/brand.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Changelog](CHANGELOG.md) · [MIT license](LICENSE)
