# Technical reference

[What loads when](#what-loads-when) · [Records](#records-written-in-the-creators-project) · [Release controls](#release-controls) · [Host limits](#what-depends-on-the-host) · [Install, update and remove](#install-update-and-remove)

This page is for developers who install or audit the skill. [How RageShip works](how-rageship-works.md) has the reasoning and examples. [`SKILL.md`](../rageship/SKILL.md) has the instructions.

## What RageShip is

RageShip is an [Agent Skill](https://agentskills.io/specification). It's fifteen Markdown files that tell a coding agent how to build, change and launch software with someone who doesn't write it. It has no hooks, servers or binaries. Two files carry a block of code for the agent to copy. The [screen check](../rageship/references/screen-check.md) reads the open page in the agent's own browser and changes nothing. The drawing in [`project-memory.md`](../rageship/references/project-memory.md) is one HTML page that draws the product from a short list of facts, works offline and loads nothing from elsewhere.

The agent decides how to follow the instructions. RageShip can't stop a tool call. Read every “never” and “ask first” as guidance to the model, and put hard limits in the host and the project using [these controls](#controls-to-add-around-it).

## Package layout

```text
rageship/
├── SKILL.md       the project manager, for every message
├── references/    seven roles, the project memory and the screen check
└── assets/
    └── project-folder/    five blank pages, copied to .rageship/ and filled for each product
```

Only `SKILL.md` links to the other pages.

## What loads when

The host loads `SKILL.md` when it selects the skill or someone calls it by name. It holds five steps that apply to every message, the order of a first version and the list of things that always wait for a yes. The agent opens the other pages by this table.

| When | Page |
| --- | --- |
| A new product, or more than one new idea in a message | [pre-sales](../rageship/references/pre-sales.md) |
| A new product, a rule of the creator's trade, or something that leaves their hands, such as an offer or a bill | [trade-expert](../rageship/references/trade-expert.md) |
| A new screen, a choice to compare, or a creator who can't say what they want | [designer](../rageship/references/designer.md) |
| A new product or part, several people or devices, a login, payments, an outside service, or a product with no project folder | [solution-architect](../rageship/references/solution-architect.md) |
| New code, or a change to a rule or to what's kept | [software-architect](../rageship/references/software-architect.md) |
| A change to a rule, saving, money or access, a fault, slowness, or a fix that missed | [qa-lead](../rageship/references/qa-lead.md) |
| It's going online, it's already live, it will run by itself, or someone else takes it over | [devops](../rageship/references/devops.md) |
| The project folder, the drawing or the project's instructions are missing, or another agent needs a brief | [project-memory](../rageship/references/project-memory.md) |
| The product has a screen, before the agent calls it ready | [screen-check](../rageship/references/screen-check.md) |

`SKILL.md` is about 2,100 words. A change of wording opens nothing else. What actually gets read depends on the agent and the host.

### Who does what

On a new product the main agent stays with the creator and other agents do the long work, if the host can start them.

| Agent | Starts | Reads | Writes |
| --- | --- | --- | --- |
| Main agent | With the first message | The pre-sales, solution architect and project memory pages | `product.md`, the parts in `architecture.md`, the map and the drawing |
| Trade researcher | Straight away | The trade expert page | `industry.md` |
| Technology and code researcher | Straight away | Both architect pages | A recommended stack in `architecture.md`, then `engineering.md` |
| A third researcher, only if needed | Straight away | What the main agent names | A page of its own, such as the law or a device |
| Builder, one for a small product and up to three for a big one | When the pages for its part are filled | The map, the pages it names and the software architect page | Code, tests and what it learned |
| Separate QA lead | Before a launch, for money or other people's details, and for a version of a professional program | The product, the request and the project folder | Nothing. It reports |

Each gets a brief with one job, a time limit and the files it may change. No two agents write the same file at once. No helper gets passwords or starts helpers of its own. Without helpers, the main agent does the same work in the same order.

Small changes stay with the main agent, which works from the same pages.

### When a chat gets long

Hosts condense a long chat, and that decides where instructions have to sit.

- After Claude Code condenses a chat, it [brings back the first 5,000 tokens](https://code.claude.com/docs/en/skills) of a skill that was in use. `SKILL.md` is under that. Pages from `references/` aren't brought back, so the skill tells the agent to open a page again when it has dropped out of view.
- Since version 0.176.0, Codex CLI [shows the model only a skill's name and location](https://learn.chatgpt.com/docs/build-skills) at first, without its description. A new chat may not think of RageShip by itself. The block in the project's own instructions covers that, so the agent writes it before the first line of code.
- Claude Code reads `AGENTS.md` [only when there's no `CLAUDE.md`](https://code.claude.com/docs/en/memory). The agent puts the block where the host will really read it.

## Records written in the creator's project

The [blank pages](../rageship/assets/project-folder/) are copied to `.rageship/` and filled for this product. Each fact has one page, and the [project memory page](../rageship/references/project-memory.md) says how to fill them.

| Record | Holds | Read by |
| --- | --- | --- |
| A block in the project's agent instructions | Start at the map, how to run and check it, and what must never happen | Every agent, always loaded |
| `.rageship/CONTEXT.md` | The map, the stage, open questions and what's not checked | Every agent, first |
| `.rageship/product.md` | The trouble, the people, this version, decisions and what was turned down | Anyone changing what a person sees or does |
| `.rageship/industry.md` | Rules and odd cases with their basis and test, documents, the trade's words and sources | Anyone working on a rule, a figure or a document |
| `.rageship/architecture.md` | The stack with the strongest other choice, the parts, what's kept, who gets in and why | Anyone adding a part, storing something or using a service |
| `.rageship/engineering.md` | Practices for this kind of product on this stack, each with what goes wrong without it, an example in the code and its source | Anyone writing or reviewing code |
| `Drawing.html` | The same product as one picture | The creator |
| `README.md` | How to run, check and release it | A developer |

Every line has to change what someone would build, and says whether the creator said it, a source did or it's a guess. Advice that fits any product is left out, because it buries the lines that matter. The agent adds a page when something else decides what gets built, such as a law or a file format. It deletes headings with nothing under them.

The agents write as they go, because a chat can stop at any point. When the creator changes their mind, the line changes and gets a new date. Version history keeps the old one. A mistake that happened twice becomes a test, or a gotcha in `engineering.md` if no test can catch it.

After a launch, the README gains one “Live” section. It has the address, whose accounts are used, the cost, how to release, go back and restore, and who gets told when it breaks. A step is written down only once it has worked.

Before a move to a team, the handover lists every account with who owns it and who can give access.

Three rules help in an audit.

- The real files win over the pages.
- A page never counts as permission. A yes recorded last month doesn't approve today's release.
- Transcripts, passwords and real people's details stay out.

A project started with an older version may have other records under `.rageship/`. The agent keeps them and points the map at them. Nothing needs converting.

## How a correction survives the next change

Take a message about a racing game. “Keep this lean, I meant the driving view, and now the car won't drift.” It holds three things.

| What it is | What the agent does |
| --- | --- |
| A new preference. They like the lean. | Keeps it and saves it in `product.md` in their words. |
| A goal the agent misread. They meant the driving view. | Rethinks the goal. |
| Something that broke. The car won't drift. | Sees it happen on the version the creator saw, fixes the cause and leaves a test that fails without the fix. |

The newest clear correction wins. Before a bigger change, the agent runs the existing checks, notes what already fails and names what must stay the same. It runs the same checks again afterwards. A new failure belongs to the change until shown otherwise.

[When a fix keeps missing](how-rageship-works.md#when-a-fix-keeps-missing), the repair leaves one check that failed on the broken copy and passes on the fix. An older check that walked through the fault and passed gets corrected too.

A correction about how the agent works, such as “always show me the old version first”, is saved as one dated line. Without an “always” or a “from now on”, the agent asks once before saving it. It never saves one that loosens a safeguard.

## How technology gets chosen

The skill names no framework, database, provider or host, and it has no default stack. The agent chooses and never asks the creator to pick technology.

These instructions shape the choice.

- It runs on every platform and device the creator named.
- The simplest stack that could do the job is compared with the strongest other one, and wins if it still holds in three years.
- For each piece the agent takes the first that fully works. It leaves the piece out, uses what the project or platform has, uses a well-kept library, or writes it.
- It looks up the last release, licence and price of each choice instead of trusting what it remembers. When the product depends on one thing the stack must do, it tries that first.
- An existing project keeps its own style.
- The least code that does the whole job wins.
- For sharing, the agent weighs three ways. One device can hold the records and send the others a sheet or a message. One computer can share with others nearby. Or the records can live online, in an account the creator already owns or with a hosting service.
- If there's a login, the part that handles passwords comes from a maintained service or library. The agent reads its current official docs first.
- For hosting, the agent recommends one place with today's official price and prefers one the creator already owns. The creator picks.

The reason, what the choice rules out and what would make the project move on go into `.rageship/architecture.md`, with the parts and the information they keep. How to write it goes into `engineering.md`, looked up for that kind of product and those versions. The creator sees the same design as a drawing, in plain words.

A choice that's hard to undo waits for the creator's answer. That covers where the information lives, who gets in, how money moves and a service the product will depend on. The question is about what each answer means for them, and the agent still picks the tools.

Some requirements hold whatever the tools are. Start a code review there.

- Parts depend on each other one way, and one test fails when they don't. Each rule lives in one place, apart from the screens and the saving. A practice copy uses those same rules.
- Whatever is closed, paid or given to someone keeps its result and its terms when a rule or price changes later.
- Saved information carries the version that wrote it, with a tested step that brings older ones up to date. One unreadable record doesn't stop the product from opening.
- Every change goes through one way in that checks it, saves it and can undo it.
- A save from an old screen is refused, and what was typed is kept.
- With shared records, checking a rule and saving happen in one step, so the last place can't go twice. Trying again after a lost answer counts once.
- Access is refused where the information is kept. Hiding a button isn't enough.
- Keys stay out of the code, the browser and the chat.
- The creator can save a copy elsewhere and bring it back.

## Release controls

What has to happen depends on what the product holds and does.

| What goes online | Before asking the creator for a yes |
| --- | --- |
| Nothing personal in it | Check the files, the links and the rights to anything used. Know how to take it down. |
| Accounts, bookings, sales or other people's details | Also rehearse on a private copy in the same place, have a second agent try to get what it shouldn't and restore a saved copy once. |
| Something that could injure someone, or that takes card numbers directly | That one part stays in test mode until someone qualified has looked at it. The rest can go ahead. |

Records about health, children or money can be kept and shared if the creator wants that. The agent says that rules may apply where they are and that it hasn't checked the law.

Everything pretend comes out first, including any switch between sample people. Every check runs on that exact version.

The yes covers these things together, and the agent asks again if any of them changes.

- The exact version they tried
- The place, who can open it and the cost
- What happens to their information
- Going back or taking it down if the first live check fails

Connecting a project or uploading files can publish at once, so the yes comes first. The creator signs in, accepts terms and pays.

Spending money, messaging anyone, tracking visitors, changing who can get in and deleting anything of the creator's need a yes too.

| Word | Effect | Goes live |
| --- | --- | --- |
| Try | Opens a private copy with its own storage | No |
| Keep | Saves the exact version they saw, with its notes | No |
| Undo | Reverses the change they mean and keeps the entries made since | Only with a yes |
| Stop | Halts the work and any helpers, and says what's still running | No |

After a launch, the agent checks that the live version is the approved one, opens it signed out, does the main job with made-up details and removes them.

Anything that sends, charges or changes files by itself is built and tried on copies. Before the first real run it shows what it would do and waits for a yes. The creator turns the schedule on.

## What depends on the host

| If the agent doesn't have | What to expect |
| --- | --- |
| Web search | It fills `industry.md` and `engineering.md` from what it knows and marks those lines as guesses. Facts it couldn't confirm are marked where they belong. |
| Helpers | One agent does the research, the building and the checking in order, and fills the same pages. It takes longer, and the agent says that nobody else has checked the work. |
| Version history | It makes a dated copy before any change. The creator's entries get copied either way, because version history often leaves them out. |
| Long chats without losing the start | It opens a page again when it has dropped out of view. If it stops following the skill, call it by name again. |
| A browser or the target device | Screens go unchecked, and the reply and `CONTEXT.md` should say so. |
| Access to the real service | It runs against a stand-in and says it hasn't run on the real one. |
| Monitoring | Nobody is watching between sessions, and it says so. |

## Controls to add around it

The skill can ask an agent to wait for a yes. Your host and pipeline can enforce it.

- Use the host's permission settings to require confirmation for push, deploy and destructive commands.
- Protect the release branch and require the test and scan jobs to pass.
- Deploy only from CI, and keep production credentials there.
- Run a secret scanner and a dependency audit in CI.
- For a part held in test mode, make the qualified person's approval a required step in the pipeline.

## What this repository checks

CI runs [`scripts/validate.py`](../scripts/validate.py) on every push and pull request. It checks these things.

- There's one skill, with a valid name and description, and its version has a heading in the changelog.
- `SKILL.md` is under 500 lines.
- The skill folder holds only Markdown, and its links stay inside the folder.
- The map in the blank project folder names every other blank page.
- Every page in `references/` is linked from `SKILL.md` and from no other installed file.
- Local Markdown links across the repository resolve.

It doesn't check external links, heading anchors or how an agent behaves. The maintainer's trials look at behavior, under [rules set in advance](../evals/protocol.md). Their test files are private and only the results are published. Read [their limits](../evals/protocol.md#what-even-a-pass-cant-show) before you quote one.

## Install, update and remove

| Host | Project path |
| --- | --- |
| Codex | `.agents/skills/rageship/` |
| Claude Code | `.claude/skills/rageship/` |

Follow the [installation steps](../README.md#install). For a fresh Claude Code project, create `.claude/skills/` first. Some CLI versions skip the Claude Code link without it, even if Codex installs.

**Check each host separately.** From each path above, confirm that `SKILL.md`, the nine files in `references/` and the five in `assets/project-folder/` are readable. The Claude Code folder may link to the shared copy. Reopen the project if the agent doesn't see the skill. Then type `$rageship` in Codex or `/rageship` in Claude Code and ask it to explain the difference between Try and Keep without changing any files. Hosts differ in how they match a request to a skill, so call it by name the first time.

| Installed with | Update this project | Remove from this project |
| --- | --- | --- |
| [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) | `npx skills update --project rageship` | `npx skills remove rageship`. Review the selected agents before you confirm. |
| Manual copy | Save any edits of your own, delete the installed `rageship/` folder and copy in the new one. | Delete only the copy you placed in the host's skills folder. |

If files from an older version are still there after an update, delete the installed `rageship/` folder and install again.

To see your version, read `metadata.version` in the installed `SKILL.md` and compare it with the [changelog](../CHANGELOG.md).

Removing the skill leaves the README, `Drawing.html`, the `.rageship/` folder and the RageShip block in the agent instructions. They stay readable. Take the first line out of the block, because it points to a skill that's gone. The rest still sends an agent to the folder.
