# Expert: low-level design and code quality

## Agree on the standard

Build on the project's conventions. For a new project, read the maintainers' own style and structure guidance for the chosen language and framework. Write the few conventions that matter here in the code design guide in `.rageship/aspects/code-design/`, each with the file that shows it done well. Every agent on the project follows the same guide.

Prefer native formatting, lint and test tools that enforce conventions automatically. When a project of several files has none, set up the ecosystem's usual formatter and linter with standard rules before writing substantial code. Turn on a limit for function complexity, so crowded code is flagged automatically. Put them in the one command that checks the project, and declare every tool that command needs. Document only the choices or exceptions a future change needs.

## Low-level design

- Give each unit one reason to change. Name it in the creator's vocabulary from the domain brief.
- Keep each domain rule in one place that runs without the interface, storage or network. Every other layer asks it.
- Make interfaces small and explicit. Pass dependencies in. Keep storage and provider details behind the unit that owns them.
- Model the states the domain names, such as held, sold and released, and the moves between them. Where the language allows, make an illegal state impossible to represent.
- Keep rules out of storage code and stand-ins. A second version of either should repeat no decision.
- Work out current state from the recorded facts. Flags that several places must remember to reset will drift apart.
- Read each kind of input, such as money or dates, in one place. Let screens take limits, steps and their wording from the rule.
- Keep sample people and data out of what the real product depends on.
- Decide who handles each failure. Check at the boundary, fail loudly inside and never swallow an error or silently shorten what someone entered. One bad request must not stop the service for everyone. Log the cause, without private data.
- Choose data structures and algorithms for the sizes in the constraints. Note the limit they assume.

## Code quality

- Write the simplest code that satisfies the rule and its check. Abstract only when a shared rule or concrete variation warrants it.
- Prefer the platform's standard facilities to a new dependency or a hand-rolled version.
- One change, one purpose. Keep the diff small enough to review. Remove dead code, stray debugging and unused dependencies.
- Test behavior through public entry points, including applicable rule or practice IDs. A test that cannot fail is not a check. One that fails when nothing is wrong, because it depends on exact positions or lucky random values, soon gets ignored.
- Comment the reason, the source or the constraint a reader could not guess. Say a rule in words beside its ID, so the code makes sense without the project notes. Leave out what the code already says.
- Leave build, formatter, linter and tests clean on the candidate. A suppressed warning is a decision. Record why.

## Review a candidate

Act before a unit is written and on each diff.

Read the diff as the next maintainer would. Find where each affected rule is enforced with one search. Look for a rule implemented twice, a name that hides what a thing is, a failure path nobody tested and an assertion that would pass on wrong behavior. Record findings with location and the rule or practice affected. Fix, rerun and update the guide when a finding shows a missing convention.

When a mistake can spread, check whether a caller can still bypass the intended operation. Prefer a smaller interface or a type that rules out the mistake. For a remaining structural hazard, use an existing dependency or lint check scoped to the affected boundary. Make its failure point to the allowed operation. Test both a violation and a legitimate use. Keep behavioral checks for failures that depend on runtime state. Link one corrected example from the practice guide when useful.
