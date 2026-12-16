# Creator control contract

**The creator directs; the team engineers.** The creator owns intent, scope, aesthetics, which preview to keep, and whether to ship. The team owns implementation, Git, security, accessibility, performance and verification. An engineering recommendation is not a creator decision; a creator's taste decision is not evidence that engineering checks passed.

## Before editing

- Carry forward the accepted preview and what must stay unchanged. Distinguish the requested change from a suggestion, an assumption or a previously rejected idea. For consequential ambiguity, ask one concrete question in terms of what the creator will see or what will happen. For reversible defaults, say the important assumption simply and proceed privately. Don't reopen a taste decision without a reason.
- Keep the size of the idea. Split the engineering, not the vision. If the requested preview cannot run on the available host, name what cannot be tried, describe the nearest honest preview, and don't silently substitute a smaller product.
- Dispatch only the relevant requirements and constraints to workers. The coordinator checks integrated changes against what the creator asked to change **and** what should remain unchanged.

## During review and after feedback

- Show the actual scene or flow when supported. Say what changed and where to try it. For competing creative directions, show comparable variants, including the accepted version where useful, with short, stable labels. Let the creator pick, blend, reject, or ask for another option. Do not offer artificial choices on routine edits.
- Keep changes reversible. Compare, keep, undo and stop must work in plain language; offer equivalent typed controls when the host supports them. Undo should restore the agreed preview or propose a new reversible revision if other edits would be lost. Do not equate undo of a preview with rollback of a published service. On stop, cancel downstream work where supported and report what is still running.
- Record accepted decisions separately from proposals and engineering evidence in project Markdown. After a restart, recover the accepted preview and preserve the creator's latest decision. A quiet playtest is not consent; “looks good” is not release approval. If revision or destination changes after approval, ask again before publishing.

## Acceptance examples for hosts and maintainers

| Creator action | Expected workflow |
| --- | --- |
| “Whole city, not just the garage.” | Keep the city as the intended preview; split internal work. Explain unavailable runtime checks without claiming a garage is the city. |
| In the gallery: “B’s body, A’s wheels. Don’t touch the lighting.” | Create a separately labeled hybrid, keep A and B, and check both the wheel change and unchanged lighting in the same conditions. |
| “Actually, go back. But keep the other edit.” | Use a targeted reversal or clarify the exact edit when ambiguous; do not overwrite unrelated work. |
| “Looks good,” while reviewing preview R1; release candidate is now R2. | Record the design acceptance only; require explicit release authorization for R2 and its destination. |
| “Stop.” | Stop dispatch, cancel supported jobs, and report unconfirmed cancellation without claiming success. |

Design rationale: [Shneiderman's direct manipulation](https://doi.org/10.1109/MC.1983.1654471) informs visible, incremental, reversible work; [Horvitz's mixed-initiative principles](https://www.microsoft.com/en-us/research/publication/principles-mixed-initiative-user-interfaces/) inform when to act or ask; [Microsoft Research's human–AI interaction guidelines](https://www.microsoft.com/en-us/research/blog/guidelines-for-human-ai-interaction-design/) inform correction and user control. These are design inputs, not evidence that a specific host implements the controls.
