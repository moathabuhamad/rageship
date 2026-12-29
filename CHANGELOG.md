# Changelog

## 0.24.0

- Replace 21 playbooks and a kit of note templates with one page and ten playbooks. The whole skill drops from about 21,900 words to about 8,900. A first version usually needs only the page, which is about 2,900, and the screen check.
- Start from what a good agent does when it's asked to bring in the best practices, then add only what practice builds showed it tends to miss.
- This is still a working version. The [published test](evals/results/0.24.0.md) used an earlier copy, commit `cf0600b`. The design step, the rival, the three helpers and the screen check came after it, and no sealed test covers them yet.
- Show a sketch the creator can open within two or three minutes, with the one guess they should correct. Say when the main job works so they can try it early.
- Design the product before building it, the way a software team would. Compare the simplest stack that could do the job with the strongest other one, name the parts and what each one owns, and settle what the product keeps and what later changes must never touch. The design is half a page in the project's notes.
- Tell the creator how it's built in three plain lines. They say what it's made with and why, which choice would be hardest to change and what would mean they've outgrown it. The engineer's word comes once in brackets.
- Stop telling the agent how the product should look. In a [blind comparison](evals/results/0.24.0-practice.md#looks-by-eye) the owner preferred the plain builds. Colors, lettering and gaps now sit in one file so the look can change later.
- Give one helper nothing but the creator's message and ten minutes to build the whole product too. Later a second helper, who saw neither one built, does the job in both without knowing which is which. The agent matches or beats whatever the other version does better. This writes about twice as many tokens as asking without RageShip.
- Check from three sides at once to save time. While one helper compares, another tries to break the product and a third writes the tests, then breaks ten copies of the code to see whether the tests notice. Splitting the building of one small product between helpers took longer and used more tokens, so the skill no longer does that.
- Run a [check in the browser](rageship/references/screens.md) on every main screen, at phone and laptop size. It finds cut-off words, faint text, a button alone on a second line and other things that are easy to miss in a picture.
- Show a feature as the same screen without it and with it, and let the creator switch between choices in place.
- When someone wants their own version of a professional program, such as “Create an AutoCAD clone”, learn the trade first. Find out how the work is done, what open products of that kind get right and which technology holds up on the hardest part, with helpers where the searching is long. Then build one whole job, compare its files with outside tools and have a fresh helper try it as someone switching from the named product.
- Stop each trouble the creator named instead of only warning about it. A typing slip, an empty box or a setting nobody checked can't let it through either. When something it depends on is missing or unlikely, the product takes the safe side and says what would settle it.
- Cut presses and typing in the busiest job. Check single items only where a mistake can't be taken back.
- Learn the trade before designing. Draft the work people repeat, treat the odd cases of that trade as normal and show everything still owed in one place. An offer, a bill or a sheet on the wall carries everything the best in that trade put on theirs.
- Show what a choice will do before it's saved, such as when an order will be ready and who it makes late. A new entry goes in the best place, not at the back of the list.
- Start a figure the creator would have to look up at the usual one in their trade, marked as a guess until they confirm it.
- Keep made-up entries and real ones apart. A pasted list or a saved copy always goes into the creator's own, each pasted line shows how it was read, and anyone typing into the made-up ones is told those won't be kept.
- Leave every product decision to the creator. If they want a login page, it's in the first version and works for real. Health, children's and money records are theirs to keep. Only a part that takes card numbers itself or could injure someone is held back until someone qualified has checked it.
- Run on the devices people named from the first day, with their own information. Earlier versions kept that for launch.
- Follow a change through. What was worked out from it updates, and a yes that relied on it is asked again. An agreed price stays.
- Question slips as they happen, check a typed answer as strictly as a picked one and never cut or guess in silence. Mark what came from an old list as unchecked until someone confirms it.
- Write the least code that does the whole job, in small files that a formatter keeps readable. Aim for about 2,000 lines in a first version and offer what was left out in the reply. Tests press the real screens.
- Make the product readable and usable for everyone who needs it.
- Keep a copy before any change to an existing product. A question or a look changes nothing.
- Leave a README and one short notes file. Projects that already have more records under `.rageship/` keep using them.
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
