# Aspect: name

The contract for whoever builds or reviews this aspect. Check the evidence and flag missing expertise. Keep it under 80 lines.

- Outcome this aspect protects and its exposure
- Standing or product aspect, and the domain rule IDs that raise it
- Technology chosen for it, with version

## Inputs

Name the candidate or working files separately from references. Use exact relative paths and omit unused rows.

| Source | Location | Scope | Why |
| --- | --- | --- | --- |
| Product direction | `../../product/brief.md` | revision, applicable outcome and preference IDs, preservation constraints | What must change and stay |
| Domain rules | `../../product/domain.md` | applicable IDs and revision | What must be true |
| Practices | `guide.md` | all | How it is done in this project |
| Decisions | `../../decisions/NNN-title.md` | whole file | What was chosen and given up |
| Open findings | `findings.md` | open rows | What is known to be wrong |
| Neighbor aspect | `../<aspect>/guide.md` | practice IDs at the seam | Where the two meet |

## Process

1. Steps to build within this aspect.
2. What triggers a fresh lookup.
3. On conflict, pause the affected part. Report the ID, evidence, user impact and a distinguishing check to the coordinator.

## Outputs

| Artifact | Location | Format |
| --- | --- | --- |
| Practices | `guide.md` | One section per practice ID |
| What was read | `sources.md` | One row per source |
| Findings | `findings.md` | One row per finding |
| Records only this expert keeps | Named files in this folder | As the workspace kit gives them |
| Results of a piece of work | `../../work/<unit>/output/report.md` | Results by ID |

## Check

Who checks the safeguard, how to exercise it and what observable result allows dependent work to continue.
