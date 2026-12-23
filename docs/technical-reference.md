# Technical reference

RageShip 0.24.0 · [Setup and troubleshooting](#install-update-and-remove) · [Load order](#what-loads-when) · [Intent and corrections](#how-intent-travels) · [Workspace](#records-written-in-the-creators-project) · [Rule to test](#tracing-a-rule-to-a-check) · [Release controls](#release-controls) · [Host limits](#what-depends-on-the-host)

For the reasoning behind the design, read [How RageShip works](how-rageship-works.md). For the instructions themselves, read [`SKILL.md`](../rageship/SKILL.md).

## What RageShip is

RageShip is a portable [Agent Skill](https://agentskills.io/specification). A compatible host can load it by name or select it for a request. The package contains Markdown instructions and templates. It ships without code, hooks, MCP servers, scripts or binaries. In CI, `scripts/validate.py` rejects any non-Markdown file in the skill folder.

The agent decides how to follow the instructions. RageShip can't intercept a tool call. Treat every "never" and "requires approval" as guidance for the model. Enforce hard limits in the host and the project using [these controls](#controls-to-add-around-it).

## Package layout

The agent starts with the entry point, opens the playbooks it needs and copies templates as the project grows.

| Layer | Where | Loaded | Holds |
| --- | --- | --- | --- |
| Kernel | `SKILL.md` | Whenever the skill triggers | How to choose a path, the five steps of a first version and when to open the rest |
| Playbooks | `references/` and `references/experts/` | One at a time, at the step that names it | How to do one step, or one expert's baseline and review |
| Workspace kit | `assets/workspace/` and `assets/project/` | A file at a time, when the project first needs that record | The standard shape of every project record, with what belongs in it |

```text
rageship/
├── SKILL.md                  kernel
├── references/               phase playbooks
│   ├── interpretation.md     infer intent, test readings, resolve conflicting wishes
│   ├── edge-cases.md         list every action and settle its bad day
│   ├── choices.md            show looks, features and undecided rules side by side
│   ├── creator.md            advise, ask, undo, spoken and shown input, rageprompt phrases
│   ├── foundations.md        check the environment, set up an empty project, root README
│   ├── workspace.md          records, corrections, resume and Keep
│   ├── discovery.md          learn the real workflow, write rules and scenarios
│   ├── practice.md           how it opens and saves, starting for real, the fixed outcomes
│   ├── delegation.md         worker limits and work contracts
│   ├── release.md            exposure tiers and the release sequence
│   ├── repair.md             recurring or consequential defects and incidents
│   ├── handoff.md            pass the project to a team
│   └── experts/              expert playbooks, which double as worker briefs
│       ├── solution.md       the whole situation around a product people rely on
│       ├── security.md
│       ├── performance.md
│       ├── architecture.md   protect saved work, write down the design
│       ├── code-design.md    where each thing belongs, and what to test
│       ├── code-review.md    shrink it, press everything, break it on purpose
│       ├── verification.md   test strategy, tracing rules to checks, judging from outside
│       ├── interface.md      when people see or touch the product
│       └── operations.md     hosting, launch and the live product
└── assets/
    ├── workspace/            the kit: one file per standard record, mirroring .rageship/
    └── project/              project pointer, README.md and HANDOFF.md
```

Only the kernel links to playbooks. They can link to the corresponding kit files. The coordinator can give a worker an expert playbook and a scoped project contract. Each is part of the same installed skill.

RageShip leaves the choice of framework, database, engine, provider and host to each project. The agent records its research and choices in the project guides. A game, a store and an internal tool use the same record formats.

### Why one skill

The [Agent Skills specification](https://agentskills.io/specification) supports a short entry point with progressive disclosure. Direct links from the kernel follow [Anthropic's authoring guidance](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices). One installation keeps the routing instructions and kit together without cross-skill dependencies.

Discovery varies. [Codex CLI](https://learn.chatgpt.com/docs/build-skills) omits descriptions from the initial skill list by default from version 0.176.0. [Claude Code](https://code.claude.com/docs/en/skills) can use descriptions to match a request. Call `$rageship` or `/rageship` explicitly on first use. When project policy permits it, a [pointer](../rageship/assets/project/POINTER.md) helps later sessions find the route. It depends on the host loading those project instructions.

## What loads when

When the host activates RageShip, it loads [`SKILL.md`](../rageship/SKILL.md). The agent uses these triggers to choose a [playbook](../rageship/references/). Which files it actually reads depends on the agent and host.

| Situation | Reads |
| --- | --- |
| When selected | `SKILL.md` |
| Small reversible edit that touches no rule, saved data, access or money | Nothing else, however many files it takes |
| First version, step 1, when others will rely on it | `experts/solution.md` |
| First version, step 2 | `practice.md` |
| First version, step 3 | `experts/code-design.md`. Also `edge-cases.md` and `experts/architecture.md` when it saves work, is shared or handles money, dates or imports. `experts/interface.md` when it has screens or controls |
| First version, step 4, or a changed rule, saved data or access | `experts/code-review.md` |
| First version, step 5 | `workspace.md`. Also `choices.md`, from step 3, when the creator is unsure or the look is the point |
| Feedback, a correction or words with several meanings | `interpretation.md` |
| Comparing or undoing versions, spoken or shown input, rageprompt phrases | `creator.md` |
| An unfamiliar field, or something that will run unattended | `discovery.md` |
| A missing tool or device, or the first Keep | `foundations.md` |
| Resume, Keep or a habit to remember | `workspace.md` |
| Work handed to separate workers, “swarm it” or “zerg it” | `delegation.md`. Each worker reads one expert playbook and one project folder |
| Changing a rule, saved data or access in an existing product | `experts/verification.md` |
| A login page or accounts, or real information about other people that a second device can reach | `experts/security.md` |
| Something feels slow, or a list will reach thousands | `experts/performance.md` |
| Recurring defect, two failed fixes or breakage for users | `repair.md` |
| It will go online, reach another device or send anything | `release.md`, then `experts/operations.md` |
| Transfer to a team | `handoff.md` |

A first version of a shared product reads about seven playbooks, each at the step that needs it. A change to who can buy the last print calls for the rule and saved-data checks. A color change to the buy button needs only a look at the result.

### Choosing the first preview

Build the smallest product that does the whole job. Get its main action working for real first, saving included. If a buyer needs to compare sizes, show a representative item and let them choose. If the risk is selling the last one twice, exercise two buyers against the same stock. A scripted checkout could demonstrate the layout but would leave that risk unresolved.

Protect data, authority and costly delivery decisions first. Keep disposable experiments isolated and identify the assumptions they tested. Retain the requested scope and continue building after the preview. Record the revision the creator saw when their feedback affects later work.

Separate the technical result, the creator's reaction and any practical outcome. A faster checkout might still generate just as many calls about pickup. Use an existing baseline or observe the same task before and after if that would help. Adding analytics requires a reason and authority. A personal project can succeed on the creator's own terms.

### Choices and essentials

The [solution playbook](../rageship/references/experts/solution.md) derives what products of this kind normally need and sorts each capability for the project at hand.

| Sorted as | What happens | Example for purchase approvals |
| --- | --- | --- |
| Essential | Built, because the job can't be finished without it or people would go back to the old way | A history finance can search and nobody can edit |
| Worth offering | The best one or two are suggested in the reply, or shown on the [choices page](../rageship/references/choices.md), and built if picked | Someone answers for a manager who is away |
| Set aside | Left out, with a reason if the risk matters | Tax filing |

The [project notes](../rageship/assets/workspace/CONTEXT.md) record what the creator decided, what was assumed and whether they were told. The list is derived again for each product, so the skill holds questions and no industry feature lists.

### How people get in

The creator decides. If they want a login page or accounts, the first version has them, built with a maintained service or library and checked against the [security playbook](../rageship/references/experts/security.md). If they haven't said, the agent builds the least that lets people do the job and offers a login when it would help. A creator can also switch between a few sample people and see what each one may do.

Access rules are enforced either way, separately from how a person is identified, so a login can replace the switch at any point. The [release sequence](../rageship/references/release.md) starts by removing the switch and other stand-ins, then repeats the access checks.

### Using it for real before launch

Made-up examples show whether the idea works. The creator's own list, saved on their own computer, starts to solve the problem. The [practice playbook](../rageship/references/practice.md) asks for one thing to open with two ways in and separate data. One opens the examples. The other starts empty and keeps what they add.

| Allowed privately | Held until the release checks |
| --- | --- |
| One owner, one computer, nothing another device can reach | Going online, a second device, or sending anything |
| Information about other people that the creator already keeps there on paper or in a spreadsheet, and only what the job needs | Card numbers, passwords, health details |
| A copy they can save and bring back, and a way to delete an entry | Any part where a mistake could harm someone's health, safety, money or rights before anyone noticed |

The agent says plainly what that takes, such as a password on the computer and a weekly copy. The decision stays with the creator.

When one person puts things in and others only need to know the result, that person's device holds the whole job. They send everyone else a ready message or a printed sheet. Some jobs don't fit on one device. A florist takes orders on a phone and makes them up beside a laptop. When one or two people each have to look things up or change them on two devices, or a few people each need the product in their hands, the agent also prepares the same product for an account the creator probably owns already. That account keeps the one record, decides who gets in and can send a reminder. The creator gets a page with each step and decides whether to move.

The agent can only try this against a stand-in, because it doesn't have the creator's account. The reply says so. Moving other people's details there still needs the security checks.

### Settling each action

The [edge-case playbook](../rageship/references/edge-cases.md) starts from what people can do in the product. Each action that changes something gets one row in a table at the top of a test file, including quiet ones such as undo and settings. The test does each row once, reopens the product, takes it back and compares. The situations below are tried on one action, because every change has one way in, and again only where an action differs. A personal product lists only the actions that could lose work. When everything saves only on the computer it runs on, no answer can get lost, so the row about sending twice is skipped.

| Situation | What the row settles |
| --- | --- |
| Old screen | Someone changed the same thing after this screen was opened |
| Sent twice, or sent again with a correction | The first answer got lost |
| Damaged | A field is missing, the wrong kind or far too big |
| Changed later | A price or date behind it moved, so what was worked out from it no longer holds |
| Taken back late | Something else happened before the undo |

The same file lists what the product states as fact, such as a warning or a total, with a case where it should appear and a close one where it shouldn't. A toy that saves nothing skips this. The creator sees only what changes their experience or depends on facts about their world.

### How the code gets reviewed

Passing tests show that the tested things work. They don't show that the next change will be safe. The [code review playbook](../rageship/references/experts/code-review.md) adds one pass of six steps before a first version is offered.

1. Read every file as the next developer, and remove what nobody needs.
2. Press each action that no walk through the screens has covered, then the main saving button twice. Reopen and look for the effect.
3. Spoil a save. Use two windows and a refusal. Lose an answer too when saves travel to another computer.
4. Follow each rule past the moment it is first applied.
5. Plant six faults in the least considered actions, in the background. The checks should notice.
6. Install and check one clean copy using only what the project wrote down.

A personal product, where a mistake would only affect the person or household using it, needs only steps 1, 2 and 6. When others will rely on the product and the host allows helpers, a worker who built none of it does steps 1 to 5 and the builder does step 6. Otherwise the agent makes a separate pass and says it reviewed its own work. Known harm is always fixed, or the part that causes it comes out, before anyone tries the version. Formatting and lint run in the project's own check command, because written advice alone drifts.

### From a promise to a failure test

Before designing a new build, the agent should check the relevant playbooks and primary sources. Record a rule that matters to the product, where it came from and any exception. Reuse up-to-date project sources when they apply. If a page won't open, the [practice playbook](../rageship/references/practice.md) says what to try next. The agent reports what it read, what came only from search results and what's unconfirmed.

“I want to finish this tomorrow.” To check that promise, start with a drawing you can recognize after a restart.

| Challenge | Evidence to seek |
| --- | --- |
| Close and reopen the product | The actual content returns and remains editable. |
| Open an older copy and edit both | A stale writer cannot silently replace new work. The creator can recover a conflicting edit. |
| Interrupt a write or run out of space | The product signals unsaved work and preserves the last good copy. |
| Undo, try a damaged import, then redo | Rejected content leaves both the document and its history intact. |
| Grow the document | Compare both editing and inserting an item in small and large populated samples. Measure through confirmed save and inspect which items were recreated. |

[Architecture](../rageship/references/experts/architecture.md) covers write coordination and recovery. [Verification](../rageship/references/experts/verification.md) asks for a repeatable product check and a separate pass through the actual entry point. The product keeps its own checks. No runner ships with the skill.

For the highest risk, link the replay instructions from the [verification strategy](../rageship/assets/workspace/aspects/verification/strategy.md) or existing notes. Include prerequisites, startup, how to tell the app is ready, the action to try, what should happen and how to clean up. Repeat the check in isolation using just those instructions.

Find out what failed before editing the product. A missing dependency blocks setup. A check that reads yesterday's file measures the wrong thing. If the check reopened the right file and today's drawing is gone, investigate the product. Leave that outcome unchecked until the right version passes. Keep private judging cases out of builder inputs.

### How a correction survives the next change

Separate a preference from a misunderstood goal and a defect. If the creator changes direction, update the scoped preference. If the agent misunderstood, revise the affected expectation. When the agreed behavior broke, keep the expectation and [investigate the defect](../rageship/references/repair.md). After two failed fixes, preserve the attempts and test their shared assumption against an isolated copy before another edit.

For recurring or consequential defects, find each path that permits the mistake. Fix affected uses within scope. For instance, passing only lean to the camera removes its ability to change vehicle handling. When a bypass remains, prefer a narrow type, dependency or lint check that points to the supported operation. Test an allowed use as well. Keep the safeguard and location in the existing [finding](../rageship/assets/workspace/aspects/_aspect/findings.md).

Run the same behavioral check on a safe broken copy and the repair. Confirm it failed for the intended reason. Link both observations by revision in [checks](../rageship/assets/workspace/state/checks.md). Count only the current candidate. If only a manual replay is practical, explain why and keep the steps. Mark missing evidence unchecked.

If the order of actions matters, [verification](../rageship/references/experts/verification.md) can generate sequences and check each step against an independent expectation. Save the shortest sequence that reproduces the failure. For a costly risk that tests leave open, a bounded model or proof may help. Record its assumptions and try any counterexamples on the product.

For an interaction people repeat often, the [performance guide](../rageship/references/experts/performance.md) calls for a baseline on a known revision. Measure a typical workload several times and use the variation and the user's needs to set a budget. Automate the comparison on stable hardware. Otherwise, save the steps so a reviewer can repeat it.

## How a request is routed

```mermaid
flowchart TD
    R["Submitted request"] --> Q{"What is authorized?"}
    Q -->|Question, plan or review| RO["Answer without writes"]
    Q -->|Try or Keep| PV["Open or save the specified preview privately"]
    Q -->|Stop| Stop["Halt and report remaining work"]
    Q -->|Clear small edit| SE["Edit and check the change and preserved behavior"]
    Q -->|New work, correction or mix| I["Identify outcome, scope and preservation"]
    Q -->|Repeated failure| RP["Reproduce and reassess the cause"] --> I
    I <-->|Refine interpretations| D["Check relevant practice and exceptions"]
    I --> V["Choose what to try and define checks"]
    V --> W["Protect critical boundaries and build privately"]
    W -->|Challenge or stale inputs| I
    W --> C["Exercise the working path and preserved behavior"]
    C -->|New evidence| I
    C --> P["Show the result and explain gaps"]
    SE --> P
    P -->|More requested work| V
    P -->|Feedback| R
    P -->|Scope covered| Done["Verify integrated result and report gaps"]
    Q -->|Publish request| G["Check actual candidate and release tier"]
    G -->|Checks and required approvals complete| L["Publish and verify live"]
    G -->|Unresolved risk| H["Hold affected operation"]
```

The coordinator revisits only affected steps. A correction can arrive during any of them. A release always takes its own route, even after a one-line edit.

### How intent travels

Revisit the [interpretation](../rageship/references/interpretation.md) whenever the creator corrects a detail that could change the product. The same records carry that decision across sessions and workers.

For “it floats in turns,” replay the same steering input on the accepted and current versions. As the wheel returns to center, watch the car and the camera separately. If the car straightens out but the view keeps turning, try changing the camera first. If the car keeps turning, investigate the steering. Show one change at a time so the creator can judge the feel.

If a business decision remains, keep the conversation on that choice. For example, an offline job request can be saved on a phone, but the office might already have booked the slot. Build the answer you'd recommend, such as penciling the booking in until the phone reconnects. In the reply, say which one you built, show both on one example and ask which they'd keep. Ask first only when no default would give them something worth trying.

| Example | Where it goes | How it affects the work |
| --- | --- | --- |
| “Make the cars feel heavier. Keep the drift.” | [Project notes](../rageship/assets/workspace/CONTEXT.md), or the [brief](../rageship/assets/workspace/product/brief.md) once there is one | Identify the accepted lap, steering and drift response to protect. Leave the technique open. |
| A handling review suggests body roll or a change to the driving model | [Aspect guide](../rageship/assets/workspace/aspects/_aspect/guide.md) | Compare a reversible visual cue first. A physics rewrite needs a reason tied to the desired behavior. |
| “I like that lean, but keep the camera level.” | Project notes, as a preference | Record the revision seen and apply the preference to driving. Leave the replay camera undecided. |
| A worker finds that the camera inherits the car's roll | [Return report](../rageship/assets/workspace/work/_unit/output/report.md) | Identify the affected rule, evidence, effect and distinguishing check. The coordinator resolves the conflict. |
| An older camera change returns | [Work contract](../rageship/assets/workspace/work/_unit/CONTEXT.md) and [checks](../rageship/assets/workspace/state/checks.md) | Compare revisions and what they touch. Hold stale work, preserve unrelated changes and issue updated inputs. |
| The new candidate is ready | Technical results and a matched preview | Replay the same steering input, check timing, speed and horizon stability. Ask the creator to judge the weight. |

Store a short sanitized phrase, scope and basis for meaningful corrections. Pair a helpful professional term with the phrase in the notes or feature map. Record what a rejection rules out only when the evidence isolates that attribute. A preference is provisional until explicitly stated or clearly isolated by a choice. Keep saves a version without endorsing every attribute. A later correction supersedes the earlier reading only within its scope.

Follow the change through the README, notes, guides, decisions, assignments and checks. Look for implicit dependencies too. Retain prior results with their revisions. Retire a case only for a justified change of goal or rule. Recheck affected behavior on the new candidate. Cite sources without copying private records, transcripts or credentials.

## Records written in the creator's project

The installed folder holds the reusable instructions. A first version usually leaves two records.

| Record | For | Holds |
| --- | --- | --- |
| `README.md` in the project root | Whoever changes the code next | How to open and check it, the parts and what each owns, the rules a reader couldn't guess from the code, and why the main choices were made |
| `.rageship/CONTEXT.md` | The next session | What the creator asked for and decided, what was assumed, what was checked, what's risky and what comes next |

For a personal product, the notes are a few lines. A part moves into its own file when it outgrows a screen, a helper needs it alone or its trigger below arrives. This is the full layout.

```text
.rageship/
├── CONTEXT.md             project notes, and links to any records below
├── product/
│   ├── brief.md           audience, requests, choices and the feature map
│   └── domain.md          how the work is really done, as rules
├── scenarios/
│   ├── CONTEXT.md         the judge's contract
│   └── scenarios.md       stories in the creator's words, held back from builders
├── aspects/
│   ├── architecture/      overview.md, and contracts.md for parts that change separately
│   ├── verification/      strategy.md, when someone else builds part of it
│   ├── operations/        from the first launch decision: environments.md, release.md, runbook.md
│   └── <aspect>/          when a helper owns a specialty, or a launch needs a security guide:
│       ├── CONTEXT.md     the expert's contract: Inputs, Process, Outputs
│       ├── guide.md       sourced practices, mechanism and checks
│       ├── sources.md     what was read, version, date, what was taken
│       └── findings.md    what was found wrong, open and closed
├── decisions/             numbered choices that are costly to reverse
├── work/
│   └── <NNN-outcome>/     one folder per assignment
│       ├── CONTEXT.md     the work contract: Inputs, Process, Outputs
│       └── output/report.md   results, gaps, challenges
└── state/
    ├── now.md             how to resume, last kept version, current version
    ├── checks.md          each check and its result on the current version
    └── risks.md           what could go wrong and what was knowingly left undone
```

For continuing projects, when permitted, the coordinator adds one pointer block to the applicable project instructions, preserving unrelated guidance.

### Standard records

A reversible experiment can stay in the conversation. A small edit updates only the facts it changes. Projects that already have these records, or documents of their own, keep using them. No conversion is needed.

| A team would call it | Record | Created | Kept by |
| --- | --- | --- | --- |
| README, architecture overview and business rules | `README.md` in the project root | First version | Coordinator |
| Entry point for agents | `.rageship/CONTEXT.md` | First version | Coordinator |
| Product brief and feature map | `product/brief.md` | Requests, choices or the feature map outgrow the notes | Coordinator |
| Current state | `state/now.md` | Several versions or people are in play | Coordinator |
| Requirements and obligations | `product/domain.md` | The rules outgrow a table | Coordinator |
| How it is built | `aspects/architecture/overview.md`, or an existing `guide.md` | It outgrows the README | Architecture |
| Interface contract register | `aspects/architecture/contracts.md` | Independently changing parts or an outside consumer | Architecture |
| Acceptance scenarios | `scenarios/` | Someone who didn't build it will judge it | Verification |
| Test strategy and definition of done | `aspects/verification/strategy.md` | Someone else will build part of it | Verification |
| Specialist contract, guide, sources and findings | `aspects/<aspect>/` | A helper owns that specialty | That expert |
| Security requirements and threat list | `aspects/security/guide.md` | A login page or accounts, or real information a second device can reach | Security |
| Decision log | `decisions/` | A choice is costly to reverse and needs its reasons kept | Coordinator |
| Task and its result | `work/NNN-outcome/` | Before a helper starts building, report on return | Coordinator, then the worker |
| Test results | `state/checks.md` | Others will use it for real, or results are compared across versions | Verification |
| Risk register and deferred work | `state/risks.md` | Others will use it for real | Coordinator |
| Environment map | `aspects/operations/environments.md` | First launch decision | Operations |
| Release and rollback process | `aspects/operations/release.md` | Once the steps have worked | Operations |
| Runbook | `aspects/operations/runbook.md` | First live signal | Operations |
| Incident report | `work/NNN-outcome/output/incident.md` | After anything breaks for real users | Operations |
| Handoff index | `HANDOFF.md` in the project root | On transfer | Coordinator |

To pick up a project, start with its route and current state. Use the handoff index if present. If a check couldn't run or a preview used simulated data, record that limitation next to the result or list it as an open risk. There's no separate onboarding checklist or log of process deviations.

### Finding a feature again

On maintained projects the coordinator adds each journey it changes to the [brief's feature map](../rageship/assets/workspace/product/brief.md#feature-map), or links to an existing index. In the next session, look up the creator's phrase and try the route in the current product. Update any steps that changed. Existing projects can start with one row. A color tweak usually leaves the map alone.

| Creator's words | Where to start and what to do | Expected effect | Check or replay location |
| --- | --- | --- | --- |
| “The picture I copied” | Open a frame, duplicate it and draw on the copy | Original stays unchanged | Project test “drawing on a copy leaves the original alone” |
| “The last print” | Record a sale at the fair, then reopen the shop | Availability reflects both channels | Shop guide, shared edition replay |

Reuse project automation. If setup is expensive to repeat, keep a small driver with the product. The map can link ordinary actions and tests. Keep held-back stories and judging notes out of the brief. The [scenario contract](../rageship/assets/workspace/scenarios/CONTEXT.md) still governs independent judging.

### Contracts

Each dedicated aspect and assignment has a `CONTEXT.md`. Use existing acceptance criteria or review steps as the check in older contracts.

| Part | Form | Purpose |
| --- | --- | --- |
| Inputs | Table: Source, Location, Scope, Why | Separate the working files from reference material. Name exact relative paths and the relevant sections or IDs. |
| Process | Numbered steps | What to do. A work contract also lists owned paths, permitted tools and stop conditions. |
| Outputs | Table: Artifact, Location, Format | Where results go. Nothing is written anywhere else. |
| Check | Verifier, action and expected effect | What permits dependent work to proceed. Keep results in the existing report or checks. |

### Layers and the read rule

| Layer | File | Answers | Read |
| --- | --- | --- | --- |
| 0 | Project instructions and the skill | Where am I | Always |
| 1 | `.rageship/CONTEXT.md` | Where do I go | On entry and on resume |
| 2 | The `CONTEXT.md` of an aspect or work folder | What do I read, do and write | For the task in hand |
| 3 | `product/`, an aspect's `guide.md`, `decisions/` | What rules apply | Only what the contract's Inputs name |
| 4 | `work/*/output/`, `state/`, the product itself | What am I working with | Only what the contract's Inputs name |

Test a changed route without relying on chat history. Starting at the pointer, follow the route to the current task. Check that the named files exist, the public replay works and the remaining work is clear. Fix a stale path where it is defined. Keep changing status in the record it describes.

Read only the inputs the contract names. A reviewer judging the product from outside uses the scenario contract, safe sample data and the entry point. Give the builder the observed failure and the criteria it violated. Keep the judging cases private.

### Rules of the folder

| Rule | Effect |
| --- | --- |
| A folder scopes a role | `aspects/security/` supplies the evidence, limits and tasks for security work. |
| One home for each fact | A rule, practice or decision lives in one file. Others point to it. |
| Record dependencies | Work references decisions and aspect guides. Both trace to scoped product outcomes and rules. |
| Files stay small | A `CONTEXT.md` stays under 80 lines, any other record under 200. Larger files are split by topic. |
| Read the current file | A person or another agent may have changed it since the last session. |
| Handoff through folders | A worker’s `output/report.md` supplies evidence for the reviewer and relevant inputs for dependent work. Findings go to the aspect's `findings.md`. |
| Builders stop at returned | A work unit's status runs planned, ready, in progress, returned, checked, integrated. The builder stops at returned. Verification moves the unit forward. |
| Scenarios are held back | `scenarios/` never appears in a builder's Inputs. Verification judges the running candidate. Actual isolation depends on the host. |
| One unit at a time | An agent holds one work folder and records its result before opening the next. |
| Write before you work | The coordinator saves the contract and status before dispatch, so the next session can reconcile interrupted work. |
| Open questions stay visible | The notes hold the question, who can answer it and the default in use. A release waits on any it depends on. |
| Reconcile after change | The coordinator identifies affected records, pauses dependent work and rechecks the combined result. |
| Depth follows exposure | A simple edit can skip new records. Local data loss still deserves full checks. |

Exclude credentials, customer data, raw chat and unsanitized output. A past approval in the notes cannot authorize another release. If the project already has equivalent documents, the route points to those.

### How the coordinator chooses expertise

A first version takes its experts from the five steps. For work a team, customers or another business relies on, start with the solution playbook. It supplies the people, surroundings and essentials the other experts work from.

1. Derive responsibilities from outcomes and exceptions. Consider perception, motion, sound, trust, money, identity, shared state, devices, access, regulation and recovery where relevant. Add a specialty when it changes a decision or covers a distinct risk.
2. Give a specialty its own folder when a helper owns it or a launch depends on it. Research current practice in primary sources, log them in `sources.md` and write `guide.md`.
3. The coordinator assigns a role by pointing an agent at the relevant guide. Each worker's contract names the aspect folders it needs. Without workers, one agent covers the roles in sequence. A role assignment alone supplies no independent expertise.
4. A reviewer opens the same aspect folder plus the work unit's report, traces each practice to its enforcement and its check, and writes to `findings.md`.

For instance, a game may need a specialist in motion and a store may need one in shared inventory. Both use the same folder structure.

### Standing experts

One agent can handle these together. Load the relevant playbook at its trigger. Dedicated guides are for specialist work and launches.

| Expert | When | Baseline in its playbook | What research adds to its folder |
| --- | --- | --- | --- |
| Solution architecture | When a team, customers or another business relies on the product | Eight questions to settle, from authority to obligations | What established products in this field share, sorted into essential, worth offering and set aside |
| Security | A login page or accounts, or real information a second device can reach | The fixed outcomes and the review procedure | Who could misuse the product. Every named attack class for this kind of product and the chosen technology, each with its mechanism, whether it is on by default and a test that attempts it |
| Performance | Something feels slow, or a list will reach thousands | Measure before and after, under the same conditions | Targets from the constraints, the platform's own measurement tools, its known costly patterns |
| Software architecture | It saves work or is shared | Trace the journey, agree on boundaries, protect saved work across failures and concurrent edits | How products with these constraints are structured and how those structures fail. The contract register for independently changing parts or external consumers |
| Code design and review | Every build of its own | One reason to change per unit, each rule in one place, explicit interfaces, enforced tools and a separate review | The language's and framework's style guide, formatter, linter, idioms and layout |
| Verification | A rule, saved data or access changes in an existing product | Predefined criteria, separate verification, real failure detection and creator judgment of taste | How this technology is tested, written as the test strategy and the definition of done |
| Interface | When people see or touch the product | Hierarchy, contrast, focused controls, failure and retry | The platform's interface conventions and the accessibility standard that applies |
| Operations | From the first launch decision | Seven requirements any route must meet | The chosen route, then the environment map, release steps and runbook written from what has worked |

The security reviewer identifies which attacks apply to the chosen technology. A security guide that names none is unfinished.

## What it borrows from software factories

The [design sources](sources.md#quality-and-release) informed these choices. Markdown keeps the records portable. The host supplies any isolation, enforcement and actual execution.

| Pattern | How it works here | Limit |
| --- | --- | --- |
| StrongDM's held-back scenarios | Verification writes user journeys before building. Builders receive outcomes and constraints. A judge replays the journeys from the real entry point. | A solo session shares context. Even separate agents can read shared files unless access is restricted. |
| OpenAI's short project map | `.rageship/CONTEXT.md` routes to small scoped contracts. | The agent must follow the route and read the current files. |
| Anthropic's progress files | Save state for continuing work. On resume compare files, current state and a known path through the accepted version. | Results can drift. Markdown cannot attest that a command ran. |
| One unit per worker, explicit blockers and a return step | Each contract names the base, dependencies, inputs and outputs. A builder returns work for verification. | No scheduler, access control or queue is installed. |
| Service stand-ins | Reproduce documented behavior with safe synthetic data and mark it simulated. | A live operation needs its own evidence. |

## Domain rules

A domain rule describes something the product must do because of how people work. Record each rule in `domain.md`. Use the same fields and trace the same evidence for practices in an aspect guide.

| Field | Content |
| --- | --- |
| ID | `D1`, `D2` and so on. Stable. A retired rule's ID is never reused. |
| Status | Active or retired |
| Basis | One of: creator decision, documented requirement, recommendation, provisional assumption |
| Source | The decision, source or observed example, with date and scope |
| Doubt | The counterexample considered, what is still uncertain and who can resolve it |
| Behavior | What the product does, and what the agent tells the creator and other workers |
| Check | Starting state, action, expected result and the important failure |
| Trace | Test name and location, or a reproducible replay, with any coverage gap |
| Recheck | What would trigger a fresh look, and what depends on the rule |

Who can confirm a rule depends on where it came from.

A practitioner can explain local practice. The creator sets product policy. A standard or provider can impose a constraint within its scope. A common pattern alone is a recommendation. Treat an unsupported rule as provisional, even if a second agent agrees, a generated test passes or the creator says nothing.

Check the rule separately from the software. A test can tell you whether the shop stops at 23 sales. You still need the photographer to tell you why the limit is 23.

### Tracing a rule to a check

1. Tests are named in plain words. The rule links to its test by name and location. A manual check records starting state, action and expected result.
2. The agent confirms the assertion would catch the mistake the rule exists to prevent.
3. Before release, pair each active objective outcome, behavior to preserve, rule and practice with the revision tested, the check and its result (passed, failed or unchecked).
4. Skipped, stale and absent results are unchecked. Simulated results leave the corresponding live behavior unchecked. A green build does not count as a pass by itself.
5. A failed or unchecked required check holds the release. A smaller candidate can proceed only after isolating the affected operation, verifying the remaining build and explaining its limits before approval.

#### Worked example from the print shop

The [first prompt](../README.md#try-it-in-an-empty-folder) reserves two of 25 prints for the gallery. Suppose the photographer confirms that online orders and sales at fairs draw from the remaining 23. The following is a test design for that shop.

| Where | What to record or verify |
| --- | --- |
| [`product/domain.md`](../rageship/assets/workspace/product/domain.md) | Record the photographer's decision as D1. For this edition, completed online and fair sales together cannot exceed 23. The two gallery copies stay reserved. |
| [Aspect guides](../rageship/assets/workspace/aspects/_aspect/guide.md) | Identify where both channels claim stock. Check that the chosen storage mechanism makes the last claim indivisible and that retrying an order cannot claim a second copy. |
| Project test, for example “the last print goes to the shop or the fair, never both” | Start with 22 sales and no holds. Attempt an online order and a fair sale concurrently. Expect one success and one sold-out response. Retry the winning request with the same order ID. Reload both views and verify 23 sales, zero available and two reserved. |
| [`state/checks.md`](../rageship/assets/workspace/state/checks.md) | Link D1 to the actual test and candidate revision. Record the observed result. A stock check with simulated payments leaves live payment behavior unchecked. |

If the photographer instead takes a separate allocation to each fair, revise D1 before writing the test. The shared-stock assumption would give the wrong expected result.

## Release controls

### Tiers

Choose the highest tier that applies to the operation, taking account of what it does, who uses it and which data it handles.

| Tier | Applies to | Bar before live use | Who can finish |
| --- | --- | --- | --- |
| 1 | Local toy or static content with no sensitive data, tracking or accounts | Exercise the requested path, inspect the exact files, check rights, links and secrets, know the removal path | A solo builder |
| 2 | Ordinary shared product, managed sign-in with basic contact data, everyday requests approved inside a team when the product itself moves no money, or provider-hosted checkout with no direct card handling | Build, regression and journey checks including failure, retry and access isolation. Dependency, secret, workload and recovery checks. Rehearsal on an isolated equivalent with rollback and restore verified | A solo builder after a separate self-review pass where policy allows. Use another reviewer when available |
| 3 | Direct card handling, sensitive health or financial records, decisions affecting safety or financial rights, children's data, privileged control over others' private data, irreversible high-impact actions | Tier 2, plus independent review and sign-off by a qualified human on the specific boundary. Until then the product ships as a sandbox with the live operation disabled | A qualified human |

The tiers are engineering defaults. The skill says they are not legal determinations.

### Try, Keep, Publish

| Word | Effect | Reaches the outside world |
| --- | --- | --- |
| Try | Opens an existing preview | No |
| Keep | Saves the chosen revision as a recoverable checkpoint | No |
| A mix ("B with A's wheels") | Creates a new candidate that must be checked again | No |
| Stop | Halts dispatch, cancels outstanding work where possible, reports anything still running | No |
| Publish | Deploys through the approved path | Yes |

The owner must approve the exact build, destination and audience. Ask again if any of the three changes. Check authority separately before spending money, transferring data externally, enabling tracking, changing access or taking destructive actions. Keep reviews, plans and questions read-only.

### Launch routes

The [operations playbook](../rageship/references/experts/operations.md) lets the project determine where to launch. The agent uses the brief and guides to work out what the creator needs, then checks each host, store or channel against seven requirements using current documentation, pricing and terms.

| The route must give the creator | Why |
| --- | --- |
| An account and data they own, with a way to export and leave | The product outlives the session and the agent |
| Release of one identified build, and a return to the previous one | Approval is for an exact build, and recovery needs a known target |
| A place for secrets outside the code | Secrets stay out of shipped artifacts and history |
| For durable data, a backup with a documented restore | A backup nobody has restored is unproven |
| A health signal and logs someone can read | Upkeep needs evidence |
| A known cost before sign-up and a spending limit or alert | Spending needs the owner's authority |
| A private or limited-audience stage before public | Publish is a separate decision from Try |

Record the decision and the options you ruled out. Guide the creator through sign-up, identity checks, terms, billing and MFA. Never ask for secrets in chat. Once you've tested both release and recovery, save the steps that worked in `aspects/operations/release.md`.

## How technology gets chosen

The agent follows [`practice.md`](../rageship/references/practice.md) before creating a project or changing a technical choice. Start with what the creator will receive and how people will use it. If that distinction matters and the project gives no answer, ask how someone will open it. Keep working choices unless evidence shows a gap.

| What the creator wants | What to build and check privately |
| --- | --- |
| Friends join the same game in Roblox | An editable place. Try joining with two clients in [Studio’s multiplayer test](https://create.roblox.com/docs/studio/testing-modes) and check what each player sees. |
| An Unreal Engine project they can edit and a game they can install | Open the project in the editor and try the scene. Separately, [package the game](https://dev.epicgames.com/documentation/en-us/unreal-engine/packaging-your-project) and launch it on the target machine. |
| Guests play immediately from a link on their phones | Try the game in the intended mobile browsers with touch controls, starting from the link. |
| An existing batch job can process a file overnight | Run the command from the job with sample input. Check the output and how the job detects a failure. |

These are examples. A reference to a game's lighting leaves the platform open. Local tools affect which claims the agent can verify. A missing editor leaves the editor check open, even if a separate visual study looks convincing.

1. **Constraints.** Describe the devices, expected load and response time. Identify what people share, what must survive a restart and what happens when two people act at once. Account for private data, money, rights, distribution rules, running costs and who will maintain the product.
2. **Research.** Check official documentation for the platforms, engines, frameworks and providers under consideration. Read applicable standards, security guidance and distribution rules. Record versions and dates. Look closely at where components interact. Keep to the few facts that could sink the build, and stop when another page wouldn't change it.
3. **Choice.** Rule out options that fail a requirement. Take the simplest delivery that keeps the most important promise on the device people will use. Check what the project, the platform and mature tools already provide before building a custom part. Prefer something that enforces the rule by default. Among good fits, take the one with fewer moving parts that the next developer is likely to know. Its license and cost must suit the creator's plans.
4. **Record.** Put the main choices and their reasons in the README. Write a [decision](../rageship/assets/workspace/decisions/000-template.md) only for a choice that's costly to reverse and too long for the README. Carry any remaining target checks into verification.

For a costly unresolved choice, identify the observation that would change the recommendation before running a trial. A [walk at sunset](how-rageship-works.md#where-will-you-play-it) might use a quick visual study to compare lighting. If offline play matters, try a cold launch on the target machine without a connection first. A route that cannot start offline needs a remedy or a different delivery choice. Then check controller navigation, reconnect mid-walk and measure frame timing through the densest trees. A lighting preference can stand even if that delivery route fails.

Without research access the agent works from what it knows, marks each practice as provisional recall and lists what to verify later.

### When automation pays off

Distinguish product automation from repeatable engineering checks. A small test that starts from known data can help from the first build. For an unattended workflow, check the frequency, inputs, reliability, savings, failure handling and who can intervene. Try an uncertain step under supervision. Keep external effects simulated until authorized. RageShip itself has no scheduler.

### Fixed outcomes

Apply the eight outcomes wherever the relevant boundary exists. Record the reason when setting aside a significant risk.

| Outcome | What must be true |
| --- | --- |
| Trust | Decisions that matter are enforced where the user cannot alter them. Everyone reads and writes only what they're allowed to, including lists, search and exports. |
| Input and output | Everything from outside is checked for shape, size and range, and shown as plain content. A program on the creator's computer answers only its own screens, unless sharing is the point. |
| Secrets and private data | Secrets stay out of the product, its history and logs. Personal data is the least the job needs and can be deleted. |
| Accountability | When several people use the product and a decision could be questioned later, it records who did what and when. The record can't be altered through the product. A correction adds a line. |
| Shared state | One authoritative source. A scarce thing is claimed in one indivisible step. When people really share it in this version, two of them are raced for the last one. |
| Outside effects | Anything that pays, sends or calls another service is safe to repeat. What happened is checked before a retry. |
| Recovery | Saved data has a copy somewhere else and a way back that has been tried. |
| Reproducibility | A clean machine can build, test and start the product from recorded steps, with dependencies pinned and few. |

Two agents can choose different tools for the same idea. The README says why, and a decision record covers any choice too long for it. Without a built-in stack, research quality matters. Offline records distinguish what the project already establishes from what the agent recalls.

## What depends on the host

On first use the agent checks which tools it has. Lasting limits go in the [project notes](../rageship/assets/workspace/CONTEXT.md) with the date. It uses harmless local checks and avoids probing credentials or making a live change to discover access.

| Missing | What the skill tells the agent to do |
| --- | --- |
| Web access | Work from project evidence and the creator's account. Mark uncertain rules provisional. |
| Separate workers | Cover each responsibility in sequence. Report review as self-review. |
| Usage reporting or a spending cap | Stay at three workers and say so. Ask before going further. |
| Browser or target device | Run logic and integration checks. Leave visual and device checks marked unchecked. |
| Git | Take a recoverable private snapshot before editing. Check parent directories before initializing a repository. |
| Required engine, runtime or build tools | Try compatible tools or authorized setup. Continue on the intended project, describe what still needs to run and leave build and launch steps. |
| Filesystem writes | Keep the same context in memory for the session. |
| Monitoring service | Record the gap and prepare a repeatable manual check. Never claim ongoing coverage. |

RageShip sets the order of work, interaction rules, record formats and release criteria. The model still has to judge the research, design the product and write the code.

## Controls to add around it

Use project and host controls to enforce policy. [The foundations playbook](../rageship/references/foundations.md) recommends a protected deployment path when available. Choose controls that fit the project.

- Protect the release branch and require the test and scan jobs to pass.
- Restrict deployment to CI and keep production credentials in the protected pipeline.
- Run a dedicated secret scanner and a dependency audit in CI.
- Use the host's permission settings to require confirmation for push, deploy and destructive commands.
- For tier 3 work, give the human reviewer the diff, the rule IDs and the check results the skill prepares, and make their approval a required step in the pipeline.

## What this repository checks

[Behavioral trials](../evals/README.md) compare what an agent does with and without the skill. They run by hand and sit outside the installed package. Read their limits before quoting a result.

CI runs [`scripts/validate.py`](../scripts/validate.py) on every push and pull request. It checks the single entry point, metadata, matching changelog version, Markdown-only package and local inline Markdown links. The entry point must be under 500 lines including frontmatter. Every playbook under `references/` needs a direct link from the entry point. Other installed files cannot route to playbooks. External URLs and heading fragments are outside these checks.

## Install, update and remove

| Host | Project path |
| --- | --- |
| Codex | `.agents/skills/rageship/` |
| Claude Code | `.claude/skills/rageship/` |

Use the [project installation instructions](../README.md#install). For a fresh Claude Code project, create `.claude/skills/` first. Some CLI versions skip the Claude Code link when that directory is missing, even if Codex installs successfully.

**Verify each host separately.** From each project path above, confirm that `SKILL.md`, `references/discovery.md`, `references/interpretation.md` and `assets/workspace/CONTEXT.md` are readable. The Claude Code folder may link to the shared copy. Reopen the project if necessary. Invoke `$rageship` in Codex or `/rageship` in Claude Code and ask it to explain the difference between Keep and Publish without changing files.

| Installation method | Update this project | Remove from this project |
| --- | --- | --- |
| [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) | `npx skills update --project rageship` | `npx skills remove rageship`. Review the selected agents before confirming. |
| Manual copy | Replace the whole installed `rageship/` folder, preserving any local edits first. | Remove only the copy you placed in the host's skills directory. |

Read `metadata.version` in the installed `SKILL.md` and compare it with the [changelog](../CHANGELOG.md).

Removing the skill leaves the project's `.rageship/` folder and any project pointer in place. They are plain Markdown and stay readable without it.
