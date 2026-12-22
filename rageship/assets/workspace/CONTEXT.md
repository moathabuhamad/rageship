# Project route

Keep only routes that exist. Use exact relative paths. Keep current status in its own record. Stay under 80 lines.

- What the product is and who uses it
- Current work, environment limits and open decisions in `state/now.md`

| To do this | Open | Then read |
| --- | --- | --- |
| Understand the product or a rule | `product/` | `brief.md`, then the rules you need in `domain.md` |
| Find a familiar feature and its check | `product/` | Feature map in `brief.md` or the index it points to |
| Build or review one aspect | `aspects/<aspect>/` | its `CONTEXT.md`, then only what its Inputs name |
| Change the code or see how it fits together | `aspects/architecture/` | `overview.md` |
| See why something was chosen | `decisions/` | the decision the aspect map points to |
| Pick up or integrate an assignment | `work/<unit>/` | its `CONTEXT.md`, then the report if returned |
| Judge a candidate as a user would (verification only) | `scenarios/` | its `CONTEXT.md`, then `scenarios.md` |
| Resume, try or restore a version | `state/` | `now.md`, then applicable results in `checks.md` for verification |
| See what could go wrong or was left undone | `state/` | `risks.md` |
| Run, release or recover the live product | `aspects/operations/` | its `CONTEXT.md`, then `release.md` or `runbook.md` |

Point directly to active contracts and unresolved `OPEN:` decisions. Omit unused rows.
