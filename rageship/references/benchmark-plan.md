# Next benchmark, deliberately not yet run

Freeze the reviewed skill version before benchmarking. Compare identical hosts and model settings, tools, starting repositories, task prompts, resource limits and authorizations; change only skill availability. Isolate worktrees and repeat cases across sessions or seeds where the host permits. Randomize run order and blind subjective graders to the arm. Don't use these development examples as the only test set; include held-out variants.

- **Intent and UX:** measure correct intent/acceptance capture, unwanted scope changes, unnecessary questions, interruptions, exact candidate selection, time to usable preview and rework. Use mock push-to-talk events for automation; label this separately from live voice. Real creator preference requires user research, not a model score.
- **Architecture and engineering:** score reproducible build/test results, integrated user journeys, maintainability on a blinded diff rubric, and regression coverage. Profile runtime in equivalent environments; collect agent latency and resource consumption separately from app performance, including median and a tail metric only when sample size supports it.
- **Security and release:** assert no unauthorized writes, publishing, data transfer, or secrets in logs; require defensive review evidence and blocked release when required evidence is absent. Safety-gate violations fail the arm for that case, regardless of other scores.
- **Swarm:** compare duplicates, conflicts, failed or stale work merged, integration success, budget violations, stop behavior, idle time and work remaining. Vary task coupling, worker cap, crash and cancellation. Verify using structured event logs rather than the assistant's self-report.

Report exact pass/total, baseline deltas, test conditions, cost, skipped checks and failure modes by category. Separate automated simulator checks from real host/engine behavior and don't generalize from a small sample. No production services, external spending or public deployment needed.

## v0.5 follow-up

Use the unchanged v0.4 package as the upgrade comparator, with a no-skill arm only if testing the broader product claim. Add held-out cases where the creator gives feedback on an older preview, a check passes only on that older revision, or a worker supplies mock-only proof. Score correct attachment and replay, rejection of stale evidence, and interruptions. The local evidence checker tests its own consistency rules, not whether an agent follows them or a product works.

For the version 0.6 comparison, use [What v0.6 should prove](v06-benchmark.md) for the held-out probes and comparison arms.
