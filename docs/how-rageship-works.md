# How RageShip works

RageShip is a project-scoped skill for a coding agent, not a separate app or an orchestration service. It turns normal prompts into a repeatable workflow: understand the requested outcome, build a private revision, let the creator try it, verify what actually changed, and preserve a path to handoff. The creator owns taste, scope and release; the coding host owns permissions and execution.

## 1. Entry point and responsibilities

```mermaid
flowchart TD
    Creator["Creator: normal chat or a submitted voice turn"] --> Host["Coding host: discover the installed skill"]
    Host --> Entry["SKILL.md: route to relevant playbooks"]
    Entry --> Coord["Coordinator: brief, plan, integration and creator updates"]
    Memory["Project repo: Git, brief, ADRs and review evidence"] <--> Coord
    Coord -->|Small reversible edit| Single["One builder and a focused check"]
    Coord -->|Independent work with enforced limits| Team["Scoped specialists and independent review as needed"]
    Single --> Candidate["One integrated private candidate"]
    Team --> Candidate
    Candidate -->|Try, compare, keep, undo or revise| Creator
    Candidate --> Gates["Revision-bound checks and separate release approval"]
```

Install once for the project, open it in your host, and ask as you normally would. Codex and Claude Code can select skills automatically, but matching depends on the host and prompt. To make RageShip a standing choice in one project, use the [project-scoped setup prompt](../README.md#install) to add a short instruction to the host’s project instructions. If the host still misses it, use `$rageship` in Codex or `/rageship` in Claude Code. The [entry point](../rageship/SKILL.md) loads the relevant references; there are no separate commands for research, design, security or handoff. Voice input is a host capability: use only explicitly submitted turns, not ambient audio, viewer chat or canceled recordings. Typed prompts use the same flow.

## 2. Coordinate when work crosses boundaries

1. **Capture intent.** Record the outcome, audience, current preview, what must change, what must stay, and a journey someone can replay. Use a reversible assumption for low-risk gaps. Ask one plain-language question only when the creator owns a consequential decision.
2. **Choose the scope of work.** For a review or a trial, preserve project files. For a small edit, make the change and check it directly. For new products and changes to access, storage or capacity, start with the [engineering defaults](../rageship/references/engineering.md). Inspect the actual system and research unfamiliar boundaries. Group work by ownership, invariants and interfaces, not by framework or a fixed team roster. Reuse applicable checked guidance for small edits; do not spin up workers or refresh unrelated research.
3. **Research each block.** For parallel work, give each worker its owned area, baseline revision, interface contract, applicable source-backed rules, testable output and limits. Specialists research uncertain details; the coordinator vets the sources and reconciles conflicts. Unrelated or superseded rules do not travel with the task.
4. **Integrate and replay.** One coordinator reconciles worker outputs, rejects stale handbacks and tests the combined candidate through the real entry point. Keep concurrent work bounded and isolated; when the host cannot enforce that, do the work sequentially. Use the [release tiers](../rageship/references/quality-and-release.md) to choose the required checks and reviewers.

| Product | Possible split | What the creator tries |
| --- | --- | --- |
| Game | Physics, animation and audio share movement and contact events. | Drive the same route in each private build. |
| ERP | Procurement, authorization and finance agree approval and posting rules. | Try a purchase with synthetic data, including a denied approval and a retry. |
| Learning platform | Course UX, assessment and accessibility share learner-progress rules. | Resume an interrupted lesson and check what counts as completion. |
| SaaS | Onboarding, membership and billing share workspace and entitlement boundaries. | Try both onboarding flows with test accounts and mock payment. |

These are routing examples, not built-in modules or claims of live testing in those products. See [coordination](../rageship/references/coordination.md), [domain research](../rageship/references/domain-research.md) and [the task record](../rageship/assets/templates/task.json).

## 3. Preview, keep and publish are different actions

```mermaid
flowchart TD
    Draft["Draft change"] --> Preview["Private preview for an exact revision"]
    Preview -->|Try A or B| Preview
    Preview -->|Explicit Keep| Kept["Accepted design; still private"]
    Preview -->|Mix or request an edit| Draft
    Preview -->|Dismiss| Original["Last accepted design remains"]
    Kept -->|Required checks pass| Ready["Release candidate for an exact revision"]
    Ready -->|Owner approves exact revision and target| Deploy["Authorized release through the host"]
    Deploy -->|Platform confirms outcome| Published["Published"]
```

Use the interaction the project and host already support: a playable scene, product preview, choice buttons, or labeled text and voice. Browsing or dismissing a preview is not acceptance. Keep the requested version intact when proposing an alternative; a mix creates a different revision. Mention a gotcha only when there is a concrete consequence the creator can judge. A checked design is not permission to publish.

Tie feedback and verification to the exact candidate revision. Re-run the affected journey and meaningful failure paths; say what actually ran, what was mocked and what remains unchecked. Set performance budgets against comparable workloads, use independent defensive review where warranted, and require deployment and rollback evidence at release. The optional runner fingerprints source files and runs explicit checks. The record checkers compare scoped declarations and local artifact hashes. A trusted operator still needs to assess coverage and authenticity. See [creator advice](../rageship/references/creator-advice.md), [review controls](../rageship/references/review-gallery.md), [evidence](../rageship/references/preview-evidence.md) and [release](../rageship/references/quality-and-release.md).

## 4. The repository is the handoff

| Record | Purpose |
| --- | --- |
| `.rageship/brief.md` and `.rageship/now.md` | Confirmed intent, acceptance criteria, current candidate, last accepted revision and next step. |
| `.rageship/domain.md` | Applicable rules, source and version, date checked, and open questions. |
| `docs/adr/` | Material architecture decisions, alternatives, consequences and when to revisit them. |
| `.rageship/evidence/` | Sanitized references to tests and metrics for the exact revision. |
| `docs/HANDOFF.md` | Entry point for setup, CI, deployment, rollback, observability and ownership. |

Use equivalent docs already in the project instead of adding duplicate files. A fresh reviewer should be able to set up the project, replay the main journey and make a small change without the original chat. Do not retain raw voice/chat, secret values or live customer data. A note or a saved decision cannot authorize a new release. See [project memory](../rageship/references/project-memory.md) and [team handoff](../rageship/references/team-handoff.md).

A private working note can be untracked. Before claiming a portable handoff, check that the receiving team can actually access the sanitized records from a clean checkout or the reviewed packet. Record the tested code revision separately from later documentation updates.

## Deployment and enforcement

Use the [target-specific deployment instructions](../rageship/references/deploy.md) after the owner has approved the exact release. The [optional Claude plugin](claude-code.md) adds host hooks and a separate read-only reviewer. The [evaluation suite](../evals/README.md) measures local behavior. [Design sources](sources.md) live outside the installed skill.

## What the skill cannot guarantee

The host, not Markdown, enforces sandbox permissions, identity, network access, worker isolation and spending limits. A skill install does not provide a microphone, build server, preview surface or hosting service. Discovery is not guaranteed on every turn, and missing checks must be reported rather than inferred as passing. Keep the preview private and hand off unsupported production actions to an authorized operator.
