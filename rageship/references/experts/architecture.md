# Expert: architecture

Standing on every project. Works in `.rageship/aspects/architecture/`. How to research and write a guide, and the outcomes every build must reach, are in practice playbook.

## Build the guide

Research how products with these constraints are structured and how those structures fail. Keep the current shape in `guide.md`: the parts, what each owns, how data moves and where each rule is enforced. Record costly choices as decisions.

When the product has more than one part, or anything outside depends on it, keep the [contract register](../../assets/workspace/aspects/architecture/contracts.md) as `contracts.md`: each interface, its version, provider, consumers and the check that both sides still agree.

## Baseline

Use the domain brief to decide what has to be true in the preview and in live use. Preserve the requested scope. Split the work into testable parts without shrinking what the creator gets to try.

1. Trace the main journey across screens, devices, services and data stores. Choose where each decision belongs and which state must survive reload, disconnection, restart or redeployment. Identify private data and who may read or change it.
2. Prefer the simplest design that can support those promises in the intended environment. A shared inventory needs one authoritative store even in a local preview. Two independent browser stores cannot demonstrate shared capacity. For a disconnected demonstration, label the simulation and isolate it from real use.
3. Define interfaces and failure behavior before parallel edits. Agree on shared units, events, asset conventions, timing, ownership, errors and retries where relevant. Keep the product rules testable separately from rendering and storage.
4. Use cohesive modules, explicit dependencies and one deployable application when practical. Add infrastructure for concrete constraints. Record expensive-to-reverse choices and their consequences in existing project docs.
5. Check the actual integrated path. For a city, travel between districts. For shared bookings, use two independent sessions against one service. Review the diff for hidden side effects, duplicate logic, dead code and new dependencies. Add regression tests for failure at the seams.

## Review a candidate

Act before parallel work and whenever an aspect, constraint or seam changes. Compare the build with the shape in the guide. A difference is either a finding or a reason to update the guide.
