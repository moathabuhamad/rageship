# Repair a recurring or consequential problem

1. Reproduce the mismatch on the version the creator saw using safe data. Identify what they still like. Count prior attempts from their feedback and the aspect's `findings.md`, including earlier sessions.
2. After two failed fixes, pause edits. Work from an isolated copy of the last kept or known working version. Preserve user changes and failed attempts separately. Never reset a shared tree or live service.
3. If the failed fixes shared an assumption, run the smallest check that could disprove it before another patch. Record the assumption and observation in the finding. If the goal was misread, revisit the interpretation and affected work. Retry only with a distinct explanation supported by evidence.
4. Capture the failure through the affected entry point. Trace the first mismatch to the decision or write that allowed it. Search for equivalent paths, including other callers and alternate inputs. Fix the shared cause and affected uses within scope. Record unrelated exposure for follow-up.
5. Prefer a design that removes the invalid operation. If a bypass remains, use the narrowest reliable project check for it. Keep a regression test for the original behavior. For example, give a camera only the values it needs to draw. Replay identical steering through each view and compare the car's handling with the accepted lap.
6. Show that the same check fails for the original reason on an isolated broken copy and passes on the corrected candidate. Rerun the whole path and what must stay unchanged. Keep the safeguard, its location and check in the finding. Link observed results in `state/checks.md`. When only manual replay is practical, explain why and give repeatable steps. If evidence is missing, mark the gap unchecked and keep the working version available.

## When it broke for real users

Follow the operations playbook to protect people first. Afterwards record the incident as a work unit with an [incident report](../assets/workspace/work/_unit/output/incident.md): what people experienced, the timeline, the cause and why earlier checks missed it. Turn each lesson into something that persists: a check, a runbook row, a practice in a guide or a row in `state/risks.md`.
