# Start from an empty folder

Do this work quietly. Check the project root and parent repository first. Use existing conventions. Keep setup local until external actions are authorized. Do not require a hosting account to try a first build.

1. **Protect the work.** Initialize local Git for a new standalone project when available. Adapt the [ignore rules](../assets/starters/gitignore.txt) into `.gitignore` before creating local data. Keep the domain brief and guides shareable. Verify ignored paths. Preserve existing config and changes. Use a private snapshot if Git is unavailable.
2. **Make it reproducible.** Choose the supported runtime and smallest suitable stack. Record build, start and test commands. Generate the native lockfile for dependencies and check a clean install. For a dependency-free artifact skip package setup. Include safe sample data and placeholder config only.
3. **Test a real outcome.** Add a test runner suited to the project. Adapt one relevant smoke test below to the actual product, selectors, fixtures and expected result. Include the most important failure from the domain brief. Run it locally and confirm it detects a broken outcome. Remove unused examples.
4. **Protect the source and build.** Configure a local secret scanner such as Gitleaks with [default rules](../assets/starters/gitleaks.toml) in `.gitleaks.toml`. Run `gitleaks dir --redact .` on a clean source tree and scan the final output separately. Inspect what is actually bundled and which settings reach clients. Scanners can miss credentials. Check history before sharing it. Audit locked dependencies with tools such as `npm audit` or `pip-audit`, respecting metadata disclosure restrictions. Fix findings, redact reports and rerun. If tools are unavailable, prepare the checks and flag the specific untested exposure.
5. **Catch regressions.** Set up automatic checks for a maintained project. Adapt the [GitHub Actions starter](../assets/starters/ci.yml) to `.github/workflows/check.yml` or use the project's CI. Match the runtime, install, audit, build and test commands. Verify pins and inspect triggers before enabling. Keep checks free of production credentials and deployment. Use a local test command when hosted CI is unavailable. Distinguish configured from actually run.
6. **Make it easy to try.** Start a private preview, exercising the real entry point. Serve only intended assets on loopback. Keep runtime files, project notes and source out of public output. Provide one direct way to try the result and a recovery point.

## Smoke test starting points

Copy only the applicable template into the project's tests, removing the `.tmpl` suffix. The browser examples use Playwright Test with a private local `baseURL` and synthetic fixtures. Install it as a locked development dependency only when appropriate. For other stacks, translate the behavior into native tests.

- [Website](../assets/starters/site.spec.js.tmpl) — keyboard navigation to meaningful content.
- [Shared app](../assets/starters/app.spec.js.tmpl) — two people try for the last seat. Also test simultaneous writes directly at the storage boundary.
- [Store](../assets/starters/store.spec.js.tmpl) — an abandoned test checkout grants nothing. Add a provider-specific server test for duplicate events.
- [Game](../assets/starters/game.spec.js.tmpl) — input changes play and reset restores the original state.
- [Local workflow](../assets/starters/test_cli.py.tmpl) — process a sample in isolation and inspect the output.
