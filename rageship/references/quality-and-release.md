# Define done by exposure

Classify the actual behavior, users and data. Apply the highest relevant tier to the affected operation. Respect stricter project or industry requirements. These are engineering defaults, not legal determinations.

| Exposure | What to finish | Before live use |
| --- | --- | --- |
| 1 · Local toy or static content without sensitive data, tracking or accounts | Open the result, exercise the requested path and undo. Inspect the exact files to share. | Check rights, outbound links and the artifact for secrets. Identify the previous build or removal path. A solo builder can finish. |
| 2 · Ordinary shared product, managed sign-in with basic contact data, or provider-hosted checkout with no direct card handling | Run build, regression and journey checks. Include failure, retry, access isolation and any hosted provider's test flow. Check dependencies, data minimization, secrets, workload and recovery. | Rehearse on an isolated equivalent. Verify configuration, health signals, rollback and data restore as applicable. Resolve serious findings. Use a separate reviewer when available. A solo builder can finish under project policy. |
| 3 · Direct card handling, sensitive health or financial records, decisions affecting safety or financial rights, children's data, privileged control over others' private data or irreversible high-impact actions | Build a usable sandbox version. Test denial, replay, failure and recovery with synthetic data. Keep the affected live operation disabled. | Meet tier 2 plus [independent review](security-review.md) and qualified human sign-off on the specific high-risk boundary. Prepare the decision and checks for that reviewer. |

Hosting a payment page elsewhere does not remove other risks. Reassess when the business model, users or data change. Keep safe features working. Give the creator a concrete way to try the product while a live operation is held.

## Check the rule and the software separately

Before release, review the active rules in the current [domain brief](domain-research.md) that apply to this build. Use existing project records. For a small edit without a brief, check the requested behavior directly.

1. **Check the basis.** Revisit changed assumptions, expired guidance and exceptions with the appropriate source or practitioner. Passing tests cannot establish the business rule. Keep consequential unresolved behavior out of live use.
2. **Trace the behavior.** Include the rule ID in new test names. For an existing test, link its exact location and name from the rule. For a manual check, record the starting state, action and expected result. Check that the assertion would catch the relevant mistake.
3. **Run on the actual candidate.** In the brief or existing results, pair each ID with the candidate revision, check and observed outcome. Use passed, failed or unchecked. Treat skipped, stale, absent and simulated-only coverage of a live operation as unchecked. Recheck affected rules after a change. Never turn a green build or matching ID into a pass.
4. **Act on gaps.** Fix failures and rerun. Hold a release with a failed or unchecked required check. If the affected operation can be safely isolated, verify the remaining candidate and disclose its limits before seeking approval. Give the creator the practical effect, with technical details available on request.

For example, the teacher confirms one of six wheels is for demonstrations. D1 allows five students. With four reservations, submit two more at once. Check that exactly one succeeds, the other sees a full class and the saved count is five after reload.

## Release sequence

1. Recheck changing industry and platform rules, affected tests and the release contents. Confirm recovery, effective permissions, auto-deploy settings, destination and visibility. Resolve failures and rerun before relying on a check.
2. Tie a recognizable preview name to the exact artifact or commit internally. Ask for explicit approval if absent. “Publish the Saturday page you just tried to your public workshop site? Anyone with the link will be able to book.” Include costs, data effects and important limitations. Reconfirm if build, destination, audience or impact changes.
3. Deploy through the approved path. Compare the platform's recorded version to the candidate. Verify access and the primary journey with safe data. Check health and performance.
4. On uncertain outcome, inspect provider state before retrying. Stop on failure or unexpected exposure. Use an authorized recovery procedure, handling data separately. Record what went live, whether it works and any residual impact.
5. After a successful release, establish [upkeep](upkeep.md) appropriate to the product.
