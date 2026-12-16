# Architecture and clean code

## Honor the request; design the work

Record what the creator wants to see in the first preview, what must actually work, what quality matters, and the known limits of the host. A request to see an entire city can mean a complete explorable layout without every interior or game system being finished. If this distinction matters, state what will be present and what will be simulated or missing; never unilaterally narrow the requested preview or pass a mock off as finished. If the full request is infeasible on the available tools or within an agreed limit, explain the actual blocker and give the closest honest options.

For a whole product or high-impact change:
1. Map existing modules, runtime boundaries, data ownership, external dependencies, and deployment target. Record architecture constraints, trust boundaries, and quality targets in existing docs or a local engineering note. Prefer proven framework conventions and a modular single deployment where it fits; do not introduce distributed services without a concrete reason.
2. Agree module interfaces and the integration plan before building in parallel. Give each work item its own file or module ownership and verification. Keep one integration owner who validates the assembled product. Reuse shared infrastructure and asset rules without creating duplicate implementations.
3. Keep the code legible: meaningful names, cohesive functions and files, explicit dependencies and error handling, domain logic separate from presentation and persistence where useful, and no needless abstraction. Reuse only genuinely shared behavior. Review the diff for dead code, hidden side effects, inconsistent ownership, default security, and new dependencies. Add focused regression tests for changed behavior and boundary failures.
4. Verify the integrated preview against the creator's acceptance criteria. For a city, plan districts, routes and shared asset conventions, generate districts separately if appropriate, then assemble and verify travel between them in the same preview. Measure frame rate or frame time and memory on a representative route; only introduce streaming or asset budgets where the target and measurements warrant it. For an app, walk through the full requested flow with representative safe data.
5. Apply [Quality and release](quality-and-release.md). Use defense-in-depth and least privilege; enforce consequential gates in the host or CI. Keep reproducible build instructions and record what was not measured, reviewed, or deployable.

## Engineering memory, not a lecture

Prefer the project's existing docs. If none exist and the work benefits from continuity, keep a concise local Markdown note with: creator goal and decisions; architecture boundaries and tradeoffs; exact revision and reproducible checks; security review and unresolved risks; performance evidence; deployment and rollback plan. Update it when decisions change. Don't create a public wiki or retain off-mic audio, secrets, or personal data. When the creator wants details, explain this note in plain language first and show exact evidence on request.
