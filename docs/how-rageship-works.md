# How RageShip works

RageShip gives the coding agent two connected responsibilities. As product lead it learns the creator's field and guides decisions in familiar language. As coordinator it brings in the expertise needed to deliver and check the product. The creator works with one point of contact throughout.

## How a project takes shape

```mermaid
flowchart TD
    Idea["Creator describes a need or changes direction"] --> Lead["Update the product goal and real workflow"]
    Lead -->|Small edit within known rules| Edit["Make the edit and check it"]
    Lead -->|New or changed needs| Learn["Research industry practice and exceptions"]
    Learn --> Rules["Update the project domain brief"]
    Rules --> Skills["Choose expertise and adapt the product advice"]
    Skills --> Work["Assign independent work or cover roles in sequence"]
    Work --> Check["Integrate and replay the whole journey"]
    Check -->|Missing expertise or changed assumption| Learn
    Check --> Preview["One private preview"]
    Edit --> Preview
    Preview -->|Feedback| Lead
    Preview -->|Keep| Saved["Recoverable private revision"]
    Saved --> Ready["Recheck the release and its impact"]
    Ready -->|Owner approves exact build and destination| Live["Deploy and check actual access and behavior"]
```

The [entry point](../rageship/SKILL.md) also handles questions, reviews and existing previews without changing files. A creator can simply ask to compare versions, blend two ideas, undo a change or stop. [Creator control](../rageship/references/creator-control.md) covers that interaction. There is no separate research command.

## From industry knowledge to working software

The [domain guide](../rageship/references/domain-research.md) starts with the work people actually do. Find where decisions happen, what gets handed over, where mistakes happen and how people recover. Check current sources for the setting and versions involved. Distinguish evidence, a business owner's policy and a proposed default.

Consider a workshop with six seats. A project might develop as follows.

| New information | Product lead's response | What the team checks |
| --- | --- | --- |
| “I keep getting too many bookings.” | Treat availability as shared. Show the student what happens when a class fills up. | Two sessions compete for one seat. Only one reservation succeeds. |
| “Take a deposit.” | Revisit what counts as a reservation. Research provider rules and clarify the hold policy if needed. | Add payment expertise. Test interruption, expiry and repeated payment notifications. |
| “Sometimes I take cash at the studio.” | Understand who records the payment and whether a walk-in can take an online seat. | Reconcile both booking paths against one capacity rule. Check staff access. |
| “Make the button warmer.” | Apply the edit to the current preview. | Check appearance, contrast and unchanged behavior. |

These are illustrative decisions. A class, a clinic and a restaurant each need their own research even if all three use calendars. The active project determines the rules.

### A practice drawn from an industry standard

Imagine a museum asking for “a way to find our objects.” For a team using [Collections Trust's Spectrum 5.1 guidance on location and movement control](https://collectionstrust.org.uk/wp-content/uploads/2017/09/5-1-EN-03-Location-and-movement-control-print.pdf#page=2), the history of moves matters alongside the current location. Here is how that finding could travel through one project.

- **Product conversation.** “When an object goes to the photography room for the afternoon, who records the move?” This uncovers the museum's actual policy.
- **Project rule D1.** Give each location a stable identifier and retain the date of each recorded move. Cite the applicable standard, check date and local policy. Treat the choice of interface as a design decision.
- **Specialist work.** A collections workflow specialist checks terminology and exceptions. The data specialist preserves history. The designer makes recording a move straightforward at the point of handoff.
- **Integrated check.** Move a sample object from its shelf to photography and back. Search for it again. The shelf should be current and both dated moves should still be visible.

## What agents share

| In the creator's project | Purpose |
| --- | --- |
| [`.rageship/domain.md`](../rageship/assets/templates/domain.md) | The starting point for the industry workflow, sources, current decisions, open assumptions, required expertise and checks. |
| [`.rageship/expertise/<area>.md`](../rageship/assets/templates/expertise.md) | Optional instructions for a recurring specialty, including how to advise the creator in this particular domain. |
| [`.rageship/brief.md`](../rageship/assets/templates/brief.md) and [`.rageship/now.md`](../rageship/assets/templates/now.md) | Longer-lived product decisions, how to try or restore a revision, and where to resume. |

Use equivalent project documentation when present. Keep the notes scoped to the project and free of private records. [Project memory](../rageship/references/project-memory.md) explains how to preserve work and recover from failed fixes. A reusable skill makes sense when a stable procedure applies across projects and the owner wants it packaged. Ordinary project guidance stays in Markdown alongside the work.

The [coordinator](../rageship/references/coordination.md) passes only the relevant guidance and checks to each [assignment](../rageship/assets/templates/task.json). Workers in isolated copies get the actual text if they cannot see the same revision. A specialist can propose a better practice with a source. The coordinator resolves conflicts, updates guidance, reissues affected work and checks the integrated result. The same rules inform [review](../rageship/references/security-review.md) and [handoff](../rageship/references/team-handoff.md).

## What the host provides

The host controls tool access, delegation, cost limits, isolation, credentials and deployments. An installed skill can guide a single session or coordinate available workers. In a single session it cannot supply independent review. Without current sources it can test provisional behavior locally and isolate the affected live operation.

For a new project the [setup guide](../rageship/references/bootstrap.md) supplies adaptable starting files. The [release tiers](../rageship/references/quality-and-release.md) and [deployment guide](../rageship/references/deploy.md) cover first-time setup, live verification and recovery. The [optional Claude plugin](claude-code.md) adds a read-only reviewer and targeted hooks. [Sources](sources.md) explain the design.
