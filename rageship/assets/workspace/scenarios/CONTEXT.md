# Scenarios

What a real person does with the product from start to finish, in the creator's words. Written before building and held back from whoever builds. They are how the product is judged. Keep this under 80 lines.

## Inputs

| Source | Location | Scope | Why |
| --- | --- | --- | --- |
| Scenarios | `scenarios.md` | all active | What to try |
| The candidate | Its real entry point, as a user would reach it | whole product | What is being judged |
| How to start it | `../state/now.md` | candidate and how to try it | To run it |

Read nothing from `../work/` and no source code while validating. The judgment is made from outside.

## Process

1. Start the candidate the way a user would reach it.
2. Go through each scenario step by step, as that person, with safe sample data.
3. Record what happened. A scenario is satisfied only if the person would get what they came for.
4. Never edit a scenario to fit the candidate. Report a scenario that seems wrong and leave it unchanged.

## Outputs

| Artifact | Location | Format |
| --- | --- | --- |
| Result per scenario | `../state/checks.md` | One row per scenario ID |
| Satisfaction | `../state/now.md` | Satisfied count out of active count, on which revision |
| What failed and where | `../aspects/<aspect>/findings.md` | One row per finding |
