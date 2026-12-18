# Technical reference

RageShip 0.19.0 · [Setup and troubleshooting](#install-update-and-remove) · [Load order](#what-loads-when) · [Intent and corrections](#how-intent-travels) · [Workspace](#records-written-in-the-creators-project) · [Rule to test](#tracing-a-rule-to-a-check) · [Release controls](#release-controls) · [Host limits](#what-depends-on-the-host)

For the reasoning behind the design, read [How RageShip works](how-rageship-works.md). For the instructions themselves, read [`SKILL.md`](../rageship/SKILL.md).

## What RageShip is

RageShip is one portable [Agent Skill](https://agentskills.io/specification). A compatible host can load it by name or select it for a request. It contains instructions and fill-in templates. It contains no code, hooks, MCP servers, scripts or binaries, and `scripts/validate.py` fails the build if a non-Markdown file appears in the skill folder.

Everything RageShip does is something the agent does because the text told it to. It has no way to intercept a tool call. Treat every "never" and "requires approval" in the skill as an instruction to the model, and put hard limits in the host and the project. [Controls to add around it](#controls-to-add-around-it) lists the ones worth having.

## Package layout

The skill has three layers. Each loads at a different moment, so no file carries everything.

| Layer | Where | Loaded | Holds |
| --- | --- | --- | --- |
| Kernel | `SKILL.md` | Whenever the skill triggers | The loop, and a table saying which playbook to open when |
| Playbooks | `references/` and `references/experts/` | One at a time, when its phase or expert is active | How to do one phase, or one expert's baseline, research and review |
| Workspace kit | `assets/workspace/` and `assets/project/` | A file at a time, when the project first needs that record | The standard shape of every project record, with what belongs in it |

```text
rageship/
├── SKILL.md                  kernel
├── references/               phase playbooks
│   ├── interpretation.md     infer intent, test readings and learn scoped vocabulary
│   ├── creator.md            advise, ask, show options, undo, spoken input
│   ├── foundations.md        check the environment, set up an empty project, root README
│   ├── workspace.md          records, corrections, resume and Keep
│   ├── discovery.md          learn the real workflow, write rules and scenarios
│   ├── aspects.md            map what the product must get right and which experts it needs
│   ├── practice.md           research an aspect, choose technology, the fixed outcomes
│   ├── delegation.md         work contracts for separate workers
│   ├── release.md            exposure tiers and the release sequence
│   ├── repair.md             recurring problems and incidents
│   ├── handoff.md            pass the project to a team
│   └── experts/              expert playbooks, which double as worker briefs
│       ├── security.md
│       ├── performance.md
│       ├── architecture.md
│       ├── code-design.md
│       ├── verification.md   test strategy, tracing rules to checks, judging from outside
│       ├── interface.md      when people see or touch the product
│       └── operations.md     hosting, launch and the live product
└── assets/
    ├── workspace/            the kit: one file per standard record, mirroring .rageship/
    └── project/              project pointer, README.md and HANDOFF.md
```

Only the kernel links to playbooks. They can link to the corresponding kit files. The coordinator can give a worker an expert playbook and a scoped project contract. Each is part of the same installed skill.

The skill names no framework, database, engine, provider or host. That is deliberate. Technology is an output of each project's research, recorded in that project. The kit fixes the shape of each record and leaves the content to that research, which is how records stay standard across a game, a store and an internal tool.

### Why one skill

The [Agent Skills specification](https://agentskills.io/specification) supports a short entry point with progressive disclosure. Direct links from the kernel follow [Anthropic's authoring guidance](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices). One installation keeps the routing instructions and kit together without cross-skill dependencies.

Discovery varies. [Codex CLI](https://learn.chatgpt.com/docs/build-skills) omits descriptions from the initial skill list by default from version 0.176.0. [Claude Code](https://code.claude.com/docs/en/skills) can use descriptions to match a request. Call `$rageship` or `/rageship` explicitly on first use. When project policy permits it, a [pointer](../rageship/assets/project/POINTER.md) helps later sessions find the route. It depends on the host loading those project instructions.

## What loads when

The host loads [`SKILL.md`](../rageship/SKILL.md) when it activates RageShip. The table describes when the instructions call for each [playbook](../rageship/references/). Actual file reads depend on the agent and host.

| Situation | Reads |
| --- | --- |
| When selected | `SKILL.md` |
| Clear, reversible edit within known rules | Direct change and focused check. No full discovery or review cycle |
| Ambiguity, creative direction, new feedback or conflicting evidence | `interpretation.md` |
| First use in a project, or the environment changed | `foundations.md` |
| Set up, reconcile or save records, resume substantial work | `workspace.md` with the project route, current state and relevant contracts |
| Advice, a choice between options, an undo, spoken input | `creator.md` |
| New product, substantial feature, or a changed rule, audience, platform or risk | `discovery.md`, `aspects.md`, `practice.md` |
| Work handed to separate workers | `delegation.md`. Each worker reads one expert playbook and one project folder |
| Building a unit | `experts/architecture.md` and `experts/code-design.md`, plus `experts/interface.md` for what people use |
| Trust, access, data or abuse | `experts/security.md` |
| Responsiveness, capacity or cost | `experts/performance.md` |
| Planning checks or judging a candidate | `experts/verification.md` and affected aspect guides |
| Launch, hosting or a live product | `experts/operations.md` |
| Classifying exposure or considering release | `release.md` |
| The same bug came back, or something broke for users | `repair.md` |
| Transfer to a team | `handoff.md` |

A change to who can buy the last print calls for fresh domain work. A color change to the buy button usually needs only a visual check and a checkout replay. Data loss, access changes and workflow changes always deserve the relevant deeper checks, even on a private laptop.

### From a promise to a failure test

The entry point puts the most important safeguards before the routing table. On a new build, the agent should read the relevant procedures and check actual primary material before choosing the design. Capture one applicable domain rule, its basis and exception in the project. Give the most consequential risk a short guide explaining the chosen mechanism and how it could fail. A current, applicable project source can be reused. If access is missing, record what is provisional.

Take “I want to finish this tomorrow.” A successful save indication is only the first observation.

| Challenge | Evidence to seek |
| --- | --- |
| Close and reopen the product | The actual content returns and remains editable. |
| Open an older copy and edit both | A stale writer cannot silently replace new work. The creator can recover a conflicting edit. |
| Interrupt a write or run out of space | The product signals unsaved work and preserves the last good copy. |
| Undo, try a damaged import, then redo | Rejected content leaves both the document and its history intact. |
| Grow the document | Compare both editing and inserting an item in small and large populated samples. Measure through confirmed save and inspect which items were recreated. |

[Architecture](../rageship/references/experts/architecture.md) covers write coordination and recovery. [Verification](../rageship/references/experts/verification.md) asks for a repeatable product check and a separate pass through the actual entry point. The product keeps its own checks. No runner ships with the skill.

For the highest risk, link the exact prerequisites, startup, ready state, action, observable effect and cleanup from the [verification strategy](../rageship/assets/workspace/aspects/verification/strategy.md) or existing notes. Repeat the check in isolation using just those instructions. A missing dependency blocks setup. A check that reads yesterday's file measures the wrong thing. A correctly reopened document missing today's drawing indicates a product failure. Keep the affected outcome unchecked until the right revision passes. Keep private judging cases out of builder inputs.

When [two fixes fail](../rageship/references/repair.md), look across sessions in the existing [finding](../rageship/assets/workspace/aspects/_aspect/findings.md). Preserve the failed attempts and compare with a known working copy in isolation. Record any common assumption and the result of a check that could disprove it before trying a different explanation. For a recurring bug, prevent the invalid state where possible and keep the original reproduction.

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
    I --> K["Update affected product and domain records"]
    K --> A["Map expertise and choose techniques"]
    A --> V["Prepare observable checks and separate judging cases"]
    V --> W["Issue scoped contracts and build privately"]
    W -->|Challenge or stale inputs| I
    W -->|Returned| C["Review, integrate and replay scenarios"]
    C -->|New evidence| I
    C --> P["Show the result and explain gaps"]
    SE --> P
    P -->|Feedback| R
    Q -->|Publish request| G["Check actual candidate and release tier"]
    G -->|Checks and required approvals complete| L["Publish and verify live"]
    G -->|Unresolved risk| H["Hold affected operation"]
```

The coordinator revisits only affected steps. A correction can arrive during any of them. A release always takes its own route, even after a one-line edit.

### How intent travels

See the [Night Shift example](../examples/README.md) for unedited project records from a two-turn build with a change of creative direction.

Interpretation is a recurring product responsibility. [The playbook](../rageship/references/interpretation.md) handles consequential ambiguity. The same records carry the original outcome through a single session or several workers.

Start with what a practitioner could inspect. For “it floats in turns,” replay the same steering input on the accepted and current versions. Compare the car's heading with the direction of the view as the steering returns to center. If the car behaves identically while the view keeps turning, isolate the camera first. If the car itself keeps turning, investigate steering response. Neither observation establishes what the creator prefers. Show one controlled change.

If a business decision remains, keep the conversation on that choice. For example, an offline job request can be saved on a phone, but the office might already have booked the slot. Find out whether the crew must guarantee the time before choosing a reservation policy. Continue independent work while the affected design stays open.

| Example | Where it goes | How it affects the work |
| --- | --- | --- |
| “Make the cars feel heavier. Keep the drift.” | [Brief](../rageship/assets/workspace/product/brief.md), outcome `I1` | Identify the accepted lap, steering and drift response to protect. Leave the technique open. |
| A handling review suggests body roll or a change to the driving model | [Aspect guide](../rageship/assets/workspace/aspects/_aspect/guide.md) | Compare a reversible visual cue first. A physics rewrite needs a reason tied to the desired behavior. |
| “I like that lean, but keep the camera level.” | Brief, scoped preference `P1` | Record the revision seen and apply the preference to driving. Leave the replay camera undecided. |
| A worker finds that the camera inherits the car's roll | [Return report](../rageship/assets/workspace/work/_unit/output/report.md) | Identify the affected ID, evidence, effect and distinguishing check. The coordinator resolves the conflict. |
| An older camera change returns | [Work contract](../rageship/assets/workspace/work/_unit/CONTEXT.md) and [checks](../rageship/assets/workspace/state/checks.md) | Compare revisions and affected IDs. Hold stale work, preserve unrelated changes and issue updated inputs. |
| The new candidate is ready | Technical results and a matched preview | Replay the same steering input, check timing, speed and horizon stability. Ask the creator to judge the weight. |

Store a short sanitized phrase, scope and basis for meaningful corrections. A preference is provisional until explicitly stated or clearly isolated by a choice. Keep saves a version without endorsing every attribute. A later correction supersedes the earlier reading only within its scope.

Follow the changed IDs through guides, decisions, assignments, judging cases and checks. Look for implicit dependencies too. Retain prior results with their revisions. Retire a case only for a justified change of goal or rule. Recheck affected behavior on the new candidate. Cite sources without copying private records, transcripts or credentials.

## Records written in the creator's project

The installed folder contains reusable instructions. The project's `.rageship/` directory holds its own research, decisions and work records. Each task folder specifies the inputs, procedure and outputs for the agent taking that role.

```text
.rageship/
├── CONTEXT.md             route: what this is, where things are, what to read for which job
├── product/
│   ├── brief.md           what is being made, for whom, what must change and what must stay
│   └── domain.md          how the work is really done, as rules D1, D2...
├── scenarios/
│   ├── CONTEXT.md         the validator's contract
│   └── scenarios.md       end-to-end stories SC1, SC2... in the creator's words, held back from builders
├── aspects/
│   ├── CONTEXT.md         the map: every aspect, its exposure, decisions and research status
│   ├── security/          standing
│   ├── performance/       standing
│   ├── architecture/      standing
│   ├── code-design/       standing
│   ├── verification/      standing, plus strategy.md (test strategy and definition of done)
│   ├── interface/         when people see or touch the product
│   ├── operations/        from the first launch decision, plus environments.md, release.md, runbook.md
│   └── <product-aspect>/  one per consequential aspect, each holding:
│       ├── CONTEXT.md     the expert's contract: Inputs, Process, Outputs
│       ├── guide.md       sourced practices with IDs, mechanism and checks
│       ├── sources.md     what was read, version, date, what was taken
│       └── findings.md    what was found wrong, open and closed
├── decisions/             numbered choices that are costly to reverse
├── work/
│   └── <NNN-outcome>/     one folder per piece of work
│       ├── CONTEXT.md     the work contract: Inputs, Process, Outputs
│       └── output/report.md   results by ID, gaps, challenges
└── state/
    ├── now.md             how to resume, last kept version, candidate
    ├── checks.md          every active ID, its check and its result on the candidate
    └── risks.md           what could go wrong and what was knowingly left undone
```

When permitted, the coordinator adds one pointer block to the applicable project instructions, preserving unrelated guidance.

### Standard records

Use the paths below as each record becomes useful. A small edit creates no new records. A local toy can keep minor concerns inline, with separate judging cases and a brief sourced guide for the main risk. Give each dedicated aspect or work folder a contract. Shared products use the full structure as each trigger arises.

| A team would call it | Record | Created | Kept by |
| --- | --- | --- | --- |
| Entry point for agents | `.rageship/CONTEXT.md` | First writable checkpoint | Coordinator |
| Product brief | `product/brief.md` | First writable checkpoint | Coordinator |
| Current state | `state/now.md` | First writable checkpoint | Coordinator |
| Requirements and obligations | `product/domain.md` | Discovery | Coordinator |
| Acceptance scenarios | `scenarios/` | Before the first build | Verification |
| Aspect map | `aspects/CONTEXT.md` | After discovery | Coordinator |
| Aspect contract, guide and source log | `aspects/<aspect>/` | Dedicated work or research on that aspect | That aspect's expert |
| Architecture overview | `aspects/architecture/guide.md` | First design decisions | Architecture |
| Interface contract register | `aspects/architecture/contracts.md` | More than one part, or an outside consumer | Architecture |
| Coding and contribution rules | `aspects/code-design/guide.md` | When the technology is chosen | Code design |
| Security requirements and threat list | `aspects/security/guide.md` | When the technology is chosen | Security |
| Test strategy and definition of done | `aspects/verification/strategy.md` | Before the first build | Verification |
| Decision log | `decisions/` | Each choice that is costly to reverse | Coordinator |
| Task and its result | `work/NNN-outcome/` | Contract before work, report on return | Coordinator, then the worker |
| Test results | `state/checks.md` | First candidate | Verification |
| Review findings | `aspects/<aspect>/findings.md` | First finding | That aspect's expert |
| Risk register and deferred work | `state/risks.md` | First known risk | Coordinator |
| Environment map | `aspects/operations/environments.md` | First launch decision | Operations |
| Release and rollback process | `aspects/operations/release.md` | Once the steps have worked | Operations |
| Runbook | `aspects/operations/runbook.md` | First live signal | Operations |
| Incident report | `work/NNN-outcome/output/incident.md` | After anything breaks for real users | Operations |
| README and setup guide | `README.md` in the project root | First kept version | Coordinator |
| Handoff index | `HANDOFF.md` in the project root | On transfer | Coordinator |

Two things a team would keep are deliberately absent. There is no onboarding checklist, because resuming from the route and the handoff index covers it. There is no separate record of process deviations, because anything the skill asked for that could not be done is written where it applies as unchecked, simulated or an open risk.

### Contracts

Every aspect folder and work folder has a `CONTEXT.md` with the same three parts.

| Part | Form | Purpose |
| --- | --- | --- |
| Inputs | Table: Source, Location, Scope, Why | Names each file to read and the IDs or section within it. Nothing else is loaded. |
| Process | Numbered steps | What to do. A work contract also lists owned paths, permitted tools and stop conditions. |
| Outputs | Table: Artifact, Location, Format | Where results go. Nothing is written anywhere else. |

### Layers and the read rule

| Layer | File | Answers | Read |
| --- | --- | --- | --- |
| 0 | Project instructions and the skill | Where am I | Always |
| 1 | `.rageship/CONTEXT.md` | Where do I go | On entry and on resume |
| 2 | The `CONTEXT.md` of an aspect or work folder | What do I read, do and write | For the task in hand |
| 3 | `product/`, an aspect's `guide.md`, `decisions/` | What rules apply | Only what the contract's Inputs name |
| 4 | `work/*/output/`, `state/`, the product itself | What am I working with | Only what the contract's Inputs name |

The routing rule calls for reading only the named inputs. A validator judging a candidate uses the scenario contract, safe sample data and the entry point. The builder should receive only the observable failure and relevant criteria.

### Rules of the folder

| Rule | Effect |
| --- | --- |
| A folder scopes a role | `aspects/security/` supplies the evidence, limits and tasks for security work. |
| One home for each fact | A rule, practice or decision lives in one file and is cited elsewhere by path and ID. |
| Record dependencies | Work references decisions and aspect guides. Both trace to scoped product outcomes and rules. |
| Files stay small | A `CONTEXT.md` stays under 80 lines, any other record under 200. Larger files are split by topic. |
| Every file is an edit surface | A person or another agent may change any file. The agent reads from disk before relying on it. |
| Handoff through folders | One unit's `output/report.md` is the next unit's input and the reviewer's evidence. Findings go to the aspect's `findings.md`. |
| Builders stop at returned | A work unit's status runs planned, ready, in progress, returned, checked, integrated. The builder stops at returned. Verification moves the unit forward. |
| Scenarios are held back | `scenarios/` never appears in a builder's Inputs. Verification judges the running candidate. Actual isolation depends on the host. |
| One unit at a time | An agent holds one work folder and records its result before opening the next. |
| Write before you work | The contract and its status are saved before the work starts, so the next session can reconcile interrupted work. |
| Unknowns are marked in place | `OPEN:` plus the question and who can answer it. The route carries the count. A release waits on any it depends on. |
| Reconcile after change | The coordinator identifies affected records, pauses dependent work and rechecks the combined result. |
| Depth follows exposure | A simple edit can skip new records. A toy can use compact sections. |

Exclude credentials, customer data, raw chat and unsanitized output. A past approval in the notes cannot authorize another release. If the project already has equivalent documents, the route points to those.

### How the coordinator chooses expertise

There is no fixed team beyond the standing experts. The aspect map decides which expertise a product needs.

1. Derive responsibilities from outcomes and exceptions. Consider perception, motion, sound, trust, money, identity, shared state, devices, access, regulation and recovery where relevant. Add a specialty when it changes a decision or covers a distinct risk.
2. For each consequential aspect it creates the folder, researches current practice in primary sources, logs them in `sources.md` and writes `guide.md`.
3. The coordinator assigns a role by pointing an agent at the relevant guide. Each worker's contract names the aspect folders it needs. Without workers, one agent covers the roles in sequence. A role assignment alone supplies no independent expertise.
4. A reviewer opens the same aspect folder plus the work unit's report, traces each ID to its enforcement and its check, and writes to `findings.md`.

The same structure serves a game, a store or an internal tool, because nothing in it names a product type.

### Standing experts

The first five concerns apply on every project. They can be sequential passes by one agent. Each has a playbook in the skill holding a short baseline, the research it must do and how it reviews. Its depth comes from that research, written into its project folder.

| Expert | On the map | Baseline in its playbook | What research adds to its folder |
| --- | --- | --- | --- |
| Security | Always | The fixed outcomes and the review procedure | Who could misuse the product. Every named attack class for this kind of product and the chosen technology, each with its mechanism, whether it is on by default and a test that attempts it |
| Performance | Always | Measure before and after, under the same conditions | Targets from the constraints, the platform's own measurement tools, its known costly patterns |
| Architecture | Always | Trace the journey, agree on boundaries, protect saved work across failures and concurrent edits | How products with these constraints are structured and how those structures fail. The contract register when there is more than one part |
| Low-level design and code quality | Always | One reason to change per unit, each rule in one place, explicit interfaces, clean tools | The language's and framework's style guide, formatter, linter, idioms and layout |
| Verification | Always | Predefined criteria, separate verification, real failure detection and creator judgment of taste | How this technology is tested, written as the test strategy and the definition of done |
| Interface | When people see or touch the product | Hierarchy, contrast, focused controls, failure and retry | The platform's interface conventions and the accessibility standard that applies |
| Operations | From the first launch decision | Seven requirements any route must meet | The chosen route, then the environment map, release steps and runbook written from what has worked |

The skill contains no technology-specific check such as a named web vulnerability. Those names are the security expert's first job: the skill states that a security guide with no named attack classes is unfinished.

## What it borrows from software factories

The [design sources](sources.md#quality-and-release) informed these choices. Markdown keeps the records portable. The host supplies any isolation, enforcement and actual execution.

| Pattern | How it works here | Limit |
| --- | --- | --- |
| StrongDM's held-back scenarios | Verification writes user journeys before building. Builders receive outcomes and constraints. A judge replays the journeys from the real entry point. | A solo session shares context. Even separate agents can read shared files unless access is restricted. |
| OpenAI's short project map | `.rageship/CONTEXT.md` routes to small scoped contracts. | The agent must follow the route and read the current files. |
| Anthropic's progress files | Record work before starting. On resume compare files, current state and a known path through the accepted version. | Results can drift. Markdown cannot attest that a command ran. |
| One unit per worker, explicit blockers and a return step | Each contract names the base, dependencies, inputs and outputs. A builder returns work for verification. | No scheduler, access control or queue is installed. |
| Service stand-ins | Reproduce documented behavior with safe synthetic data and mark it simulated. | A live operation needs its own evidence. |

## Domain rules

A domain rule is one behavior the product must have because of how the work is done. A practice in an aspect guide has the same shape and is traced the same way. Each rule in `domain.md` records:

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

Two properties matter more than the format.

The basis decides who can confirm a rule. A practitioner can explain local practice, the creator can choose product policy, a standard or provider can set a constraint within its scope, and a common pattern is only a recommendation. The skill says outright that another agent's agreement, a generated test and the creator's silence do not establish a fact. A rule the agent wrote without such a basis stays a provisional assumption.

The rule and the software are checked separately. A passing assertion provides evidence for the cases it exercises. Establishing that the rule applies needs independent evidence.

### Tracing a rule to a check

1. New tests carry the rule or practice ID in their name. Existing tests are linked from the rule by exact name and location. A manual check records starting state, action and expected result.
2. The agent confirms the assertion would catch the mistake the rule exists to prevent.
3. Before release, each active objective outcome, preservation constraint, rule and practice that applies to the build is paired with the candidate revision, the check and the observed outcome: passed, failed or unchecked.
4. Skipped, stale and absent results are unchecked. Simulated results leave the corresponding live behavior unchecked. A green build with a matching ID does not count as a pass.
5. A failed or unchecked required check holds the release. A smaller candidate can proceed only after isolating the affected operation, verifying the remaining build and explaining its limits before approval.

#### Worked example from the print shop

The [first prompt](../README.md#try-it-in-an-empty-folder) reserves two of 25 prints for the gallery. Suppose the photographer confirms that online orders and sales at fairs draw from the remaining 23. The following is a test design for that shop.

| Where | What to record or verify |
| --- | --- |
| [`product/domain.md`](../rageship/assets/workspace/product/domain.md) | Record the photographer's decision as D1. For this edition, completed online and fair sales together cannot exceed 23. The two gallery copies stay reserved. |
| [Aspect guides](../rageship/assets/workspace/aspects/_aspect/guide.md) | Identify where both channels claim stock. Check that the chosen storage mechanism makes the last claim indivisible and that retrying an order cannot claim a second copy. |
| Project test, for example `D1_last_print_shared_between_shop_and_fair` | Start with 22 sales and no holds. Attempt an online order and a fair sale concurrently. Expect one success and one sold-out response. Retry the winning request with the same order ID. Reload both views and verify 23 sales, zero available and two reserved. |
| [`state/checks.md`](../rageship/assets/workspace/state/checks.md) | Link D1 to the actual test and candidate revision. Record the observed result. A stock check with simulated payments leaves live payment behavior unchecked. |

If the photographer instead takes a separate allocation to each fair, revise D1 before writing the test. The shared-stock assumption would give the wrong expected result.

## Release controls

### Tiers

The agent classifies the actual behavior, users and data, and applies the highest tier that fits the affected operation.

| Tier | Applies to | Bar before live use | Who can finish |
| --- | --- | --- | --- |
| 1 | Local toy or static content with no sensitive data, tracking or accounts | Exercise the requested path, inspect the exact files, check rights, links and secrets, know the removal path | A solo builder |
| 2 | Ordinary shared product, managed sign-in with basic contact data, provider-hosted checkout with no direct card handling | Build, regression and journey checks including failure, retry and access isolation. Dependency, secret, workload and recovery checks. Rehearsal on an isolated equivalent with rollback and restore verified | A solo builder after a separate self-review pass where policy allows. Use another reviewer when available |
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

Publish needs explicit approval from the owner for the exact build, destination and audience, and the agent must ask again if any of the three changes. Separately, the agent is told to verify authority before spending, external transfers, tracking, access changes and destructive actions. Reviews, plans and questions are read-only.

### Launch routes

The [operations playbook](../rageship/references/experts/operations.md) leaves the host, store and channel open. The agent derives what delivery must provide from the brief and guides, researches current candidates in their own documentation, pricing and terms, and checks seven requirements before choosing.

| The route must give the creator | Why |
| --- | --- |
| An account and data they own, with a way to export and leave | The product outlives the session and the agent |
| Release of one identified build, and a return to the previous one | Approval is for an exact build, and recovery needs a known target |
| A place for secrets outside the code | Secrets stay out of shipped artifacts and history |
| For durable data, a backup with a documented restore | A backup nobody has restored is unproven |
| A health signal and logs someone can read | Upkeep needs evidence |
| A known cost before sign-up and a spending limit or alert | Spending needs the owner's authority |
| A private or limited-audience stage before public | Publish is a separate decision from Try |

The choice is recorded as a decision with the options rejected. The agent guides the creator through personal steps such as sign-up, identity checks, terms, billing and MFA. The skill forbids asking for secrets in chat. Once a release and a recovery have worked, their actual steps go into `aspects/operations/release.md`.

## How technology gets chosen

[`practice.md`](../rageship/references/practice.md) contains no default stack and no fallback. It gives the agent a four-step procedure per aspect.

1. **Constraints.** State what the aspect demands in observable terms: devices, shared state, what survives a restart, simultaneous actions, response time and load, private data, money and rights, distribution rules, running cost, who maintains it.
2. **Research.** Read the official documentation of candidate platforms, engines, frameworks and providers, the applicable standard or security guidance, and the channel's rules. Record version and date. Research the seams where aspects meet. Stop when the accepted approach, the main alternative, the costliest mistake and the way to observe it can all be stated.
3. **Choice.** Choose per aspect, then reconcile to the smallest set that satisfies all of them. Criteria: fit, safe behavior by default, maintenance and documentation at the current version, operating burden on the creator, cost, ownership, exit. Popularity and the agent's familiarity are excluded as reasons.
4. **Record.** Write the guide and the [decision](../rageship/assets/workspace/decisions/000-template.md) into the project. State which constraints ruled out alternatives and what the preview can demonstrate. Carry any remaining target checks into verification.

For a costly unresolved choice, identify the observation that would change the recommendation before running a trial. A [walk at sunset](how-rageship-works.md#where-will-you-play-it) might use a quick visual study to compare lighting. If offline play matters, try a cold launch on the target machine without a connection first. A route that cannot start offline needs a remedy or a different delivery choice. Then check controller navigation, reconnect mid-walk and measure frame timing through the densest trees. A lighting preference can stand even if that delivery route fails.

Without research access the agent works from what it knows, marks each practice as provisional recall and lists what to verify later.

### Fixed outcomes

Apply the nine outcomes wherever the relevant boundary exists. Record the reason when setting aside a significant risk.

| Outcome | What must be true |
| --- | --- |
| Trust | Decisions that matter are enforced where the user cannot alter them. Every read and write is limited to what the identity may touch. Proven with two synthetic identities and an anonymous one. |
| Input and output | Everything crossing a boundary is checked, and nothing received can be reinterpreted as instructions. |
| Secrets and private data | Secrets stay out of artifacts, history, logs and fixtures. Personal data is minimal, bounded in retention, protected and deletable. |
| Shared state | One authoritative source. A scarce thing is claimed atomically, tested by racing two actors. |
| Outside effects | Anything that moves money, sends a message or calls a provider is verified at its source and safe to repeat. |
| Bounded work | Caps on what one request, participant or job can consume. |
| Recovery | Backup, rehearsed restore, stated tolerance for loss and downtime. |
| Supply chain | Dependencies pinned, audited and few. |
| Reproducibility | A clean machine can build, test and start the product from recorded steps. |

Two consequences of this design are worth knowing. Two runs of the same idea can arrive at different technology, and the decision record is where to see why. Research quality carries more weight than it would with a built-in stack, so offline work distinguishes existing evidence from provisional recall.

## What depends on the host

On first use the agent checks which tools it has. At the next writable checkpoint it records the check date, relevant limits and their impact in [`state/now.md`](../rageship/assets/workspace/state/now.md). It uses harmless local checks and avoids probing credentials or making a live change to discover access.

| Missing | What the skill tells the agent to do |
| --- | --- |
| Web access | Work from project evidence and the creator's account. Mark uncertain rules provisional. |
| Separate workers | Cover each responsibility in sequence. Report review as self-review. |
| Browser or target device | Run logic and integration checks. Leave visual and device checks marked unchecked. |
| Git | Take a recoverable private snapshot before editing. Check parent directories before initializing a repository. |
| The needed runtime | Use an installed toolchain or guide the creator through the one install step. Never silently swap a shared product for a local simulation. |
| Filesystem writes | Keep the same context in memory for the session. |
| Monitoring service | Record the gap and prepare a repeatable manual check. Never claim ongoing coverage. |

Model quality is the other variable. The skill supplies the order of work, the interaction rules, the record formats and the release bar. Research judgment, code quality and design quality come from the model running it.

## Controls to add around it

Use project and host controls to enforce policy. [The foundations playbook](../rageship/references/foundations.md) recommends a protected deployment path when available. Choose controls that fit the project.

- Protect the release branch and require the test and scan jobs to pass.
- Restrict deployment to CI and keep production credentials in the protected pipeline.
- Run a dedicated secret scanner and a dependency audit in CI.
- Use the host's permission settings to require confirmation for push, deploy and destructive commands.
- For tier 3 work, give the human reviewer the diff, the rule IDs and the check results the skill prepares, and make their approval a required step in the pipeline.

## What this repository checks

[`scripts/validate.py`](../scripts/validate.py) runs in CI on every push and pull request. It checks the single skill entry point, its name and description, the matching changelog version, the Markdown-only package and local Markdown link paths. It skips external URLs and does not check heading fragments.

The validator checks package structure. The [example run](../examples/README.md#provenance-and-limits) illustrates the behavior of one agent and includes its limitations. The repository contains no automated measurement of agent behavior.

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
