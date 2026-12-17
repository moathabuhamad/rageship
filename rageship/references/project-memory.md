# Keep the project usable without the chat

Prefer equivalent project docs. Keep guidance in the creator's repo, separate from the installed skill. Only write records that change future work. Exclude credentials, private customer data, raw chat, recordings and unsanitized output. Keep temporary experiments local.

| Record | When to use it |
| --- | --- |
| [.rageship/domain.md](../assets/templates/domain.md) | Start here for product context, versioned practices, checks, needed capabilities and links to any specialist guides. |
| [.rageship/brief.md](../assets/templates/brief.md) | When decisions span multiple journeys, preserve agreed scope separately from assumptions. |
| [.rageship/now.md](../assets/templates/now.md) | At a checkpoint, save how to resume, where to find the current rules and the actual last kept version. |
| [docs/adr/](../assets/templates/ADR.md) | Explain decisions that are costly to reverse. Preserve superseded history. |

**Make it discoverable.** On the first writable checkpoint, save current state for work that will continue. Where project instructions are in scope, add one short pointer to the applicable project-level `AGENTS.md`, `CLAUDE.md` or equivalent. Point to the actual notes and say to check them against the current project on resume. Reuse an existing pointer. Preserve all unrelated instructions. Avoid duplicate files, global edits and changes to permissions. If instruction edits are out of scope, use the project's normal documentation index instead.

**Resume.** Read current state, product decisions and relevant domain rules. Compare branch, revision, dirty files, preview and previous results with reality. Reconcile intervening edits. Use the latest confirmed creator intent. Notes never grant consent. Include sanitized rules and any linked guides in authorized transfers. Check the recipient can open them without this chat.

**Keep.** Save a recoverable revision using project versioning or a private local snapshot of the relevant files. Include untracked work needed to reproduce the preview. Respect commit policy. Record the entry point, revision and verified behaviors. If a checkpoint cannot be saved, explain what will be lost before replacing it.

## Repair a recurring problem

1. Reproduce the reported steps on the version the creator saw. Use existing data only when safe. If necessary ask what they saw at the exact step you cannot reproduce.
2. Add a failing regression test or reproducible scene. Trace the first mismatch to its cause. Revisit domain assumptions or missing expertise before patching.
3. Make one isolated fix. Rerun the failing case, the whole path and what should stay unchanged.
4. After two failed fixes, stop patching. Restore the last kept preview in isolation or use the last known working baseline. Preserve user changes and failed attempts separately. Never reset a shared tree or live service.
5. Change approach using new evidence, a specialist or a smaller reproduction. Retry only with a distinct hypothesis. If still blocked, keep the working version available and say exactly what remains broken.
