# Technical reference

[What loads when](#what-loads-when) · [Records](#records-written-in-the-creators-project) · [Release controls](#release-controls) · [Host limits](#what-depends-on-the-host) · [Install, update and remove](#install-update-and-remove)

This page is for developers who install or audit the skill. [How RageShip works](how-rageship-works.md) has the reasoning and examples. [`SKILL.md`](../rageship/SKILL.md) has the instructions.

## What RageShip is

RageShip is an [Agent Skill](https://agentskills.io/specification). It's eleven Markdown files that tell a coding agent how to build, change and launch software with someone who doesn't write it. It has no hooks, servers or binaries. The only code is one short check in [`screens.md`](../rageship/references/screens.md), which reads the open page in the agent's own browser and changes nothing.

The agent decides how to follow the instructions. RageShip can't stop a tool call. Read every “never” and “ask first” as guidance to the model, and put hard limits in the host and the project using [these controls](#controls-to-add-around-it).

## Package layout

```text
rageship/
├── SKILL.md       the whole job, from the request to the handover
└── references/    ten playbooks, opened only when their moment comes
```

Only `SKILL.md` links to the playbooks.

## What loads when

The host loads `SKILL.md` when it selects the skill or someone calls it by name. For most first versions that page is enough. The professional page is named near the top because it changes the first step, and the screens page is named where the agent decides the product is ready to try. The rest are in a table at the end, and the agent opens only the pages whose row fits.

| When | Playbook |
| --- | --- |
| The creator wants their own version of a program people use all day at work, such as a drawing program or a spreadsheet | [professional](../rageship/references/professional.md) |
| The product has a screen, before the agent calls it ready to try | [screens](../rageship/references/screens.md) |
| The creator wants a login, the product takes card payments, a mistake in it could injure someone, or other people's information can be reached online or on someone else's device | [security](../rageship/references/security.md) |
| Two devices for the same work, several people sharing it, or customers booking or buying online | [sharing](../rageship/references/sharing.md) |
| The creator wants to compare looks, rules or features, or can't say how it should look | [choices](../rageship/references/choices.md) |
| Words, a sketch or a correction that could mean different things | [interpretation](../rageship/references/interpretation.md) |
| The product already exists, or the creator says Try, Keep, Stop or undo | [changes](../rageship/references/changes.md) |
| A second failed fix, a fault that came back, slowness or trouble for real users | [repair](../rageship/references/repair.md) |
| It's about to be published, it's already live, or it will send, charge or change files by itself | [release](../rageship/references/release.md) |
| Work goes to a helper or a team | [handoff](../rageship/references/handoff.md) |

A shop with customer accounts would open security and sharing. A flip book for one person may open nothing else. What actually gets read depends on the agent and the host.

## Records written in the creator's project

A first version leaves three things behind, and a professional product four.

| Record | For | Holds |
| --- | --- | --- |
| `README.md` | The next developer | How to run it and check it, what each part does and where the rules live |
| `.rageship/CONTEXT.md` | The next session | How it's designed and why, what the creator decided, what the agent guessed, what's unchecked and the question still open |
| `.rageship/FIELD.md`, for a professional product | The next session | What the trade expects, each technology choice with its reason, the checks and how the product compares |
| One line in the project's agent instructions | Any agent that opens the project | Sends later changes to RageShip and to the notes |

The notes stay at about a page. As the project changes, they also say what must never go wrong, how to open this version and the last kept one, and what's pretend or known to be wrong. When the creator changes their mind, the agent edits the line that holds the decision and dates it.

After a launch, the README gains one “Live” section. It has the address, whose accounts are used, the cost, how to release, go back and restore, and who gets told when it breaks. A step is written down only once it has worked.

Before a move to a team, the README also covers why the main choices were made, where a usual change goes and what launch would swap out. The handover lists every account with who owns it and who can give access.

Three rules help in an audit.

- The real files win over the notes.
- Notes never count as permission. A yes recorded last month doesn't approve today's release.
- Transcripts, passwords and real people's details stay out.

A project started with an older version may hold more records under `.rageship/`. The agent keeps using those. Nothing needs converting.

## How a correction survives the next change

Take a message about a racing game. “Keep this lean, I meant the driving view, and now the car won't drift.” It holds three things.

| What it is | What the agent does |
| --- | --- |
| A new preference. They like the lean. | Keeps it and saves it in the notes in their words. |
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

The choice goes into `.rageship/CONTEXT.md` under Design, with the reason, what it rules out and what would make the project move on. The parts and the information they keep are described there too, in half a page at most. The creator hears three plain lines of it.

Some requirements hold whatever the tools are. Start a code review there.

- Parts depend on each other one way. Each rule lives in one place, apart from the screens and the saving. A practice copy uses those same rules.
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
| Accounts, bookings, sales or other people's details | Also rehearse on a private copy in the same place, try it as someone who should be refused and restore a saved copy once. |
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
| Web search | It works without looking up the trade first. Facts it couldn't confirm are marked where they belong. |
| Helpers | The agent that built it also tries it on a bad day, and there's no second version to compare it with. With helpers, one builds a rival from the creator's message. Later one tries both without knowing which is which, one tries to break the product and one writes the tests. That costs about twice the tokens of asking without RageShip. |
| Version history | It makes a dated copy before any change. The creator's entries get copied either way, because version history often leaves them out. |
| A browser or the target device | Screens go unchecked, and the reply and the notes should say so. |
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
- Every playbook is linked from `SKILL.md` and from no other installed file.
- Local Markdown links across the repository resolve.

It doesn't check external links, heading anchors or how an agent behaves. The [trials](https://github.com/moathabuhamad/rageship-evals) look at behavior. They run by hand, outside the installed skill. Read their limits before you quote a result.

## Install, update and remove

| Host | Project path |
| --- | --- |
| Codex | `.agents/skills/rageship/` |
| Claude Code | `.claude/skills/rageship/` |

Follow the [installation steps](../README.md#install). For a fresh Claude Code project, create `.claude/skills/` first. Some CLI versions skip the Claude Code link without it, even if Codex installs.

**Check each host separately.** From each path above, confirm that `SKILL.md` and the ten files in `references/` are readable. The Claude Code folder may link to the shared copy. Reopen the project if the agent doesn't see the skill. Then type `$rageship` in Codex or `/rageship` in Claude Code and ask it to explain the difference between Try and Keep without changing any files. Hosts differ in how they match a request to a skill, so call it by name the first time.

| Installed with | Update this project | Remove from this project |
| --- | --- | --- |
| [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) | `npx skills update --project rageship` | `npx skills remove rageship`. Review the selected agents before you confirm. |
| Manual copy | Save any edits of your own, delete the installed `rageship/` folder and copy in the new one. | Delete only the copy you placed in the host's skills folder. |

If files from an older version are still there after an update, delete the installed `rageship/` folder and install again.

To see your version, read `metadata.version` in the installed `SKILL.md` and compare it with the [changelog](../CHANGELOG.md).

Removing the skill leaves the README, the `.rageship/` folder and the line in the agent instructions. They're plain text and stay readable. Delete the line too, because it points to a skill that's gone.
