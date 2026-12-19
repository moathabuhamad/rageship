# Expert: performance

Standing on every project. Works in `.rageship/aspects/performance/`. How to research and write a guide, and the outcomes every build must reach, are in practice playbook.

## Build the guide

Write targets, the platform's own measurement tools and its known costly patterns into `guide.md`, taken from the constraints and from research. Scale the effort to exposure.

Start with the slow moment the creator or a user would notice. Choose a representative device, workload, route and a few metrics with units. Reuse an existing target or label a proposed target as provisional. Work within time and spending limits.

For an important repeated interaction, save a baseline on a known revision and a regression budget in the guide. Specify the metric, sample conditions, acceptable limit or change and its basis in user needs and measured variation. If no good baseline exists, start with the first measured candidate and label the gap. Reuse a benchmark in the normal checks where the environment is stable. Else keep a reproducible measurement for review. Investigate repeatable overruns before accepting a new baseline. Preserve the old reading and reason for a change.

## Review a candidate

Act when targets are set and on each candidate that changes a measured path.

1. Compare a baseline and candidate using the same build mode, tools, device, data and settings. Separate cold and warm runs. Repeat where practical, ideally three times or more. Record the median, spread and important spikes. If the change is within the noise, call it inconclusive.
2. For growing collections, compare the same edit, insertion, deletion and undo on small and large populated examples. Measure the input handler, deferred rendering and time to confirmed save separately. Inspect which items are recreated or persisted. Stable identities let order change without rewriting every item. Retain unaffected views and history. Repeat after fixing the measured cause. A benchmark on empty items can hide the cost of processing their contents.
3. Inspect the slow part before optimizing. Use the profiler and measurement tools the platform itself provides, identified during practice research.
   - **Interactive or real-time.** Replay a fixed route or encounter at the intended number of participants. Measure frame or tick times and memory. Separate simulation, rendering and network cost. Profile the authoritative side separately when there is one.
   - **Page or screen.** Record the real load or interaction. Inspect blocking work, layout movement and long tasks. Keep screen size, throttling and cache state constant. Distinguish lab diagnostics from field measurements.
   - **Service or job.** Use synthetic data on an isolated target. Reproduce relevant concurrency. Inspect latency, errors, query counts and resource limits as the dataset grows.
4. Fix the measured cause and replay the whole path. Compare against both target and original behavior. Keep the setup, revisions and sanitized traces with the result.

Explain the visible impact. Identify unavailable devices, simulations and unmeasured conditions. Avoid performance claims based on appearance or a single score.
