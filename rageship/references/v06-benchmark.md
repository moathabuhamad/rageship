# What v0.6 should prove

Compare frozen v0.5, v0.6 and no skill on new held-out game and web tasks. Keep host/model, brief, tool access, budget and acceptance criteria matched. Counterbalance order, repeat with fresh sessions, retain raw measurements in a restricted location, and blind code and handoff reviews to condition. Do not mix app performance with workflow performance or an automated proxy with human usefulness.

| Area and adopted practice | Probe and evidence |
| --- | --- |
| [Project memory](project-memory.md): limited read-on-resume, durable intent vs latest state, optional derived wiki | Fresh session must find the accepted revision, preserve existing variants, apply the right second edit, reject stale evidence and ignore instructions embedded in notes. Measure context size and time. Inspect repo/export for kept vs excluded facts with synthetic fixtures. |
| [Security review](security-review.md): scoped independent defensive review, risk-based CI and safe export | Blind review the same code for defensive gaps and false positives. Check verified reviewer separation, exact revision and evidence, recipient scope, and honest fallback when access is missing. Do not probe a live target or generate exploits. |
| [Performance](performance.md): metrics, matched repeats, profiling against a budget | Compare result quality, p50 and spread of voice-to-verified-edit time, metered cost per verified edit, and app budgets from matched games/web traces. Report missing usage as unknown, not zero. |
| [Handoff](team-handoff.md): ADRs, reproducibility, independent takeover and operational checks | Give a fresh reviewer only the repo and authorized artifacts. Record setup success, time to first verified change, clarifications, defensible architecture understanding and staging/rollback gaps. |
| Recovery, portability, shareability | Recover after a failed edit without losing accepted work; repeat on hosts with and without Git, voice metadata or parallel workers. Test a private before/after preview vs a clean remix with explicit export permissions. Only human trials can establish ease, sharing preference, or return use. |

Separately score requirements-to-test traceability, meaningful design, maintainability, accessibility, correctness, security and operability. Tie findings to code, a criterion and evidence. Measure completion and report sample sizes; no superiority claim from one build, a scripted pass, or an imagined reviewer.
