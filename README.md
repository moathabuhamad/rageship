# RageShip

![RageShip. Born from rageprompting. Built for shipping. A fierce paper boat with a lightning bolt sail faces three calm robots working on a racing game, a print shop and a project board.](docs/assets/rageship-hero.svg)

**Start with the part of your idea you can picture.**

> I want to draw little cartoons like a flip book. Can I see the last drawing faintly while I draw the next one?

RageShip helps your coding agent build software with you, even if you've never written code. In this example, you could draw a bouncing ball, add a few frames and press Play. Maybe the last drawing gets in the way. Tell your agent to make it fainter.

You can work out what you like by trying it. The engineering is handled for you, from getting the drawings to move to making sure you can [open them again tomorrow](docs/how-rageship-works.md#what-finish-it-tomorrow-means). You decide what goes live.

A founder who hires a software company gets people who ask what the trouble is, draw the plan, know the trade, write the code and try to break it. Someone prompting alone gets none of them. RageShip [brings those roles into your chat](#the-team-in-your-chat). While you talk about what you want, they look up how your trade works and how software like yours should be built, and [save it in your project](#a-folder-that-gets-to-know-your-product) for every agent that works on it.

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

For the first request, type `$rageship` in Codex or `/rageship` in Claude Code, then describe your idea. After that, talk normally. RageShip leaves a few lines in your project that tell your agent to keep using it. If a new session misses it anyway, call it by name again.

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

## The team in your chat

Three things happen when you start something new, and they overlap.

1. **You talk with the main agent** about what you want and what goes wrong today.
2. **Research runs in the background** on your trade, the technology that fits and the best way to write this kind of software.
3. **Building agents make it** from what the first two found.

If your app can't start more than one agent, the same agent does these in order. You never have to know who to ask for.

| Who steps in | When | What they leave |
| --- | --- | --- |
| [Pre-sales](rageship/references/pre-sales.md) | You have an idea, or five at once | The trouble, what's in this version and what isn't |
| [Trade expert](rageship/references/trade-expert.md) | It has to work the way your trade does | The rules and odd cases you'd never think to mention |
| [Solution architect](rageship/references/solution-architect.md) | Something new, or something hard to undo | The technology, the parts and where your information lives |
| [Software architect](rageship/references/software-architect.md) | Any real code | The best practices for software like yours, and code that follows them |
| [Designer](rageship/references/designer.md) | There's a screen, or you can't say what you want | Screens you can use without being told how |
| [QA lead](rageship/references/qa-lead.md) | A rule, money or a fault | Tests, and a list of what nobody has checked |
| [DevOps](rageship/references/devops.md) | It's going live or changing hands | A launch, a saved copy and a way back |

Before anything goes live, and whenever money or other people's details are involved, a second agent that hasn't seen the work tries to break it, if your app can start one.

### A folder that gets to know your product

RageShip comes with [five blank pages](rageship/assets/project-folder/). They're the same for a kayak hire and a racing game. In your project they become `.rageship/`, filled with what matters for yours.

| Page | For a kayak hire, it might say |
| --- | --- |
| `product.md` | “Two people turned up for the last kayak on Saturday.” Customers pay in full when they book. |
| `industry.md` | Nobody goes out when the wind is over the limit, so a whole morning can be called off at once. |
| `architecture.md` | One shared database, because the hut and the customers need the same bookings. |
| `engineering.md` | Check that a kayak is free and save the booking in one step, or two people get the last one. |
| `CONTEXT.md` | The map. It tells each agent which page its job needs. |

Each line should change what gets built and say where it came from, which is you, a source with its date, or a guess. Advice that would fit any product stays out. The pages are plain text, so they work with any coding agent and with a developer you hire later.

### One drawing you can always open

You can't judge code you don't read, so you get a picture of the product instead. The agent aims to have it ready in about three minutes, while the research runs, and brings it up to date whenever the product changes.

![An example drawing for a kayak hire. The hut and the customers ask the booking rule for a kayak, the rule saves to one shared book, and the book feeds today's board and a nightly copy. Below are what's in this version, what's left for later, the rules it keeps, what's hard to change and one word worth knowing.](docs/assets/drawing-example.png)

Each new message is held against what the team knows. If what you ask fits, it gets built. If it would change something that's hard to undo, you get one question first.

> **You** — now let them pay when they book!!
>
> **RageShip** — **Design.** It's waiting for one answer from you. I can take the whole price when they book, or hold a deposit and charge the rest at the hut. Full payment is less work for you. With a deposit you'll be chasing people in August. I'd take full payment. Shall I?

### You learn a little each time

Most replies teach one thing about what you just asked for. It's about your product, with the engineer's word once in brackets.

> Your solution architect made the check and the booking one step, so two people can't both get the last kayak (a transaction).

The words collect at the bottom of the drawing, ready for the day you talk to a developer.

### What we know so far

This shape is new and **hasn't been tested yet**. We tested an [earlier copy of this version](evals/results/0.24.0.md), which worked differently, on 16 requests nobody had tuned it for. AI reviewers who didn't know which was which preferred the code built with RageShip all 16 times, over the same agent told to bring in best practices. Its products had about a third as many harmful faults, and they took 1.8 times as long. Reviewers found the product a better fit for the person 10 times out of 16, which misses [the 13 we'd set](evals/protocol.md#the-bar). It will be tested again before release.

### When you want your own version of a big program

Try “Create an AutoCAD clone.” Your agent first [learns the trade](docs/how-rageship-works.md#when-you-want-your-own-autocad). It finds out how people in that job work and why their drawings get sent back, studies open products of the same kind and tests which technology can carry the hardest part. Then it builds one whole job properly, and a second agent tries it as someone switching from the product you named.

### When you don't know what you want

Say so. Your agent can [show you choices](rageship/references/designer.md). Suppose your team emails you about every purchase.

- **Looks.** The same screen, laid out two or three ways. “B, with A's colors” is a complete answer.
- **Features you hadn't thought of.** “When someone asks for a thing you bought last month, the list could say so.”
- **Rules only you can settle.** See what happens to the same order if big purchases need a second yes.

You can also send a [rough drawing](rageship/references/designer.md), a photo of the form you use now or a recording.

How people get in is up to you. If you want a login page, it [should work for real in the first version](rageship/references/solution-architect.md). If you don't, you can still switch between made-up people and see what each of them would see.

## You decide what ships

- **Try.** Open a [private copy](rageship/SKILL.md), kept apart from your real entries. Ask for changes, compare or undo.
- **Keep.** Save the version you like. It stays private and recoverable.
- **Publish.** You approve the exact version, the place, the cost and who can open it. RageShip walks you through account setup and checks the live result when it has access.
- **Look after it.** When you come back, RageShip [checks the live version](rageship/references/devops.md), the last saved copy and security notices. Nobody watches between sessions unless a service does.

A part that takes card numbers itself or could injure someone stays in test mode until someone qualified has checked it.

RageShip guides your agent. Its tools and permissions [determine what it can do](docs/how-rageship-works.md#what-the-host-provides). If it can't check something, it should tell you.

## Read more

[Skill instructions](rageship/SKILL.md) · [The team's pages](rageship/references/) · [Sources](docs/sources.md) · [Brand kit](docs/brand.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Changelog](CHANGELOG.md) · [MIT license](LICENSE)
