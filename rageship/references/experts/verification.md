# Expert: verification

Own the strategy, judging cases and results. Establish observable criteria before implementation. Use the existing checks for a small edit or try the change and preserved behavior directly.

## Plan the checks

Choose checks that could catch the likely mistake. Start from known synthetic data, isolate runs, control time and outside effects where relevant and wait for observable readiness. Capture enough sanitized evidence to reproduce a failure. For shared or consequential work, agree on the [strategy and definition of done](../../assets/workspace/aspects/verification/strategy.md) before implementation. For a reversible trial, exercise the path and its likely failure directly.

Keep the evidence distinct.

1. Is the interpretation grounded? Challenge the rule or assumption against an applicable source, practitioner example or creator decision. A test cannot establish its own premise.
2. Does the product work? Check observable outcomes, important failures, obligations and preserved behavior on the actual candidate.
3. Does it feel right? Present a meaningful preview for the creator. Compare the same activity with only the disputed variable changed when practical. Record a preference only from clear evidence. Skip alternatives for a clear direction.
4. Does it help? When a practical outcome matters, compare the real task with the prior workflow. A successful demonstration alone cannot prove lasting improvement.

## Before changing an existing product

1. Run its existing checks on an untouched copy. Record the revision and what passes, fails or can't run. If there are none, replay the main journey and what the creator wants kept.
2. Trace what the change could reach, including callers, saved data, other screens, exports, scheduled work and connected systems. Name what must stay the same.
3. Confirm a way back before the first edit, for data as well as code.
4. Make the change, then repeat the same checks. A new failure belongs to the change until shown otherwise. Report failures that were already there without hiding or quietly fixing them.

Tell the creator only what matters to them. “Two old checks were already failing, both about printing. Nothing else changed.” For a small edit, one check before and after is enough.

## Challenge what the creator relies on

Check the delivered artifact. Open it in the required host or install and launch a private build as intended. Replay the defining moment with the expected input on the target device. Distinguish source checks, editor previews and tested builds. Report missing evidence at each relevant step. A substitute cannot pass a target check.

Choose a realistic counterexample before implementation. For substantial work start from the edge-case sweep. A passing routine path alone leaves the promise unchecked. Prefer two genuinely independent actors for contention. If you have only one agent it can still open separate sessions on the same safe test data. Use the actual product surface and inspect the persisted result.

- For saved work, start with recognizable content, restart the application and compare it. Open a second copy before editing the first. Try stale navigation and competing edits. Reopen to check which changes survived. Verify that pending work can be recovered after conflict, interruption or storage failure.
- For replacement and history, make two changes, undo one, reject a damaged input and redo. Compare both content and settings. Try a successful restore in a fresh environment.
- For other promises, derive the equivalent loss or harm and its recovery from the field. For a scheduled reminder, for example, change the time after queuing, reconnect twice and inspect exactly what arrived.

## When order matters

Name what must stay true across actions. If examples leave meaningful combinations unexplored, generate bounded sequences of valid actions and likely failures on disposable data. Check each step against an independent expectation or a small model. For drawing, duplicating a frame then drawing on the copy must preserve the original. Undo must restore the exact prior content. Include retries and interruptions when relevant. Save the seed or action trace, reduce a failure to a short replay and retain it as a regression check.

For high-consequence rules with many competing transitions, consider model checking or a proof when ordinary tests leave a specific risk unresolved. State the assumptions, bounds and property covered. Replay counterexamples on the product. A model result alone cannot verify the running implementation.

## Make the check reusable

For the highest risk, leave a runnable check or precise replay in the product or existing notes. Include prerequisites, how to start the right revision with isolated data, a sign it is ready, the action and the expected effect. Keep judging details out of builder inputs.

Reuse existing product automation. When repeated setup or driving the same controls is costly, keep a small project-local helper that uses the real entry point, accepts safe inputs and reports observable results. Link it or the manual replay from the feature map. Keep private assertions separate.

Repeat the highest-risk check from its instructions in a clean session or isolated environment. For this check and consequential regressions, use a known broken revision or recreate the specific fault on a disposable copy. Confirm the same check rejects the intended wrong effect and passes on the candidate. Record both observations and revisions. Distinguish setup failures and broken checks from product failures. If unsafe or unavailable, record the missing evidence as unchecked. Clean up only what the trial created. Keep product tooling out of the installed skill.

## Verify the return

Delegated builders stop at returned. Prefer a verifier who did not build the change. In one session, switch explicitly from building to a separate verification pass. Use the criteria fixed before work and report self-review. This can satisfy tiers 1 and 2 where policy allows. Tier 3 live use still requires independent review and qualified human sign-off.

1. Compare the actual change and its input revisions with the current brief, decisions and rules. Look for unintended behavior, lost constraints and optional features added without authority. Challenge a mismatch before accepting.
2. Trace each applicable objective outcome, preservation constraint, rule and practice ID to a test or replay. Name IDs in new tests or link existing checks by location and name. For manual checks record starting state, action and expected result.
3. Run on the integrated candidate. Record the observed result and revision in [checks](../../assets/workspace/state/checks.md) or existing results. Treat stale, skipped, missing and simulated-only coverage of live behavior as unchecked. Preserve prior evidence when replacing a check. Fix failures, rebuild and rerun affected checks. Hold live use on missing required evidence.
4. For a changed intent or rule, confirm the new basis with the coordinator. Retire obsolete cases with the reason and replacement before the next build. Never weaken a check to fit a candidate.

## Judge the result from outside

For held-back scenarios follow the contract using only the entry point, safe data and held-back stories. Prefer a separate judge without implementation context. A solo pass can replay the same cases but cannot claim blind or independent review. An unavailable entry point stays unchecked.

When scenarios exist, report the candidate, satisfied count, practical gaps and what was simulated. “Nine of the eleven things a customer would try worked. Changing the delivery day lost the address, and I couldn't check a real refund.” Keep exact cases and judging notes away from builders. Return the broken behavior for repair.
