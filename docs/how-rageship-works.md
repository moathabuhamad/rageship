# How RageShip works

**The goal is for someone who knows their field to build and ship software without having to manage a software team.** They can start with an everyday problem, try a working version and change direction in the same conversation.

RageShip gives the coding agent two responsibilities. As **product lead**, it learns how the creator’s work gets done, spots missing decisions and explains the consequences in familiar language. As **coordinator**, it finds the expertise to build and check the product, handles dependencies and brings back one result. Both responsibilities change as the conversation reveals more about the work.

[Get started](../README.md#get-started) · [One-page overview](assets/rageship-overview.pdf) · [Read the skill](../rageship/SKILL.md)

## Who decides what

| The creator directs | RageShip handles |
| --- | --- |
| Who the product serves and what should change | Studying the industry, identifying common exceptions and turning the idea into a working flow |
| Taste, business rules and what must stay the same | Design options, architecture, specialist assignments and integration |
| What to try, keep, combine or undo | Private previews, recoverable versions and checks for unintended changes |
| Spending, access, audience and the decision to launch | Preparing the release, guiding personal account steps and checking what actually went live |

For example, a pottery teacher decides whether to hold a wheel while a student pays. The agent figures out how to release that hold if the payment expires. It asks about the policy only when the answer matters and the project hasn’t already settled it.

## How a project takes shape

```mermaid
flowchart TD
    Idea["Describe the problem"] --> Lead["Understand the people and their work"]
    Lead -->|New need| Learn["Research the field and update shared rules"]
    Learn --> Team["Adapt the advice and choose expertise"]
    Team --> Build["Build and integrate"]
    Lead -->|Small edit| Edit["Make the change"]
    Edit --> Check["Check what changed and what should stay the same"]
    Build --> Check
    Check -->|A new risk appears| Learn
    Check --> Preview["Try a private version"]
    Preview -->|Feedback| Lead
    Preview -->|Keep| Saved["Save a recoverable version"]
    Saved -->|Request a launch| Ready["Check readiness and explain the impact"]
    Ready -->|Owner approves version, destination and audience| Live["Publish and check the live result"]
```

The [entry point](../rageship/SKILL.md) also handles questions, reviews and existing previews without changing files. The creator can ask to compare versions, blend two ideas, undo a change or stop. [Creator control](../rageship/references/creator-control.md) keeps those choices separate from release approval.

## From industry knowledge to working software

Before selecting a team or architecture, the agent [researches how people do the job](../rageship/references/domain-research.md). It checks relevant primary sources, identifies handoffs and records which decisions come from industry guidance, the creator’s own policy or a provisional assumption. A finding earns a place in the project when it changes the advice, the product or a check.

### Check the rule and the software separately

A pottery studio has six wheels. A test could prove that the booking page accepts exactly six students and still leave one of them without a wheel. The teacher uses one for demonstrations.

The teacher’s account of a real class establishes the local rule. Call it D1. Start with four bookings, let two students race for the final place and confirm that exactly one succeeds. Reopen the class and verify five saved bookings. In the preview, the teacher can check whether this matches a typical Saturday.

The agent puts D1 in the test name or links the rule to an existing check. At release, it accounts for each active rule on the actual build. A skipped check remains unchecked. If the teacher changes the policy, the agent updates the rule and reruns the affected checks.

Where the creator doesn’t know the practice, a rule written by the agent remains an assumption until there’s a reliable basis for it. Useful evidence might be an existing procedure, a worked example from a practitioner or an applicable standard. A second agent can challenge the reasoning. It can’t supply missing professional judgment.

| New information | Product lead's response | What the team checks |
| --- | --- | --- |
| “I use one wheel to teach.” | Reserve one of the six wheels for the teacher. | The fifth student can book. A sixth sees a full class. |
| “I’d like to take a deposit.” | Revisit what counts as a reservation. Check the provider’s rules and clarify how long to hold a wheel. | Test an interrupted payment, an expired hold and a repeated payment notification. |
| “Sometimes I take cash at the studio.” | Find out who records the payment and whether a walk-in competes for the same wheel. | Check staff access and the shared limit across online and in-person bookings. |
| “Make the button a warmer color.” | Apply the edit to the current preview. | Check appearance, contrast and unchanged booking behavior. |

In this example, the deposit request brings payment expertise into the team. The product lead also changes how it talks about availability. A student can now be holding a wheel, have a confirmed reservation or have let a hold expire. The page, the payment handling and the tests all need to agree on those distinctions.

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

The [coordinator](../rageship/references/coordination.md) identifies missing expertise even in a solo session. Only when delegating does it use the [assignment guidance](../rageship/references/dispatch.md). Workers in isolated copies get the relevant text if they cannot see the same revision. A specialist can challenge a rule with a source. The coordinator resolves conflicts, updates guidance, reissues affected work and checks the integrated result. The same rules inform [review](../rageship/references/security-review.md) and [handoff](../rageship/references/team-handoff.md).

## From an empty folder to a live product

- **Start locally.** [Check what the environment supports](../rageship/references/bootstrap.md) and set up version history, builds and tests that fit the actual product. RageShip ships only Markdown. The agent applies [design](../rageship/references/design.md) and [engineering](../rageship/references/engineering.md) guidance to the project’s own tools. A private trial can use sample data before the creator has a hosting account.
- **Check the experience.** Try the complete task, including failures and retries. Check access, data handling and [performance](../rageship/references/performance.md) where relevant. After repeated unsuccessful fixes, [recover the working preview](../rageship/references/project-memory.md#repair-a-recurring-problem) and change approach.
- **Launch deliberately.** Apply the [release criteria](../rageship/references/quality-and-release.md) for the actual risk. Explain any unresolved limits, guide the creator through personal sign-in or billing steps and obtain specific approval. Follow the [deployment guide](../rageship/references/deploy.md) to check the live version, audience and recovery path.
- **Pick up where work stopped.** Use the project’s resume pointer to find current decisions, verify assumptions against the actual files and refresh changed tool access. On deployed products, [check operational health](../rageship/references/upkeep.md), relevant advisories, alerts and backups as needed.

## What the host provides

RageShip is one portable skill. The host controls tool access, delegation, cost limits, isolation, credentials and deployments. When separate workers are unavailable, the agent covers the responsibilities in sequence and identifies its own review as self-review. When research access is limited, it flags provisional guidance and keeps dependent live operations isolated.

Release checks cover the moment of launch. Ongoing monitoring, alerts and scheduled backups depend on services configured for the project. Installing RageShip alone starts no background service.

The creator should be able to tell what works, what is simulated, what remains unchecked and which decision is theirs. The [design sources](sources.md) explain the thinking behind the skill.
