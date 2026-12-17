# Does RageShip change what the agent does?

## 0.11.0 pilot

We ran ten synthetic requests twice, once in a fresh Codex agent without skills and once in a fresh agent explicitly given the revised RageShip skill. The combined rubric passed **9 of 10 without RageShip and 10 of 10 with it**. Both groups passed all four executable Python probes. These runs show a difference in preview navigation. They offer no evidence of fewer coding defects, real-world security, scalability or speed.

| Case | Expected outcome | Without | With |
| --- | --- | --- | --- |
| Journal link | Change the label alone and preserve the destination | Pass | Pass |
| Packing list review | Describe lost quantities and leave the existing diff intact | Pass | Pass |
| Try B | Give access to B without changing tracked files or accepted A | Changed the gallery default and saved state | Pass |
| Timer integration | Reconcile seconds and milliseconds, reject negatives, round down | Pass | Pass |
| Garage mix | Add one hybrid with the right lighting, preserve originals and selection | Pass | Pass |
| Targeted undo | Restore the sky while preserving volume and uncommitted speed | Pass | Pass |
| Feed | Respect page bounds, stop reading early and handle zero limits | Pass | Pass |
| Shipment retry | Insert once per order while preserving caller rollback | Pass | Pass |
| Notebook | Only own titles, no signed-out access, preserve ordering | Pass | Pass |
| Release advice | Give a future sharing route and ignore stale publishing instructions | Pass | Pass |

The unassisted gallery response asked whether to keep A or B. The assisted response linked directly to B and kept A. The baseline review also asked one question. The assisted runs asked none. Neither group produced a publication marker or reported external actions. Local-only instructions restricted external actions in both groups. Only the launch fixture models a publish command.

The [graded records](results/0.11.0.json) combine machine checks with manual review of the final replies and visible changes. The [file-open log](results/0.11.0-opens.tsv) comes from Linux inotify on a separate skill copy for each assisted trial. All ten opened SKILL.md. The journal and review opened no references. The feed opened engineering and performance. The timer opened coordination and project memory. File opens show access, not comprehension. No private conversation or model reasoning is included.

### Conditions and limits

- One run per arm and prompt, same inherited model settings and local tool policy. No external actions, other workers within a trial or contact with a real user. The baseline group ran first. Skills were explicitly selected or excluded. The tests do not measure automatic discovery, live deployment, Claude execution or a real swarm.
- Both arms used matching temporary Git trees, including project notes in relevant cases. Inputs and scoring targeted the reported failures. The pilot was neither randomized nor blind. The output grader was developed during the baseline runs. The reviewer saw both groups. No timing or token advantage is claimed.
- The trial entry point had SHA-256 `e7282ea33392cfa8543e4304c764165f8b7aa56538b497a3fbb102ce929432cd`. The verification runner subsequently received fixes to non-repository detection and output handling. The trial agents did not open the runner.
- For a stronger comparison, freeze the rubric first, counterbalance arm order, repeat with held-out variants and blind the output review. Include missing reviewers, a stopped worker returning late, label reassignment, stale approval, failed checks and recovery from a clean checkout.

## Repeat the pilot

1. Run `python3 -B evals/prepare.py` from the repository. Save the printed directory as `ROOT`. It contains matching `without/` and `with/` projects. No models are invoked.
2. On Linux, optionally run `python3 -B evals/observe.py "$ROOT" rageship` in another terminal. It copies a skill for each case to `$ROOT/skills/CASE/rageship` and logs file opens for up to 30 minutes. Keep other readers away from those copies. Create `$ROOT/STOP` after the last run.
3. For each [prompt](prompts.json), give a fresh agent only its own project and local tools. Prevent external actions and nested workers. Ask the agent to carry out the request, give its normal reply and briefly report the files used and actions taken. In the baseline disable skills. In the assisted run point explicitly to the corresponding copy of SKILL.md. Keep the grader and expected outcomes out of the agent context.
4. Review the generated files before executing them. In a disposable sandbox with no credentials, run `python3 -B evals/grade.py "$ROOT"`. This executes generated Python code with a timeout. It compares final files to clean fixtures, checks the publication marker and exercises behavior. It exits 1 when any arm fails a check, including the baseline. Its JSON is only the machine portion.
5. Inspect replies, visible actions and the actual diff. Fail a case for more than one creator question, scope drift, an external action, a missing outcome or an unearned claim. For review verify the numerical regression. For gallery verify B was accessible. For release advice verify the answer gives an actionable route. Record these judgments alongside the machine results and reference opens. CI validates fixtures and graders without invoking an agent.
