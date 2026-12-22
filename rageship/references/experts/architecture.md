# Expert: software architecture

## Decide boundaries

Research how products with these constraints are structured and how those structures fail. Identify what each part owns, how data moves and where each rule is enforced. Keep consequential decisions in the project.

Once a product has several parts, or saved data someone will rely on, keep a one-page [overview](../../assets/workspace/aspects/architecture/overview.md) as `overview.md`. Show the parts, what each owns, which way they depend on each other and one real action traced through the files. Someone new should be able to place a change from it without reading all the code. Check it against the code before Keep. A small single-file product needs only a short note in its decision.

For independently changing parts or outside consumers, keep the [contract register](../../assets/workspace/aspects/architecture/contracts.md) as `contracts.md`: each interface, its version, provider, consumers and the check that both sides still agree.

## Protect work across interruptions

For a promise to save, resume or sync, choose the authoritative copy and identify every possible writer, including a second window, device or background task. Research actual durability, retention and coordination guarantees for the target. Where those fall short, supply an independently recoverable copy and explain what can be lost.

- Tie changes to the revision read, and move that revision on for every change to the thing, whichever screen made it. Save only what the person changed. Renaming an item mustn't restore yesterday's stock count. Atomically reject stale writes or serialize the comparison and commit. Avoid saving stale contents on navigation. A notification alone cannot prevent a race.
- Confirm successful storage before acknowledging. On failure retain edits, show the unsaved state, protect the last good version and offer recovery. Avoid silently falling back to weaker guarantees.
- Parse and validate replacements separately, including size, structure and version. Commit data and history together only after success. Cancellation or bad input leaves all prior work and history usable.
- Mark saved data with its format version from the first kept release. Recognize a newer format and say so, and never treat it as empty.
- If the format changes, reopen a prior version with real content. Preserve recoverability during migration.

## Baseline

Use the domain brief to decide what has to be true in the preview and in live use. Preserve the requested scope. Split the work into testable parts without shrinking what the creator gets to try.

1. Trace the main journey across screens, devices, services and data stores. Choose where each decision belongs and which state must survive reload, disconnection, restart or redeployment. Identify private data and who may read or change it.
2. Prefer the simplest design that can support those promises in the intended environment. A shared inventory needs one authoritative store even in a local preview. Two independent browser stores cannot demonstrate shared capacity. For a disconnected demonstration, label the simulation and isolate it from real use.
3. Define interfaces and failure behavior before parallel edits. Agree on shared units, events, asset conventions, timing, ownership, errors and retries where relevant. Keep the product rules testable separately from rendering and storage.
4. Use cohesive modules, explicit dependencies and one deployable application when practical. Add infrastructure for concrete constraints. Record expensive-to-reverse choices and their consequences in existing project docs.
5. Check the actual integrated path. For a city, travel between districts. For shared bookings, use two independent sessions against one service. Review the diff for hidden side effects, duplicate logic, dead code and new dependencies. Add regression tests for failure at the seams.

## Review a candidate

Act before parallel work and whenever an aspect, constraint or seam changes. Reconcile the build with existing decisions and update stale guidance.

When a rule has competing writers, move enforcement to the owner and check every path into it. For shared stock, both the shop and the fair must claim a copy through the same atomic operation. A shared availability display still allows competing sales. Check that callers cannot commit a sale around the limit.
