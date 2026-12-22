# Work unit NNN: outcome in a few words

One assignment, usable without chat history. Keep it under 80 lines.

- Owner and base revision
- Status: planned, ready, in progress, returned, checked, integrated or retired. The builder stops at returned
- Blocked by: unit numbers or open questions that must close first
- Outcome the creator will see, and what must stay unchanged
- Observable success criteria and what needs creator judgment
- Out of scope: what this unit must not attempt
- May run without questions: yes or no. If no, what it waits for

## Inputs

Name the current files to change separately from the reference material. Replace placeholders and omit unused rows.

| Source | Location | Scope | Why |
| --- | --- | --- | --- |
| Product direction | `../../product/brief.md` | revision, applicable outcome and preference IDs, preservation constraints | What must change and stay |
| Domain rules | `../../product/domain.md` | rule IDs and revision | What must be true |
| Aspect contract and guide | `../../aspects/<aspect>/` | practice IDs | How to do it here |
| Decisions | `../../decisions/NNN-title.md` | whole file | What is already settled |
| Earlier work | `../<unit>/output/report.md` | named section | What this builds on |

Never list `../../scenarios/` here. Exclude case details and judging notes from all inputs.

## Process

1. Steps in order.
2. Paths in the product this unit owns, and what it must not touch.
3. Permitted tools and data. No credentials, publishing or further delegation.
4. Stop conditions. Pause affected work on stale inputs or a conflicting interpretation. Report evidence and impact to the coordinator.

## Outputs

| Artifact | Location | Format |
| --- | --- | --- |
| The change | Owned paths, on an isolated copy or branch | Code and tests named with rule and practice IDs |
| Report | `output/report.md` | Results by ID, gaps and challenges |

## Check

Name the replay or command, expected effect and verifier. The coordinator checks the returned revision before dependent work proceeds.
