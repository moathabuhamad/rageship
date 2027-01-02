# Changelog

## 0.24.0

**This shape has no test results yet.** The [published test](evals/results/0.24.0.md) used commit `cf0600b`, and the [practice results](evals/results/0.24.0-practice.md) used later copies. Both had a different flow.

### The team

- Talk, research and build at the same time. While the creator talks with the main agent, other agents look up the trade, the technology and the best practices for that kind of software. Building agents then work from what was found.
- Bring a software team's roles into the chat. Your agent is the project manager. It opens the page for pre-sales, the trade expert, the designer, the solution architect, the software architect, the QA lead or DevOps when a message needs one. Each role leaves something that can be checked.
- Follow the same five steps for every message. Hear what it means, hold it against what the team knows, bring in who it needs, build and check it, then reply. Earlier versions put most of their weight on the first build.
- Keep one drawing of the product for life, in `Drawing.html`. It shows the parts, what passes between them, the rules, what's hard to change and the stage it's in. It opens offline, on a phone too, and the agent changes only the facts at the top.
- Build what fits straight away. Change the page and the drawing first when a part or a rule changes. Ask one question, with a recommendation, only when the choice is hard to undo.
- Say so before building something that will hurt later. If the creator still wants it, build it and write it down, unless it breaks a safeguard.
- Say which stage the work is in and teach one thing worth learning in most replies, with the engineer's word once in brackets.
- Bring in a second agent that hasn't seen the work before a launch, and for anything that takes money or opens other people's details. It tries to break the product and changes nothing.
- Drop the helper that built its own version from the same message, the one that compared the two and the one that wrote the tests. They added time and tokens, and nobody hiring a software company would expect them.

### The project folder

- Fill `.rageship/` for every product from [five blank pages](rageship/assets/project-folder/), which are a map, the product, the trade, the architecture and the coding practices. 0.23.0 had 25 blank files. Every agent starts at the map and reads only the pages its job needs.
- Write a line only if it changes what someone would build, and say whether the creator said it, a source did or it's a guess. Advice that fits any product stays out.
- Look up best practice for that kind of product on the chosen technology, at today's versions. Each one says what goes wrong without it, where the code shows it done right and what catches a slip.
- Ask the creator up to three questions at the start, each with a guess, without waiting for the answers. Write every answer down once, with its date.
- Brief every other agent the same way, with one job, the pages to read, the files it may change and what to send back.
- Point to the map from the project's own instructions before the first code. Some hosts no longer show the model a skill's description, so a new chat may not think of RageShip without it.
- Turn a mistake that happened twice into a test. Add a test that fails when one part uses another that it shouldn't.
- Keep using older records under `.rageship/` where a project has them.

### The product

- Start from what a good agent does when it's asked to bring in the best practices, then add what practice builds showed it tends to miss. The whole skill drops from about 21,900 words to about 10,800.
- Compare the simplest stack that could do the job with the strongest other one, and settle what the product keeps and what later changes must never touch, before building.
- Let the creator try the main job as soon as it works, before the tests are written.
- Learn the trade before designing. Draft the work people repeat, treat the odd cases of that trade as normal and put everything on an offer, a bill or a sheet that the best in the trade put on theirs.
- Stop each trouble the creator named instead of only warning about it. When something it depends on is missing or unlikely, the product takes the safe side and says what would settle it.
- Show what a choice will do before it's saved, such as when an order will be ready and who it makes late.
- Keep made-up entries and real ones apart. A pasted list shows how each line was read before it counts.
- Run a [check in the browser](rageship/references/screen-check.md) on every main screen, at phone and laptop size.
- Stop telling the agent how the product should look. In a [blind comparison](evals/results/0.24.0-practice.md#looks-by-eye) the owner preferred the plain builds. Colors, lettering and gaps sit in one file so the look can change later.
- Leave every product decision to the creator. If they want a login page, it's in the first version and works for real. Only a part that takes card numbers itself or could injure someone is held back until someone qualified has checked it.
- Run on the devices people named from the first day, with their own information.
- Write the least code that does the whole job. Aim for about 2,000 lines in a first version and offer what was left out.
- When someone wants their own version of a professional program, such as “Create an AutoCAD clone”, learn how the work is done, study open products of that kind, try the technology on the hardest part, then build one whole job and have a second agent try it as someone switching from the named product.

### Testing

- Compare RageShip with a [one-sentence request for best practices](evals/protocol.md) instead of a bare request, with the bar set in advance. Correct the published 0.23.0 comparison.

## 0.23.0

- Sweep each part of a product for conditions nobody mentions, such as an exact limit, two people at once or an edit after approval. Settle each one, assume it with a reason or leave it out on purpose. A small toy gets a few checks.
- Before changing an existing product, run its checks, trace what the change could reach and confirm a way back. Repeat the same checks afterwards.
- When two wishes can't both be true, show the conflict on one example and let the creator choose.
- Let the creator click through a screen's empty, failed and finished states where they matter. Compare the finished build with what they accepted.
- Ask once whether to remember a correction about how the creator likes to work. Taste stays with the product.
- During the conversation, previews let the creator switch between sample people. Real sign-in and account management come at launch, and the switch must be gone before then.
- Keep a one-page overview of how the product is built, for the next developer or agent. Set up a formatter and linter when a project of several files has none.
- Review the code before offering a version of several files. Start from a clean copy, read it as the next developer, rehearse a likely change, plant faults and send bad input. Use a reviewer who didn't write it when helpers are available and other people will rely on the product.
- Save only what a person changed, so an edit from an old screen can't undo someone else's. Mark saved data with its format version.
- Add three-round trials, builds in two more industries and [code reviews with names hidden](https://github.com/moathabuhamad/rageship-evals/blob/main/results/0.23.0.md), including where RageShip did worse and what the test got wrong.
- Write down the project's code conventions once, so every agent follows the same ones.

## 0.22.0

- Show choices when the creator doesn't know what they want. A choice board puts looks, features they may not have thought of and undecided business rules side by side, each with an everyday example. Suggested features stay unbuilt until picked.
- Think like a solution architect before the software architect starts. For anything a team, customers or another business relies on, work out who takes part, what it joins or replaces and what happens when someone leaves, disagrees or is away. The questions name no industry or technology.
- Require a record of who did what wherever a decision could be questioned later.
- Raise assumed business decisions with the creator. An open question that lives only in the notes hasn't been asked.
- Accept sketches, photos, screenshots and recordings. Give “swarm it”, “zerg it”, “mega cook” and “fire yourself” safe meanings.
- Limit parallel work. Start with three workers, expand after a clean batch and ask before a larger or paid run.
- Bring back [behavioral trials](https://github.com/moathabuhamad/rageship-evals) outside the installed skill, with several rounds of feedback in each case. Only first rounds have run so far.

## 0.21.0

- Start with a working part of the idea that the creator can judge. Show it as soon as it’s safe to try, then continue through the full request.
- Choose tools for how people will get and use the product. Start in the requested platform or engine, even when the agent can only check part of the project locally.
- Use the creator’s words, introduce useful terms in context and try one change at a time when the direction is unclear. Keep track of what they liked and what they ruled out.
- Check what existing tools already do before building custom parts. Try a real workflow before recommending automation.
- Keep reversible experiments light. Save decisions and checks when others depend on them, work needs to resume or a mistake could be costly. Check that a fresh session can find the task and repeat the check. Existing project records still work.

## 0.20.0

- Distinguish a change of taste from a misunderstanding or a bug. For serious or recurring bugs, fix the cause and show that the same check fails on the broken version and passes on the repair.
- In maintained projects, link the creator's words to the feature and a check the next session can run. Reuse existing controls and test helpers.
- When the order of actions matters, generate different sequences and check what should stay true after each step. Save a short way to reproduce failures. Measure important interactions against a saved performance budget.
- CI now checks entry point length and playbook routing.

## 0.19.0

- Compare plausible meanings against a real example before choosing what to change. When only the creator can decide, explain the consequence and ask one focused question.
- After two failed fixes, test the assumption they shared before trying again. Protect the last working version and keep a check for the original failure.
- Use a small private trial to settle costly technical choices when the evidence is unclear. Let the creator judge the feel.
- Repeat the highest-risk product check from its saved instructions in a clean environment. Distinguish missing setup, broken checks and product failures.

## 0.18.0

- Compare delivery options against the intended experience, and keep preview limitations visible until the target is checked.
- Put research and failure checks in the entry point. Tie consequential promises to current primary guidance, design decisions and repeatable checks before presenting a working version.
- Treat private saved work as valuable. Check competing changes, restart, failed writes and recovery. Preserve undo and redo when replacement fails.
- Exercise focused keyboard controls and compare edits and insertions on small and large populated projects. Separate observed results from untested conditions.

## 0.17.0

- Interpret rough ideas, taste and corrections throughout delivery. Keep professional interpretations provisional until supported and preserve explicitly chosen constraints.
- Record scoped preferences and outcomes in the product brief. Carry only the relevant IDs and revisions into research, assignments and checks. Reconcile stale work when direction changes.
- Separate technical verification, scenario judgment and creative acceptance. Clarify solo review, release requirements and the small-edit path.
- Update the creator guide, technical reference and diagrams. Include unedited Markdown records from a private cue board example.

## 0.16.0

- Make the skill neutral about stack, platform, host and product type. Remove the named framework, database, engine and hosting routes, with no fallback to replace them.
- Derive technology and delivery from each product's constraints and from current primary sources. Record costly choices as decisions with the candidates compared.
- Add an aspect map. Each consequential aspect gets a folder holding its contract, sourced practices with IDs, a source log and findings.
- Make the project folder the mechanism. `.rageship/` now has a route, `product/`, `aspects/<aspect>/`, `decisions/`, `work/<unit>/` and `state/`. Each aspect and work folder has a `CONTEXT.md` contract with Inputs, Process and Outputs. An agent takes a role by being pointed at a folder, reads in layers and stops, and writes only where the contract says.
- Add held-back scenarios. End-to-end stories are written before building, kept out of every builder's inputs and run against the candidate from outside. The creator hears how many are satisfied.
- Add a status flow in which a builder stops at returned, `OPEN:` markers for unknowns that hold a release, blocked-by on work units, a resume routine that confirms the last kept version still works, and a workspace tidy after release.
- Ship the folder shape as a workspace kit in `assets/workspace/`, replacing the flat templates. The kit is the standard record set: brief, rules, scenarios, aspect folders, decisions, work contracts, checks, risks, test strategy, contract register, environments, release steps, runbook, incident report, README and handoff index. Each is created only when the project reaches it.
- Restructure the skill into three layers: a kernel in `SKILL.md`, phase playbooks in `references/`, and expert playbooks in `references/experts/` that double as worker briefs. Every playbook is linked from the kernel and none links to another.
- Lead the skill description with what a non-technical person would ask for, and write a pointer block into the project's instructions so later sessions find the skill and its route.
- Add verification as a standing expert that owns the test strategy, the definition of done, the checks and the scenarios. Add operations as an expert from the first launch decision and interface whenever people see the product.
- Trace practice IDs to checks the same way as domain rules, with results in `state/checks.md`.
- Replace per-stack defaults with fixed outcomes every build must reach, whatever the technology.
- Put standing experts on every project: security, performance, architecture, low-level design and code quality. Each has a short baseline in the skill and builds its depth through research into a project guide. The security guide must name every attack class that applies to the chosen technology, with a mechanism and a test for each.
- Add a baseline for low-level design and code quality.

## 0.15.0

- Start with the creator’s real workflow. Check consequential assumptions against practitioner examples or applicable sources and preserve uncertainty when evidence is missing.
- Link active domain rules to tests or repeatable checks on the release candidate. Keep skipped and stale results visible.
- Check available tools, guide setup on an empty machine and make project decisions discoverable on resume.
- Separate choosing expertise from delegating work. Add guidance for health checks, alerts, backups and advisories after launch.
- Make the installed skill Markdown only. Remove starter code, configuration samples and the JSON assignment form.

## 0.14.0

Ship a single portable Agent Skill for Codex, Claude Code and other compatible hosts. Remove the separate Claude plugin, marketplace, hooks and bundled reviewer. Project recovery and review guidance live in the skill. The host supplies available agents and enforces permissions.

## 0.13.0

- Start with the creator's industry and real workflow. Save applicable practices, sources and checks in the project before staffing or implementation.
- Adapt the product lead's advice and specialist assignments as the conversation changes. Keep recurring methods in project-specific guides and pass current rules through integration, review and handoff.
- Simplify creator feedback, preserve recoverable previews and change approach after repeated failed fixes.
- Supply new-project setup, starter tests, CI and scanning templates, design defaults, revised release tiers and first-time hosting guidance.
- Add optional Claude session reminders and broaden checks for credential paths and release commands.

## 0.12.0

Removed the standalone site, behavioral trials and custom verification scripts. The portable skill uses the project's own tests and review tools. Preview and handoff instructions no longer require separate evidence files.

## 0.11.0

- Separate preview navigation from design acceptance and publication. Add short routes for review, simple edits and single-session builds.
- Consolidate team and swarm instructions into coordination. Add engineering defaults, risk tiers, concrete deployment procedures and reusable project records.
- Add a local snapshot and check runner, optional artifact digest matching and independent required journey checks. Preview callers using only a record should read `declared_checks_complete`. The stronger `required_evidence_complete` now requires a revision, requirements and local run reports.
- Offer Claude Code hooks and a read-only reviewer alongside the portable skill.
- Add paired behavioral trials, YAML parsing, distribution checks and regression tests.

## 0.10.2

Makes normal project chat the default usage path and documents explicit invocation as a fallback. Adds one technical architecture guide outside the installed skill.

## 0.10.1

Trims the installed skill to instructions, references, reusable templates, and checkers. Removes standalone examples and outdated evaluation notes, and keeps validation tests outside the installed skill.

## 0.10.0

Researches where to split a cross-cutting request before assigning specialists. Each specialist still researches the practices for their own block. Adds a creator advice guide for raising concrete, consequential gotchas without pushing a design preference or turning previews into interviews, plus a host-aware chooser that separates trying an option from keeping it.

## 0.9.0

Adds domain-aware planning and specialist coordination. One coordinator keeps the creator’s intent, decides whether work needs splitting, resolves specialist research against shared rules, tracks interfaces and progress, and verifies one integrated result. Creators can ask for more detail without changing the quality gates.

## 0.8.0

Makes creator control an explicit part of the workflow: preserve the creator's requested scope and unchanged decisions, show comparable private revisions, recover or undo targeted edits, and separate design acceptance from approval to ship the exact build to the exact destination. Introduces the RageShip preview-ship mark, updated README, and deployable static landing page.

## 0.7.0

Adds domain-specific research briefs for substantive changes. The coordinator routes by product domain and stack, gives each specialist the relevant versioned rules, and ties review and handoff to checks on the actual candidate.

## 0.6.1

First public preview. Packages the 0.6.0 skill with project-scoped installation instructions, a synthetic example, local validation of both evidence checkers, and contributor and security guidance. This release adds no claim about agent behavior, security outcomes, or time saved.

## 0.6.0

Added portable project memory, defensive review, performance budgets, and professional team handoff with requirements, architectural decisions, and revision-bound evidence.
