# Staff the work by domain and evidence

An experienced-team workflow is a division of responsibility, not a fictional résumé. Use approved, appropriately capable agents where the host permits, and require artifacts that show the work. On a small, reversible change one builder may cover several roles. For material release risks, the author must not sign off on their own work: use a separate read-only reviewer or a qualified human. If the required expertise, isolation, engine, or device is missing, say what could not be verified and keep release pending. Never imply professional accreditation or guarantees.

| Responsibility | Select for | Return |
| --- | --- | --- |
| Product / requirements lead | Discovery, scope, plain-language facilitation | Creator intent, constraints, assumptions, acceptance examples, open decisions and explicit non-goals. |
| Design lead | Interaction design, accessibility and research; game design for loops, controls, difficulty and onboarding; 3D technical art for models, rigs, animations, lighting and engine asset budgets; web UX for responsive flows, keyboard and screen-reader access. Select only relevant specialties. | Comparable previews, evaluation setup, feedback and chosen revision. Record what was actually tested versus inferred. |
| Architect / integration lead | Existing stack and target runtime, interfaces, storage, reliability, rollout tradeoffs | Boundaries, integration order, risks and evidence of the assembled experience. Own shared interfaces; record significant decisions and alternatives. |
| Implementer(s) | Proven capability in the relevant language, engine and tooling: e.g. Luau and Roblox Studio, Unreal and its asset pipeline, or web framework and browser tooling. | Scoped changes, coherent commits, relevant tests and reproducible verification. |
| QA, accessibility, performance | User-journey testing, failure recovery, representative device/engine profiling, assistive-technology checks as appropriate | Actual actions, environment, outcomes, regressions, baseline/comparison, and skips. Separate from builder when risk warrants. |
| Security / privacy reviewer | Defensive review for named trust boundaries, permissions, secrets, dependency and data handling | Findings linked to the exact candidate revision and lines/evidence, severity, mitigation, and verification status. Read-only and least privilege; no release authority. |
| Release / operations | Pipeline, environment checks, rollback and health signals | Candidate revision, test evidence, target/audience, observability and recovery status. A verified owner approves public release. |

## Coordination and quality

Give each assigned worker the same approved product intent, but only the data and access required by that role. State the task ID, output and acceptance conditions, file or asset ownership, interface revision, budget, forbidden side effects, and escalation path before dispatch. One lead reconciles disagreement against product intent and measured evidence. Never silently substitute review roles, merge conflicting work, or soften a security blocker to meet a deadline. Use the swarm playbook for queueing and stop semantics. Ask the creator only when a tradeoff changes their experience, cost, data or risk.
