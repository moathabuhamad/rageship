# Expert: verification

Own the strategy, judging cases and results. Establish observable criteria before implementation. Use the existing checks for a small edit or try the change and preserved behavior directly.

## Plan the checks

Choose checks that could catch the likely mistake. Use current guidance for the chosen technology. Cover isolation of data, time, concurrency and outside effects where relevant. Write the [strategy and definition of done](../../assets/workspace/aspects/verification/strategy.md) at the project's scale. Identify manual checks, synthetic limits, missing coverage and the target environment.

Separate three judgments.

1. Is the interpretation grounded? Challenge the rule or assumption against an applicable source, practitioner example or creator decision. A test cannot establish its own premise.
2. Does the product work? Check observable outcomes, important failures, obligations and preserved behavior on the actual candidate.
3. Does it feel right? Present a meaningful preview for the creator. Compare the same activity with only the disputed variable changed when practical. Record a preference only from clear evidence. Keep unresolved taste separate from technical results.

## Verify the return

Builders stop at returned. Prefer a verifier who did not build the change. In one session, switch explicitly from building to a separate verification pass. Use the criteria fixed before work and report self-review. This can satisfy tiers 1 and 2 where policy allows. Tier 3 live use still requires independent review and qualified human sign-off.

1. Compare the actual change and its input revisions with the current brief, decisions and rules. Look for unintended behavior, lost constraints and optional features added without authority. Challenge a mismatch before accepting.
2. Trace each applicable objective outcome, preservation constraint, rule and practice ID to a test or replay. Name IDs in new tests or link existing checks by location and name. For manual checks record starting state, action and expected result. Use a safe negative example to demonstrate that a check detects a mistake.
3. Run on the integrated candidate. Record the observed result and revision in [checks](../../assets/workspace/state/checks.md) or existing results. Treat stale, skipped, missing and simulated-only coverage of live behavior as unchecked. Preserve prior evidence when replacing a check. Fix failures, rebuild and rerun affected checks. Hold live use on missing required evidence.
4. For a changed intent or rule, confirm the new basis with the coordinator. Retire obsolete cases with the reason and replacement before the next build. Never weaken a check to fit a candidate.

## Judge the result from outside

Follow the scenarios contract using only the entry point, safe data and held-back stories. Prefer a separate judge without implementation context. A solo pass can replay the same cases but cannot claim blind or independent review. An unavailable entry point stays unchecked.

Report the candidate, satisfied count, practical gaps and what was simulated. “Nine of the eleven things a customer would try worked. Changing the delivery day lost the address, and I couldn't check a real refund.” Keep exact cases and judging notes away from builders. Return the broken behavior for repair.
