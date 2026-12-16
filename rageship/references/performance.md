# Performance: budget, compare, report

1. **Set the budget before changing code.** Name the experience, its exact entry point, the baseline revision, the representative device and workload, and a small set of metrics with units, hard limits and allowable regression. Reuse an existing project budget; otherwise mark proposed thresholds as provisional. Separately cap agent elapsed time, attempts, and metered spend where authorized and enforceable. Stop or narrow profiling when the cap is reached; never treat an estimate as permission to spend.
2. **Measure baseline and candidate alike.** Use the same tool/version, build mode, device and settings, data, starting state, route or scene, and measurement window. Match cold/warm runs separately. Plan at least three repeats per revision when feasible; alternate revisions if conditions drift. Record run count, median and spread, plus relevant tail or spike measurements. If the change is smaller than the noise, call it inconclusive, not an improvement.
3. **Find the bottleneck, make the smallest fix, then replay.** Check the user journey and unchanged behaviors on the exact candidate. Keep captures from both revisions. A single score, fast machine, successful build, or smoother-looking screenshot is not a pass.

## Games: Roblox

Use [Roblox MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler) in Studio or the client; prefer representative player hardware, including a lower-end target where appropriate. Repeat the same camera path, encounter or spawn/reset with matched graphics, player/entity counts and server conditions. Capture the slow section and inspect frame-time spikes for rendering, physics or script work; capture a separate server profile if server load is involved and authorized. Report frame times (median, p95 if enough frames, and spike magnitude or count) rather than average FPS alone. Add time-to-playable, peak memory or input-to-visible-response timing only when relevant and measured. Save the selected-frame dumps and identify the slow event/frame.

## Web: Chrome

Record the actual load or interaction in the [Chrome DevTools Performance panel](https://developer.chrome.com/docs/devtools/performance/reference); save the trace and identify the limiting request, long task, or rendering work. Use [Lighthouse](https://developer.chrome.com/docs/devtools/lighthouse/) as a repeatable lab audit for the page load, not a substitute for testing the full journey. Hold browser version, viewport, CPU/network throttling, cache, backend and test account state constant. Choose metrics tied to the experience: LCP and CLS for load/stability, measured interaction latency for an important action, and TBT as a lab diagnostic. Don't report a single trace or TBT as field INP; label lab and authorized field data separately.

## Fallback and handoff

If the target device or profiler is unavailable, use built-in stats, comparable instrumented timings, or a dated human observation. Label proxies, emulator/Studio runs and subjective observations. If baseline, repeated runs, metered cost or a required target check is absent, mark it unknown or not verified and name the next real check. Never fill gaps with invented data or turn an incomplete check into release approval.

Record: baseline and candidate IDs; preview entry point and journey; setup/tool versions and timing window; metric budgets, samples, summaries and delta; trace/report locations; result (pass, fail, inconclusive, or not verified) and limitations; agent elapsed time and measured usage/spend (or unavailable); next check and owner. Keep traces private where needed and omit secrets or personal data. Tell the creator what changed in the experience and whether it meets the budget.

For React/Next.js, consult [Vercel's React best-practices skill](https://github.com/vercel-labs/agent-skills/blob/main/skills/react-best-practices/SKILL.md) when the trace points to that stack; use its advice as hypotheses, not evidence. Use [Lighthouse CI](https://github.com/GoogleChrome/lighthouse-ci) for stable, repeatable lab budgets when the project supports it.
