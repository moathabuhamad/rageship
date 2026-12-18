# Repair a recurring problem

1. Reproduce the mismatch on the version the creator saw using safe data. Identify what they still like. Count prior attempts from their feedback and the aspect's `findings.md`, including earlier sessions.
2. After two failed fixes, pause edits. Work from an isolated copy of the last kept or known working version. Preserve user changes and failed attempts separately. Never reset a shared tree or live service.
3. If the failed fixes shared an assumption, run the smallest check that could disprove it before another patch. Record the assumption and observation in the finding. If the goal was misread, revisit the interpretation and affected work. Retry only with a distinct explanation supported by evidence.
4. Capture the failure in a test or reproducible scene. Trace the first mismatch to its cause. For a recurring defect, prefer a change that prevents the invalid state and keep a regression check that catches the original failure. Record taste as a scoped preference.
5. Make one isolated fix. Rerun the failing case, the whole path and what must stay unchanged. Update the finding. If blocked, keep the working version available and explain the remaining problem.

## When it broke for real users

Follow the operations playbook to protect people first. Afterwards record the incident as a work unit with an [incident report](../assets/workspace/work/_unit/output/incident.md): what people experienced, the timeline, the cause and why earlier checks missed it. Turn each lesson into something that persists: a check, a runbook row, a practice in a guide or a row in `state/risks.md`.
