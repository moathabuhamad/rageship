# Define done by exposure

Classify the actual change and audience, including any external service it touches. Use the highest applicable tier. A material risk can expose or lose data, spend money, change access, harm users or make recovery difficult. Follow stricter project requirements.

| Tier | Finish in a solo session | Before publishing |
| --- | --- | --- |
| 1 · Local toy or static content with no accounts, tracking or sensitive data | Build or open locally, exercise the requested path and undo, check the exact files to share. | Check rights, outbound links and the artifact for secrets. Identify the previous build or removal path. Builder checks suffice. |
| 2 · Real users or a shared service without sensitive operations | Apply relevant [engineering defaults](engineering.md). Run build, regression and journey tests including failure and retry. Check dependencies, access boundaries, workload budget and recovery. | Rehearse on an isolated equivalent, check health signals, rollback and data restore if stateful. Resolve serious findings. Use a separate reviewer when available. A solo builder can finish with recorded checks under project policy. |
| 3 · Real money, personal data, privileged access, children or irreversible operations | Deliver a usable synthetic or sandbox version. Test denial, replay, failure and recovery. Keep the affected live operation disabled. | Meet tier 2 plus [independent review](security-review.md) and qualified human sign-off on the affected high-risk boundary before live use. An automated reviewer alone cannot supply this. |

When a check fails, reproduce the failure, fix it, rerun it and exercise the integrated path again. If blocked by a missing service, prepare fixtures, an isolated substitute and a runnable check for the real boundary. Keep safe functionality working. Explain the remaining decision in terms the creator can judge. For example, “You can try the cart now. Payments are in test mode. I prepared the refund and duplicate-order checks for the payment reviewer.” Avoid assigning routine engineering diagnosis to the creator.

## Release sequence

1. Inspect the candidate, effective permissions, target, audience and automatic deployment behavior. Keep the build private while required checks fail, recovery is unclear or authorization is missing.
2. Present a short release card with exact revision or artifact digest, environment, audience, cost or data effects, evidence and gaps, health check, and recovery target. Obtain the owner's explicit release instruction if absent. Changes to the target, candidate or impact invalidate earlier approval.
3. Use a protected release job or the approved host path. After submission, verify the platform's recorded version and replay the primary path. Check error rates and latency or frame time against baseline. Distinguish a live but unhealthy deployment from an unconfirmed one.
4. On uncertain outcome, inspect provider state before retrying. Stop on failure or unexpected exposure. Use an authorized recovery procedure, separately accounting for data. Record what actually went live and any residual impact.
