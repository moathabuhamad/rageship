# Project route

Read this first. It routes and stores nothing else. Keep it under 80 lines.

- The product in three lines: what it is, who it is for, what stage it has reached
- Current state and environment limits in `state/now.md` when present

| To do this | Open | Then read |
| --- | --- | --- |
| Understand the product or a rule | `product/` | `brief.md`, then the rules you need in `domain.md` |
| Find a familiar feature and its check | `product/` | Feature map in `brief.md` or the index it points to |
| Build or review one aspect | `aspects/<aspect>/` | its `CONTEXT.md`, then only what its Inputs name |
| See why something was chosen | `decisions/` | the decision the aspect map points to |
| Pick up, check or integrate a piece of work | `work/<unit>/` | its `CONTEXT.md` and `output/report.md` |
| Judge a candidate as a user would (verification only) | `scenarios/` | its `CONTEXT.md`, then `scenarios.md` |
| Resume, try or restore a version | `state/` | `now.md`, then applicable results in `checks.md` for verification |
| See what could go wrong or was left undone | `state/` | `risks.md` |
| Run, release or recover the live product | `aspects/operations/` | its `CONTEXT.md`, then `release.md` or `runbook.md` |

- Aspects on the map, standing ones first
- Work units not yet integrated, each marked ready or blocked
- Open questions: count of `OPEN:` markers and where the important ones are
