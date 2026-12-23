# RageShip

![RageShip. Born from rageprompting. Built for shipping. A fierce paper boat with a lightning bolt sail faces three calm robots working on a racing game, a print shop and a project board.](docs/assets/rageship-hero.svg)

**Start with the part of your idea you can picture.**

> I want to draw little cartoons like a flip book. Can I see the last drawing faintly while I draw the next one?

RageShip helps your coding agent build software with you, even if you've never written code. In this example, you could draw a bouncing ball, add a few frames and press Play. Maybe the last drawing gets in the way. Tell your agent to make it fainter.

You can work out what you like by trying it. Your agent handles the engineering, from getting the drawings to move to making sure you can [open them again tomorrow](docs/how-rageship-works.md#what-finish-it-tomorrow-means). You decide what goes live.

RageShip is one [Agent Skill](https://agentskills.io/specification) for Codex, Claude Code and other compatible coding agents. Bring an existing project or start in an empty folder.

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

If two fixes miss, your agent [checks what both attempts assumed](docs/how-rageship-works.md#when-a-fix-keeps-missing). It can [save a test for the next change](docs/technical-reference.md#how-a-correction-survives-the-next-change) so the car keeps drifting the way you like.

<a id="the-expertise-follows-the-product"></a>

## What your agent needs to figure out

You might start with “I want fewer emails about revisions.” Try sending a sample design back for changes. Can the client tell which version they're approving? Can you find their answer without digging through your inbox?

Your agent [learns how you work](rageship/references/discovery.md) and [chooses tools that fit](rageship/references/practice.md). If your friends will join your game in Roblox, that's where the agent should build it. If they need to play by tapping a link, [that changes the choice](docs/how-rageship-works.md#where-will-you-play-it).

Your agent keeps building after the first preview. It saves important decisions [in your project](docs/technical-reference.md#records-written-in-the-creators-project) so you can pick up where you left off.

### When you don't know what you want

Say so. Your agent can [show you choices](rageship/references/choices.md) and let you react. Suppose your team emails you whenever they need to buy something.

- **Looks.** The same screen in two or three styles. “B, with A's colors” is a complete answer.
- **Features you might not have thought of.** “When a manager is on holiday, someone else can answer for them.” Pick it, or leave it out.
- **Rules only you can settle.** See what happens to the same order if big purchases need a second yes.

For something other people will rely on, your agent also [thinks through the whole situation](rageship/references/experts/solution.md). Who joins and leaves? What happens to the spreadsheet you use now? Who can show what was approved six months later?

How people get in is up to you. If you want a login page, it can be there from the first version. If you don't, you can switch between sample people to see what each one sees.

Often you don't have to wait for launch. When a mistake couldn't hurt anyone, you can start with your own list on your own computer the same day. Your agent says what that takes, such as a password and a weekly copy.

The code matters too, even if you never open it. Your agent keeps [each business rule in one place](rageship/references/experts/code-design.md) and writes down how the product is built. Then it [reviews the code](rageship/references/experts/code-review.md), uses the product on a busy day and breaks things on purpose. In [three early comparisons](evals/results/0.23.0.md), reviewers preferred the code built with RageShip. It took longer and still had bugs, and the test itself had flaws. A [stricter one](evals/protocol.md) comes next.

You can point at things too. Send a rough drawing, a photo of the form you use today or a recording of how it should move.

## You decide what ships

- **Try.** Open a private preview. Ask for changes, compare versions or undo an edit.
- **Keep.** Save the version you like. It stays private and recoverable.
- **Publish.** You approve the exact version, the destination and who can use it. RageShip walks you through account setup and checks the live result when it has access.
- **Look after it.** When you come back, RageShip [checks for errors, backup problems and security advisories](rageship/references/experts/operations.md). Alerts between sessions need a monitoring service.

## How big can the idea be?

A private print shop can grow to handle orders online and at fairs. Before taking real payments, your agent needs to [check access, test failures and rehearse recovery](rageship/references/release.md). High-risk work such as handling card numbers directly needs independent review and qualified sign-off before live use.

RageShip guides your agent. Its tools and permissions determine what it can do. If it can't check a source, run a test or try the product on your device, it should tell you what's still uncertain.

## For technical readers

[How RageShip works](docs/how-rageship-works.md) · [Technical reference](docs/technical-reference.md) · [Skill instructions](rageship/SKILL.md) · [Playbooks](rageship/references/) · [Sources](docs/sources.md)

[Brand kit](docs/brand.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Changelog](CHANGELOG.md) · [MIT license](LICENSE)
