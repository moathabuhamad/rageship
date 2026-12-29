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

Without Node.js or Git, [download the repository ZIP](https://github.com/moathabuhamad/rageship/archive/refs/heads/main.zip), extract it and copy the whole [`rageship/` folder](rageship/) into your agent's skills directory. Keep `SKILL.md` and `references/` together. The project paths are [`.agents/skills/rageship/` for Codex](https://learn.chatgpt.com/docs/build-skills) and [`.claude/skills/rageship/` for Claude Code](https://code.claude.com/docs/en/skills). Reopen the project if the agent doesn't see it.

The skill is Markdown only and starts no background service. See [installation and troubleshooting](docs/technical-reference.md#install-update-and-remove) to check where it landed, update it or remove it.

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

## What your agent needs to figure out

You might start with “I want fewer emails about revisions.” Can the client tell which version they're approving? Can you find their answer without searching your inbox?

Your agent [learns the job](rageship/SKILL.md) before it builds the real thing, including the odd cases you'd never think to mention. The first version should run today on the devices you named.

### The software team behind you

You know how a double booking happens. A software team knows what to build with, how to split the work into parts, where your information should live and what will hurt in two years. Your agent [does that part](docs/how-rageship-works.md#what-the-engineers-would-argue-about) before it builds. It compares the simplest technology that could do the job with the strongest alternative, checks today's versions and prices and writes down what the choice rules out.

You don't have to follow any of that. When the product is ready to try, you get three plain lines about how it's built.

> - It's one small program with one data file (Node and SQLite), so there's little to look after and one copy saves everything.
> - The payment company would be the hardest thing to change later, because it also handles your VAT.
> - You've outgrown it when your files pass about 10 GB.

The engineer's word comes once, in brackets, so you can use it with a developer.

The code matters too, even if you never open it. Your agent keeps each rule in one place. While it builds, a helper makes its own version from your message alone. Another helper, who isn't told which is which, uses both and says which one you'd keep. Two more try to break yours and write its tests. Your agent fixes what turns up and matches whatever the other one did better. We tested an earlier copy of this version, without those helpers, on [16 requests nobody had tuned it for](evals/results/0.24.0.md). AI reviewers who didn't know which was which preferred the code built with RageShip all 16 times, over the same agent told to bring in best practices. Its products had about a third as many harmful faults, and they took 1.8 times as long. Reviewers also found the product a better fit for the person 10 times out of 16. That misses [the 13 we'd set](evals/protocol.md#the-bar), so we've changed the skill since, and it will be tested again before release.

Your decisions are saved [in your project](docs/technical-reference.md#records-written-in-the-creators-project), so you can pick up later.

### When you want your own version of a big program

Try “Create an AutoCAD clone.” Your agent first [learns the trade](docs/how-rageship-works.md#when-you-want-your-own-autocad). It finds out how people in that job work and why their drawings get sent back, studies open products of the same kind and tests which technology can carry the hardest part. Then your agent builds one whole job properly, and a fresh helper tries it as someone switching from the product you named.

### When you don't know what you want

Say so. Your agent can [show you choices](rageship/references/choices.md). Suppose your team emails you about every purchase.

- **Looks.** The same screen, laid out two or three ways. “B, with A's colors” is a complete answer.
- **Features you hadn't thought of.** “When someone asks for a thing you bought last month, the list could say so.”
- **Rules only you can settle.** See what happens to the same order if big purchases need a second yes.

You can also send a [rough drawing](rageship/references/interpretation.md), a photo of the form you use now or a recording.

How people get in is up to you. If you want a login page, it [should work for real in the first version](rageship/references/security.md). If you don't, you can still switch between made-up people and see what each of them would see.

## You decide what ships

- **Try.** Open a [private copy](rageship/references/changes.md), kept apart from your real entries. Ask for changes, compare or undo.
- **Keep.** Save the version you like. It stays private and recoverable.
- **Publish.** You approve the exact version, the place, the cost and who can open it. RageShip walks you through account setup and checks the live result when it has access.
- **Look after it.** When you come back, RageShip [checks the live version](rageship/references/release.md), the last saved copy and security notices. Nobody watches between sessions unless a service does.

A part that takes card numbers itself or could injure someone stays in test mode until someone qualified has checked it.

RageShip guides your agent. Its tools and permissions [determine what it can do](docs/how-rageship-works.md#what-the-host-provides). If it can't check something, it should tell you.

## Read more

[Skill instructions](rageship/SKILL.md) · [Playbooks](rageship/references/) · [Sources](docs/sources.md) · [Brand kit](docs/brand.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Changelog](CHANGELOG.md) · [MIT license](LICENSE)
