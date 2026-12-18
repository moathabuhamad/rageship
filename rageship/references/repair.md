# Repair a recurring problem

1. Identify the specific mismatch and what the creator still likes. Reproduce the reported steps on the version the creator saw. Use existing data only when safe. If necessary ask what they saw at the exact step you cannot reproduce.
2. Add a failing regression test or reproducible scene. Trace the first mismatch to its cause. Check whether the goal was misread. Revisit domain assumptions or missing expertise before patching. Record it in the aspect's `findings.md`.
3. Make one isolated fix. Rerun the failing case, the whole path and what should stay unchanged.
4. After two failed fixes to the same issue, stop patching. Count attempts across resumes in the finding. Restore the last kept preview in isolation or use the last known working baseline. Preserve user changes and failed attempts separately. Never reset a shared tree or live service.
5. Change approach using new evidence, a specialist or a smaller reproduction. Retry only with a distinct hypothesis. If still blocked, keep the working version available and say exactly what remains broken.

## When it broke for real users

Follow the operations playbook to protect people first. Afterwards record the incident as a work unit with an [incident report](../assets/workspace/work/_unit/output/incident.md): what people experienced, the timeline, the cause and why earlier checks missed it. Turn each lesson into something that persists: a check, a runbook row, a practice in a guide or a row in `state/risks.md`.
