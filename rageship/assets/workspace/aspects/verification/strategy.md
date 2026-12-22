# Test strategy

Kept by the verification expert. For shared or consequential work, agree on the checks before implementation. What is checked on this product, at which level, with what and when. Levels and tools come from research on the chosen technology, logged in `sources.md`.

| Level | What it covers here | Tool | Who writes it | When it runs | Where |
| --- | --- | --- | --- | --- | --- |
| | | | | | |

- Most damaging ordinary failure for each consequential promise, how to provoke it and the recovery the user should see
- Where to find the highest-risk check, its setup and cleanup instructions, and how to tell it catches a wrong result
- Where order matters, properties across actions, independent expectation, coverage limits and how to replay a failing sequence
- Existing helpers and measurements to reuse, affected performance budgets and any manual steps
- How data is kept apart between runs
- How time, concurrency and outside services are controlled in a check
- What is checked by hand, and why
- Which observable outcomes must be preserved and which preferences need creator feedback
- How judging cases stay outside builder inputs and whether independent review is available
- What is not checked, with the row in `../../state/risks.md` that records it

## Done

Delegated builders stop at returned. Verify in a separate pass. Check live requirements separately before release.

| Applies to | Line | Confirmed by |
| --- | --- | --- |
| Every unit | Each observable change and preserved behavior in the contract can be seen working on the candidate | Verification |
| Every unit | Each rule and practice ID it touches has a check that fails on wrong behavior and passes on the candidate | Verification |
| Every unit | Applicable formatting, lint, build and project checks are clean | The unit's report |
| Versions of several files | The code was reviewed as a whole, by someone who didn't write it where possible. Deliberate faults were caught | Reviewer, or disclosed self-review |
| Every unit | No secret, private record or unused dependency was added | Security |
| Exposure 2 | Independent review when available, otherwise disclosed self-review where policy permits | Coordinator |
| Exposure 3 live use | Independent review and qualified human sign-off for the affected boundary | Reviewer and qualified human |
| Exposure 2 and 3 | The records it affects are current: guides, decisions, risks, README | Coordinator |
