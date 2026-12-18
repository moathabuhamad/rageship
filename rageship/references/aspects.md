# Map the aspects and find the expertise

Read the relevant outcomes, preferences and preservation constraints in the product brief alongside current domain rules. List the product's aspects, meaning each distinct thing it must do well or must not get wrong. Take them from the outcomes and failures in the brief. Then walk these lenses to catch what nobody mentioned, and keep only the ones that apply.

Identity and access. Stored data and its history. Money. Things two people can want at once. Real-time or multiplayer behavior. Offline use and sync. Perception and motion. Interaction feel and controls. Visual direction, sound and storytelling. Media and large files. Messages and notifications. Outside services. Automated or AI decisions. The device, engine or channel it ships through. Speed and load. Accessibility and language. Privacy, age, regulation and licenses. Operations and recovery.

Save the list as the [aspect map](../assets/workspace/aspects/CONTEXT.md) in `.rageship/aspects/CONTEXT.md`. For shared products, give each active aspect its own folder beside the map. For each aspect record why it matters, the outcome, preference and rule IDs behind it, its exposure and what someone must know to design, build or challenge it. Combine tightly coupled aspects. Add a specialty when it changes a consequential decision, covers a distinct failure or supplies reusable knowledge. Investigate the cause before adding roles for every possible technique. Keep one coordinator responsible for the creator conversation, shared decisions and the integrated result.

| Finding | Aspects it raises | What to check together |
| --- | --- | --- |
| A class has limited places | Things two people want at once, interaction design | Two people try for the last place and see the correct result. |
| A vehicle should feel heavier | Handling, animation and sound | Replay the same route. Compare speed and drift response while varying one weight cue. |
| A manager can request a purchase | Identity and access, money, stored history | Exercise denial, approval and retry without a duplicate posting. |

## Give each aspect an expert

For each consequential aspect, research practice and capture evidence, limits and checks in its guide. Use the [contract](../assets/workspace/aspects/_aspect/CONTEXT.md) to direct a worker or a focused pass. A role label and folder cannot supply missing experience. Seek practitioner input when the evidence needs it.

Use relevant installed skills as leads and check them against the guide's sources. Keep project guidance separate from permission grants or installing reusable skills.

On a correction, new meaning, new audience, unfamiliar exception, conflicting source, failed check or change in exposure, revisit the affected aspects. Pause dependent work, investigate the gap and update the map and guides. For example, adding deposits raises money and reconciliation. Check when a booking expires and what happens if payment arrives late. Adapt your advice to the creator too.

## Standing experts

Some concerns apply to every product, so they are on every map. Each has a playbook in this skill that holds its baseline, the research it must do and how it reviews. Each becomes an expert in this project the same way as any aspect, through research written into its folder. To use a worker as one of them, hand it the playbook and the folder.

| Expert | Playbook | Folder in `.rageship/aspects/` | On the map |
| --- | --- | --- | --- |
| Security | security playbook | `security/` | Always |
| Performance | performance playbook | `performance/` | Always |
| Architecture | architecture playbook | `architecture/` | Always |
| Low-level design and code quality | code design playbook | `code-design/` | Always |
| Verification | verification playbook | `verification/` | Always |
| Interface | interface playbook | `interface/` | When people see or touch the product |
| Operations | operations playbook | `operations/` | From the first launch decision |

Scale depth to exposure (release playbook). On a local toy, use brief rows for standing responsibilities. Give a consequential risk its own contract and guide even when the product runs locally. Reuse a single guide for closely related risks.

Route tool output, scanner results and reviewer findings to the `findings.md` of the aspect they concern. A finding that reveals a missing practice updates the guide as well as the code, so the next change is checked against it.

When independent judgment or parallel work would help and the host permits it, assign specialists (delegation playbook). Otherwise perform focused passes yourself, one aspect folder at a time. Seek outside evidence for unfamiliar claims and identify solo review honestly. Integrate and replay the whole journey before presenting one result.
