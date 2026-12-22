# Assign work to available specialists

Use this only when a helper tool exists and the time saved is worth the coordination. Keep one coordinator for the creator, shared decisions and the combined result. A role name adds no expertise. Use the host’s actual worker tools and limits. Keep team logistics internal.

## Set the limits first

Agree on a ceiling before a large or paid run. Use the lowest of the host's worker limit, the number of ready units that don't depend on each other and the agreed usage or spending limit.

- Start with at most three workers. Add more once that batch has returned, passed its checks and merged cleanly.
- If the host can't report usage or cap spending, stay at three and say so. Ask before going beyond it. Put it in plain terms. “I can put more helpers on this. It'll finish sooner and use up your plan faster. Is that all right?”
- Give each unit a retry limit of two and a point where it stops and reports. Workers never start workers.
- Watch the computer as well as the bill. Reduce the number if builds or previews slow down.
- At the limit, stop dispatching, finish or cancel what's running and save the state. Tell the creator what's done, what's still running and what's left.

These are instructions to the agent. Suggest a hard cap in the coding tool or provider account when real money is involved.

## Run the work

1. Agree on shared interfaces and integration order. Parallelize independent tasks with isolated writes. Serialize shared writes or use read-only help where isolation is unavailable.
2. Create a [work folder](../assets/workspace/work/_unit/CONTEXT.md) at `.rageship/work/<NNN-outcome>/` for each assignment. Its contract carries the outcome, observable criteria, what is out of scope, base revision, owned paths, what to preserve, permitted tools and data, and stop conditions. Say whether the unit may run without questions. A unit that needs the creator waits for the coordinator. Keep credentials, further delegation, publishing and the `scenarios/` folder out of it. List what blocks it and start only units that are ready.
3. Fill its Inputs with the parts of the project notes, rules, guides and decisions that apply, their revision and what must stay. Give exact paths and the playbooks to follow. Omit unrelated history and judging details. Use actual access isolation when available. If the worker cannot see the same revision, send the named text directly.
4. The worker writes `output/report.md` with the change, actual results by ID, gaps and any challenge to the interpretation, rule or practice. Name the affected ID, conflicting evidence, consequence for users and a distinguishing check. Stop the disputed part. Never silently rewrite the brief or checks. The coordinator resolves conflicts, updates the file that holds the fact and reissues affected work. A worker's agreement cannot confirm a practitioner's policy.
5. Builders stop at returned. Compare the report and diff against the current base, input revisions and preserved behavior. Quarantine stale returns. Salvage unrelated work only after review and fresh checks. Before retrying, check what landed and retire superseded assignments. Stop or cancel on conflict, stop requests or a limit being reached. Report any work still running.
6. Integrate in dependency order. Recheck affected rules on the combined build. Then have a worker who built none of it follow the code review playbook on the combined code. Resolve findings before relying on the result. Spend a worker on this before spending one on building faster.
