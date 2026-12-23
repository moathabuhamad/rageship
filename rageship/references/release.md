# Release by exposure

Classify the actual behavior, users and data. Apply the highest relevant tier to the affected operation. Respect stricter project or industry requirements. These are engineering defaults, not legal determinations.

**Private first use isn't a release.** That means one owner, one computer and nothing another device can reach. The practice playbook says what it needs. Classify again before it goes online, reaches a second device or sends anything. Until then, hold only the parts the practice playbook says to keep as practice.

| Exposure | What to finish | Before live use |
| --- | --- | --- |
| 1 · Local toy or static content without sensitive data, tracking or accounts | Open the result, exercise the requested path and undo. Inspect the exact files to share. | Check rights, outbound links and the artifact for secrets. Identify the previous build or removal path. A solo builder can finish. |
| 2 · Ordinary shared product, managed sign-in with basic contact data, everyday requests approved inside a team when the product itself moves no money, or provider-hosted checkout with no direct card handling | Run build, regression and journey checks. Include failure, retry, access isolation and any hosted provider's test flow. Check dependencies, data minimization, secrets, workload and recovery. | Rehearse on an isolated equivalent. Verify configuration, health signals, rollback and data restore as applicable. Resolve serious findings. Use a separate reviewer when available. A solo builder can finish under project policy. |
| 3 · Direct card handling, sensitive health or financial records, decisions affecting safety or financial rights, children's data, privileged control over others' private data or irreversible high-impact actions | Build a usable sandbox version. Test denial, replay, failure and recovery with synthetic data. Keep the affected live operation disabled. | Meet tier 2 plus independent review (security playbook) and qualified human sign-off on the specific high-risk boundary. Prepare the decision and checks for that reviewer. |

Hosting a payment page elsewhere does not remove other risks. Reassess when the business model, users or data change. Keep safe features working. Give the creator a concrete way to try the product while a live operation is held.

## Before asking to release

Trace required outcomes, preserved behavior, rules and practices to candidate checks. Show the exact version for any unresolved creative decision that affects release. A technical pass cannot settle taste. Optional ideas outside the agreed scope never become release gates. When held-back scenarios exist, every required one must be satisfied before a tier 2 or tier 3 release. Raise every open business decision with the creator before asking to release. Hold the release while a required check is failed or unchecked, or while a question it depends on is still open in the notes.

Review recorded risks, including `.rageship/state/risks.md` when present. With the release question, tell the creator each open risk or deferred item that could affect the people using the product, in plain words. A risk they accept is recorded with the date.

## Release sequence

1. Replace preview stand-ins the live product relies on, such as the sample-person switch, simulated messages and made-up data. Confirm the switch cannot be reached. Carry over what the creator already entered and check it arrived. Repeat the access checks the way people will really get in.
2. Recheck changing industry and platform rules, affected tests and the release contents. Confirm recovery, effective permissions, auto-deploy settings, destination and visibility. Resolve failures and rerun before relying on a check.
3. Tie a recognizable preview name to the exact artifact or commit internally. Ask for explicit approval if absent. “Publish the Saturday page you just tried to your public workshop site? Anyone with the link will be able to book.” Include costs, data effects and important limitations. Reconfirm if build, destination, audience or impact changes.
4. Deploy through the approved path. Compare the platform's recorded version to the candidate. Verify access and the primary journey with safe data. Check health and performance.
5. On uncertain outcome, inspect provider state before retrying. Stop on failure or unexpected exposure. Use an authorized recovery procedure, handling data separately. Record what went live, whether it works and any residual impact.
6. After a successful release, establish upkeep (operations playbook) appropriate to the product.
