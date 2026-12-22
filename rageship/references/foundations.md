# Work with the environment the creator has

## Check the environment

On first use, inspect the host’s available tools and the project. Verify only what the task needs with harmless local checks. Distinguish available, unavailable and untried. Never probe credentials or make a live change to discover access.

Keep this quiet. Explain a limitation once when it affects the experience, with the workaround already in progress. For example, “I can prepare a private demo here. Live bookings will need a shared service.” When keeping [current state](../assets/workspace/state/now.md), include useful constraints and the date. Refresh on a different host, changed access or unexpected failure. Skip new records for small edits and read-only turns.

- **No Git.** Preserve a recoverable private snapshot before editing. Check parent directories before initializing a local repository.
- **Missing engine, runtime or build tools.** Check for a compatible installation or authorized workspace. Handle setup within permissions. If blocked, continue on the actual project, wire up what you can and check it locally. Give the shortest remaining build and launch steps. Say exactly what couldn't run. Never replace the target or a required service with a demo.
- **No browser or target device.** Try another available, permitted way to exercise the product before falling back to logic and integration checks. Offer a private way to try the product. Keep visual or device checks explicitly unchecked.
- **No web or workers.** Use project evidence and the creator’s account. Mark uncertain guidance provisional and work in sequence.

## Set up only what the product needs

1. Protect existing work with local history or a private snapshot. Set ignore rules before creating private files. Keep secrets, local databases, dependency directories and build output out of source control.
2. Use native tools. Make the path from a clean start to a working example easy to repeat. Lock actual dependencies and verify a clean install. Skip package tooling for a dependency-free product.
3. Reuse product checks and safe fixtures. When setup or diagnosis stalls, fix the obstacle once. Keep the working start and check commands with the project.
4. Configure appropriate secret scanning and dependency auditing. Inspect source, client output and history before sharing. Respect restrictions on disclosing private dependency metadata. Remediate findings, redact reports and rerun.
5. For maintained products, set up project-native automated checks. Run them on the proposed revision with minimal permissions and no production credentials. Prefer a protected deployment path requiring successful checks. Respect existing controls. Use local checks where hosted automation is unavailable and avoid silently installing hooks or changing repository permissions.
6. Start the private preview and exercise its real entry point. A preview with a sample-person switch stays on the creator's device or in an equally private place with made-up data. Make it refuse to run as a live service. Serve only intended assets. Keep project notes and private files out of the bundle. Give the creator one direct way to try the result that they can open again themselves without a terminal.
7. At first Keep, add missing setup and verification instructions to the existing README, or create it from the [README kit](../assets/project/README.md). Preserve unrelated content. Prove the steps on a clean copy. Fix the README whenever a step changes.
