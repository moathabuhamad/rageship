# Check the experience under load

Start with the slow moment the creator or a user would notice. Choose a representative device, workload, route and a few metrics with units. Reuse an existing target or label a proposed target as provisional. Work within time and spending limits.

1. Compare a baseline and candidate using the same build mode, tools, device, data and settings. Separate cold and warm runs. Repeat where practical, ideally three times or more. Record the median, spread and important spikes. If the change is within the noise, call it inconclusive.
2. Inspect the slow part before optimizing. Use the appropriate tool for the platform.
   - **Game.** Replay a fixed route or encounter at the intended player count. Measure frame times and memory. In Roblox use MicroProfiler to separate scripting, physics and rendering. Profile server load separately when relevant.
   - **Web.** Record the real load or interaction in browser performance tools. Inspect blocking requests, layout shifts and long tasks. Keep viewport, throttling and cache state constant. Distinguish lab diagnostics from field measurements.
   - **Service.** Use synthetic data on an isolated target. Reproduce relevant concurrency. Inspect latency, errors, query counts and resource limits as the dataset grows.
3. Fix the measured cause and replay the whole path. Compare against both target and original behavior. Keep the setup, revisions and sanitized traces with the result.

Explain the visible impact. Identify unavailable devices, simulations and unmeasured conditions. Avoid performance claims based on appearance or a single score.
