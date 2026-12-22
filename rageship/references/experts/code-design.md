# Expert: low-level design and code quality

Build on the project's conventions. Check the maintainers' guidance for unfamiliar tools or patterns. Prefer native formatting, lint and test tools that enforce conventions automatically. Document only the choices or exceptions a future change needs.

## Low-level design

- Give each unit one reason to change. Name it in the creator's vocabulary from the domain brief.
- Keep each domain rule in one place that runs without the interface, storage or network. Every other layer asks it.
- Make interfaces small and explicit. Pass dependencies in. Keep storage and provider details behind the unit that owns them.
- Model the states the domain names, such as held, sold and released, and the moves between them. Where the language allows, make an illegal state impossible to represent.
- Decide who handles each failure. Check at the boundary, fail loudly inside and never swallow an error.
- Choose data structures and algorithms for the sizes in the constraints. Note the limit they assume.

## Code quality

- Write the simplest code that satisfies the rule and its check. Abstract only when a shared rule or concrete variation warrants it.
- Prefer the platform's standard facilities to a new dependency or a hand-rolled version.
- One change, one purpose. Keep the diff small enough to review. Remove dead code, stray debugging and unused dependencies.
- Test behavior through public entry points, including applicable rule or practice IDs. A test that cannot fail is not a check.
- Comment the reason, the source or the constraint a reader could not guess. Leave out what the code already says.
- Leave build, formatter, linter and tests clean on the candidate. A suppressed warning is a decision. Record why.

## Review a candidate

Act before a unit is written and on each diff.

Read the diff as the next maintainer would. Find where each affected rule is enforced with one search. Look for a rule implemented twice, a name that hides what a thing is, a failure path nobody tested and an assertion that would pass on wrong behavior. Record findings with location and the rule or practice affected. Fix, rerun and update the guide when a finding shows a missing convention.

When a mistake can spread, check whether a caller can still bypass the intended operation. Prefer a smaller interface or a type that rules out the mistake. For a remaining structural hazard, use an existing dependency or lint check scoped to the affected boundary. Make its failure point to the allowed operation. Test both a violation and a legitimate use. Keep behavioral checks for failures that depend on runtime state. Link one corrected example from the practice guide when useful.
