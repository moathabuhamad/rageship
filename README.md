# RageShip

![RageShip. Born from rageprompting. Built for shipping. A fierce paper boat with a lightning bolt sail faces three calm robots working on a racing game, a print shop and a project board.](docs/assets/rageship-hero.svg)

**Describe what you want to build. RageShip figures out what it takes, assembles the right expertise, researches the best way to build it, and manages delivery while you remain in creative control.**

**You don't need to know what it's called. You just need to know what you want.** An example, a rough feeling or a correction is enough to start.

RageShip is one [Agent Skill](https://agentskills.io/specification) for Codex, Claude Code and other compatible coding agents. It is for people with a product in their head and no engineering background. You can start from an empty folder.

[Install](#install) · [Try it](#try-it-in-an-empty-folder) · [How it works](docs/how-rageship-works.md) · [Technical reference](docs/technical-reference.md) · [One-page overview](docs/assets/rageship-overview.pdf)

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

Now tell your agent, **“I also sell at art fairs.”** Do those sales come out of the same 23? That's a decision for you. If they do, RageShip should make sure the shop and the person at the fair can't both sell the last print. [See how that decision changes the build](docs/how-rageship-works.md#check-the-rule-and-the-software-separately).

## Where the name comes from

Rageprompting is what happens on the third try. You asked for one change, the agent changed four things, and now you are typing in capitals.

> Make the cars feel heavier.
>
> WHY DID YOU MAKE THEM SLOWER?
>
> NOW THE DRIFTING IS BROKEN. I TOLD YOU TO KEEP THE OLD HANDLING!

“Heavier” could mean the way the car leans, brakes or sounds. Here's how the conversation could go.

> **You** — Make the cars feel heavier. Keep the speed and the drift.
>
> **RageShip** — Try the harbor lap. A is the car you kept yesterday. B leans into the turn a little more. I checked the top speed and when the drift starts. Both match A.
>
> **You** — B feels better. Keep that lean, but the camera should stay still.
>
> **RageShip** — The car still leans and the camera stays level. Try the hairpin again. Yesterday's version is still saved.

RageShip asks the agent to [replay the same lap](docs/technical-reference.md#how-intent-travels) and check what you wanted to keep. If the car stops turning but the view keeps swinging, the camera is the first thing to try. After two failed fixes it [checks what both attempts assumed](docs/how-rageship-works.md#when-a-fix-keeps-missing) before changing anything else.

## The expertise follows the product

You never pick the specialists. The agent works out what each product needs from how its users behave, and that changes from one idea to the next.

| You say | What RageShip has to work out |
| --- | --- |
| "A racing game where my friends and I build cars and race each other." | How steering, animation and sound add up to a car that feels right. What happens to a race when one player drops and reconnects. How to settle the result fairly when players disagree. |
| "A site where photographers sell limited-edition prints." | What happens when two buyers pay for the last print in an edition at the same moment. How long a print is held while someone checks out. Who gets told when an edition sells out. |
| "A feedback tracker for small creative agencies." | Which version of a file the client approved, and who is allowed to approve it. What a client sees compared with what the team sees. How a round of feedback closes. |

The agent starts with [how people work today](rageship/references/discovery.md), checks current sources where it can and [chooses tools that fit](rageship/references/practice.md). It saves the rules, sources and decisions [in your project](docs/technical-reference.md#records-written-in-the-creators-project). Next time, you can pick up where you left off. When the idea changes, the agent [revisits the expertise it needs](rageship/references/aspects.md).

You talk to one agent. It can split the work among other agents when your tools allow it. Otherwise it handles each part in turn and tells you when it reviewed its own work.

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

- RageShip is guidance your agent follows. It cannot block a tool call or enforce a permission. Your agent host and your project's own settings do that.
- The agent can only research what it can reach. Without web access it works from what you tell it and marks its assumptions as provisional.
- If the product depends on professional knowledge that neither you nor a reliable source can supply, RageShip names the kind of expert to ask and prepares the question. It does not invent the answer.

## For technical readers

| If you want | Read |
| --- | --- |
| Inspect a real session with a scripted change of direction | [Radio cue board example](examples/README.md) |
| Follow a request from idea to release | [How RageShip works](docs/how-rageship-works.md) |
| Inspect how the agent chooses expertise and shares decisions | [Intent and corrections](docs/technical-reference.md#how-intent-travels) · [Routing](docs/technical-reference.md#how-a-request-is-routed) · [Project files](docs/technical-reference.md#records-written-in-the-creators-project) · [Technology choices](docs/technical-reference.md#how-technology-gets-chosen) |
| Check the last-print example or prepare a release | [Rule to test](docs/technical-reference.md#tracing-a-rule-to-a-check) · [Release tiers](docs/technical-reference.md#tiers) · [Host controls](docs/technical-reference.md#controls-to-add-around-it) |
| The instructions the agent reads | [`rageship/SKILL.md`](rageship/SKILL.md) and [`rageship/references/`](rageship/references/) |
| The reasoning and sources behind the design | [Sources](docs/sources.md) |

[Brand kit](docs/brand.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Changelog](CHANGELOG.md) · [MIT license](LICENSE)
