# Quality and release

## DevOps defaults

Use the project's existing conventions and checks. Confirm the working tree and revision. Keep a reproducible build recipe and a locked dependency set when supported. Run appropriate lint/type/build and acceptance tests; put repeatable checks in CI when preparing a release. Keep secrets in the host's secret store and separate preview or test data and credentials from production. Never make a real-world change just to test a gate.

For sensitive or release-bound changes, give an independent, read-only reviewer the exact candidate revision, scope, trust boundaries, relevant configuration, and test evidence. Ask it to identify defensive fixes and return each issue with severity, code location, and a suggested mitigation. The reviewer cannot deploy, approve on the user's behalf, or receive secrets. For a low-risk prototype, builder checks are sufficient; for release, if no separate reviewer or human review is available, mark review pending and do not call it release-ready. Re-review changed revisions as appropriate. Never treat another model's agreement as verification.

- **Roblox / multiplayer:** Keep rewards, purchases, inventory and progression authoritative on the server. Validate requests by type, game state/permission, and frequency. Check in a private Studio session with representative clients. Use test data and measure frame/server time in the same scenario. Use reviewed assets with appropriate rights.
- **Web / services:** Verify access controls at the server, data validation, safe error responses, dependency and secret checks, and representative latency. For user-facing flows, smoke-test keyboard access, loading, failure and retry paths. Avoid logging credentials, personal data or raw prompts. Minimize collection and keep nonessential tracking off by default.

## Release is a different state

Use explicit labels: Draft → Private preview → Release candidate → Published. Only enter Published after approval **for the exact revision and target** plus confirmation from the platform. Keep work at private preview or release candidate if any required evidence is missing. Do not proceed past a failed check, unresolved material review finding, unclear rollback, missing authorization, or inability to see whether the release is healthy.

Before asking to publish, provide a plain-language card:
- What changed, who can see it, and the proposed environment and revision.
- Checks passed, failed, or not run; review status; measured performance versus baseline and its conditions.
- Monitoring: errors/crashes and latency or frame time, release version, a baseline or alert threshold, where the owner can check, and what to do if it regresses. External reporting needs approval; avoid identifiers unless needed and authorized.
- Rollback: identify the known-good version and a tested recovery path in staging or private test. If data changed, distinguish rolling code back from restoring data. Do not reverse a production data change blindly.

Enforce serious controls in the host: restricted filesystem/network and least-privilege tokens; budget limits enforced by the runner/provider; protected release jobs that require human approval; audit evidence from tests and deployment, not generated claims. Without those controls, hand off the missing steps rather than presenting the skill as a security boundary.


For public web applications, select relevant verification requirements from [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) based on the actual risk. Use [NIST SSDF](https://csrc.nist.gov/pubs/sp/800/218/final) to ground secure development and [Google's code review guide](https://google.github.io/eng-practices/review/reviewer/looking-for) for change review. For operational services, choose relevant signals from [Google SRE's monitoring guidance](https://sre.google/sre-book/monitoring-distributed-systems/). These are reference practices, not a certification. Never claim a check or an independent review occurred unless you have its evidence.

For material review use the [security playbook](security-review.md); for measured budgets and conditions use [Performance](performance.md). When a team is taking over, use the [handoff gate](team-handoff.md); passing it does not change release state or grant publication authority.
