# Changelog

## 0.24.0

- Solve the trouble that made the creator ask in the first version. If something keeps getting forgotten, remind them where they already look, such as an alarm in their calendar.
- Work on the devices people named. When others only need to know the result, have a message ready to send them. When people have to look things up or change them on both a phone and a laptop, prepare the same product for an account the creator probably owns already, with one page that covers each step. Moving there is their decision.
- Let the creator start with their own information the same day, privately on one computer, when a mistake couldn't hurt anyone before it was noticed. Earlier versions kept other people's details out until launch. Health details, card numbers and passwords still wait.
- Read the request closely. What the creator wants to know at a glance, each difference they mention and what they say about the people using it all shape the product.
- Build smaller. Each screen, action and setting points to the step of the job that needs it, and the rest waits as an offer in the reply. Keep one form for adding and correcting, and one undo for everything.
- Finish the whole job, then use the product on an ordinary bad day. Look someone up by part of a name, mark the wrong thing done, correct a price later and get interrupted halfway through a form.
- Put each business rule in one place that gets the facts it needs. Give every change one way in, where the shared safeguards live. Refuse a save from an old screen when someone has changed the record since, and keep what was typed.
- Replay the trouble that made the creator ask, with their own people and places, then two other ways it could happen again.
- Settle what each action does on a bad day in one table that also runs as a test. This replaces the long sweep. Test a shared safeguard once instead of once for each action.
- Review the code in one pass. Shrink it, try every action on its screen, spoil a save, plant six faults and start once from a clean copy.
- Reply in about 300 words. Say how the product stops the trouble they described, what to do next, what it can't do and what would lose their information. Ask one question at the end.
- Show the choices page when the creator is unsure or the look is the point. Otherwise suggest a feature or two in the reply.
- Leave a README for the next developer and one short notes file. Open a playbook only at the step that needs it.
- Leave the login page to the creator. If they want one, it's in the first version and works for real. Earlier versions kept it for launch.
- Look at the trade before designing, starting with the forms its people use and what their customers complain about. When a website refuses to open, try four other honest ways to get the answer and say what stays unconfirmed.
- Correct the published 0.23.0 comparison and add a [stricter trial](evals/protocol.md) with its bar set in advance.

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
- Add three-round trials, builds in two more industries and [code reviews with names hidden](evals/results/0.23.0.md), including where RageShip did worse and what the test got wrong.
- Write down the project's code conventions once, so every agent follows the same ones.

## 0.22.0

- Show choices when the creator doesn't know what they want. A choice board puts looks, features they may not have thought of and undecided business rules side by side, each with an everyday example. Suggested features stay unbuilt until picked.
- Think like a solution architect before the software architect starts. For anything a team, customers or another business relies on, work out who takes part, what it joins or replaces and what happens when someone leaves, disagrees or is away. The questions name no industry or technology.
- Require a record of who did what wherever a decision could be questioned later.
- Raise assumed business decisions with the creator. An open question that lives only in the notes hasn't been asked.
- Accept sketches, photos, screenshots and recordings. Give “swarm it”, “zerg it”, “mega cook” and “fire yourself” safe meanings.
- Limit parallel work. Start with three workers, expand after a clean batch and ask before a larger or paid run.
- Bring back [behavioral trials](evals/README.md) outside the installed skill, with several rounds of feedback in each case. Only first rounds have run so far.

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
