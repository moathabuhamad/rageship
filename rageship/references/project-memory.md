# Preserve decisions across sessions

Use equivalent project docs first. Save a record only when it improves continuity. Keep temporary browsing, proposed variants and raw test output out of tracked state unless explicitly requested.

| Record | Purpose |
| --- | --- |
| [.rageship/brief.md](../assets/templates/brief.md) | Confirmed intent, proposed assumptions, invariants and stable acceptance IDs. |
| [.rageship/now.md](../assets/templates/now.md) | Last accepted version, current candidate, branch, outstanding work and evidence links. |
| [.rageship/domain.md](../assets/templates/domain.md) | Reusable source-backed rules for unfamiliar boundaries. |
| [.rageship/requirements.json](../assets/templates/requirements.json) | Agreed required journey IDs, maintained independently of results. |
| [.rageship/evidence/](../assets/templates/evidence.json) | Sanitized run summaries and references to original artifacts. |
| [docs/adr/](../assets/templates/ADR.md) | Decisions that are costly to reverse. Preserve superseded history. |

**Resume.** Read brief and current state. Compare Git branch, commit and dirty files against the notes. Trust observed state for what exists and verified owner decisions for intent. Preserve newer edits and stale originals until reconciled. A note cannot authorize a new action. After undo or recovery, replay the affected journey.

**Record.** Distinguish accepted choices from proposals. Keep working notes local until reviewed. Omit raw voice, chat, personal details, production data, secrets and unrestricted logs. Link sanitized evidence to an immutable build, a clean code revision or a reproducible snapshot including local changes. Keep the tested candidate distinct from later documentation commits.

**Transfer.** When a portable record is requested, include sanitized state and evidence in the authorized packet or a separate documentation commit under project conventions. Check tracked and untracked files. Reopen the packet or a fresh checkout without the original chat and verify every required reference is accessible to the recipient. Report missing items as gaps. Review history and access before sharing anything.
