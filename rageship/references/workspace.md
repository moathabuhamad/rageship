# The project workspace

Use the [workspace kit](../assets/workspace/CONTEXT.md) in `.rageship/`. Follow equivalent project documents when present and point to them from the route. Fill records as needed. Never copy the whole kit or backfill empty forms. For reviews, read-only projects or prohibited notes, work in session.

## Read in layers and stop

Start with the route, then the assigned aspect or work folder's `CONTEXT.md`. Read only the sections and IDs in its Inputs. Follow its Process and write only its Outputs. Reopen files before relying on them. Keep one home per fact. Use path and ID references. Split a contract before 80 lines and other files before 200. List the parts in the contract.

Keep raw messages, recordings, credentials, private records and unsanitized output out of notes and shipped assets. Use synthetic examples. Protect the workspace from public serving and packaging.

## Scale the records

- An obvious small edit needs no new records. If it changes a durable fact, update that fact and affected checks.
- For a local toy, keep outcomes, rules, responsibilities and checks compact. Use inline sections for minor concerns. Keep judging cases separate and a sourced guide for the highest risk. Private work can still lose irreplaceable data. Create a contract before assigning any work or opening a dedicated aspect.
- For a shared product, use the standard paths below and a folder per active aspect. Add specific records only at their trigger.

For a maintained product, the coordinator keeps a compact feature map in the [brief](../assets/workspace/product/brief.md) or links the equivalent project index. Start with the affected journeys. Connect a short phrase the creator uses to the actual starting point, action, visible effect, outcome or rule ID and reusable check. Confirm the route on the candidate. Refresh changed entries when the behavior, wording, route or check moves. Skip cataloguing untouched features. A cosmetic edit that leaves the route and behavior intact needs no map update.

## Work through folders

Write state and the contract before work starts. One unit per agent. A builder stops at returned. Review and verify before integration. Hold dependent work on failed required checks. Record status changes as they happen. Mark unknowns `OPEN:` with the question and who can answer it. Count unresolved markers in the route.

Keep scenario scripts, expected case details and judging notes out of builder inputs, including prior reports. Pass failures back as observed behavior and violated criteria. Use isolated access when possible. Folder names alone provide no access controls.

## Change direction without losing history

1. Pause just the work that depends on a disputed reading. Check the creator's current instruction, the version seen, the scope and the relevant evidence.
2. Update the canonical fact. Use `I1` for a consequential outcome, `P1` for a scoped preference, `D1` for a domain rule and descriptive prefixes for practices. Capture the date, brief or rule revision and a short reason. Retain the old reading as superseded. Never reuse an ID for a different meaning.
3. Follow affected IDs through the map, guides, decisions, contracts, scenarios and checks. Check implicit dependencies such as a shared interaction or data boundary. Mark affected work blocked or retired, its results stale and any needed replacement. Preserve unrelated work and historical evidence.
4. Revisit only the changed expertise. Reissue affected inputs at the new revision. Verification replaces cases only for a justified change of intent or rule, before rebuilding. Check incoming reports against the current scope and base. Recheck the integrated result and what must stay. Show a changed candidate again.

## Resume and Keep

At the first permitted checkpoint add the [pointer block](../assets/project/POINTER.md) once to the applicable project instructions. Preserve existing instructions. If out of scope, use an existing documentation index when allowed. Host discovery varies. Avoid global edits.

On resume compare `state/now.md`, the branch, changes, preview and results with reality. Reconcile intervening edits. Before substantial work, confirm the last kept revision still runs in isolation if available. Use a familiar path without exposing held-back cases. Notes never grant consent.

For Keep, save a recoverable private revision of the product and sanitized workspace together. Include necessary untracked files. Respect commit policy. Record the entry point, revision and verified behaviors. If recovery is unavailable, explain what could be lost before replacing anything. Check that authorized transfers include readable records.

## Standard records

Use these paths for separate records. Read each trigger in light of the project size above.

| Record | Path in `.rageship/` | Created | Kept by |
| --- | --- | --- | --- |
| Route | `CONTEXT.md` | First writable checkpoint | Coordinator |
| Brief | `product/brief.md` | First writable checkpoint | Coordinator |
| Domain rules and obligations | `product/domain.md` | Discovery | Coordinator |
| Scenarios | `scenarios/` | Before the first build | Verification |
| Aspect map | `aspects/CONTEXT.md` | After discovery | Coordinator |
| Contract, guide and sources | `aspects/<aspect>/` | When the aspect needs its own work or research | That aspect's expert |
| Findings | `aspects/<aspect>/findings.md` | First finding | That aspect's expert |
| Test strategy and definition of done | `aspects/verification/strategy.md` | Before the first build | Verification |
| Interface contracts | `aspects/architecture/contracts.md` | When the product has more than one part or an outside consumer | Architecture |
| Environments | `aspects/operations/environments.md` | First launch decision | Operations |
| Release steps | `aspects/operations/release.md` | First proven release procedure | Operations |
| Runbook | `aspects/operations/runbook.md` | First live signal to handle | Operations |
| Decisions | `decisions/NNN-title.md` | When a choice is costly to reverse | Coordinator |
| Work contract and report | `work/NNN-outcome/` | Contract before work, report on return | Coordinator, then the worker |
| Incident report | `work/NNN-outcome/output/incident.md` | After anything breaks for real users | Operations |
| Checks | `state/checks.md` | With the first candidate | Verification |
| Risks and deferred work | `state/risks.md` | When the first one is known | Coordinator |
| Current state | `state/now.md` | First writable checkpoint | Coordinator |
| README with setup steps | `README.md` in the project root | First kept version | Coordinator |
| Handoff index | `HANDOFF.md` in the project root | On transfer | Coordinator |
