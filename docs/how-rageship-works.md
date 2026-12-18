# How RageShip works

**The goal is for someone with a product idea and no engineering background to build and ship software without managing a software team.** They describe what they want, try a working version and change direction in the same conversation.

RageShip gives the coding agent two responsibilities. As **product lead**, it learns how the product's users work, spots missing decisions and explains the consequences in plain language. As **coordinator**, it finds the expertise to build and check the product, handles dependencies and brings back one result. Both change as the conversation reveals more.

This page explains the model. For file layout, load order, record formats and release tiers, use the [technical reference](technical-reference.md).

[Install](../README.md#install) · [Technical reference](technical-reference.md) · [Read the skill](../rageship/SKILL.md)

## Who decides what

| The creator directs | RageShip handles |
| --- | --- |
| Who the product serves and what should change | Studying the field, identifying common exceptions and turning the idea into a working flow |
| Taste, business rules and what must stay the same | Design options, architecture, specialist assignments and integration |
| What to try, keep, combine or undo | Private previews, recoverable versions and checks for unintended changes |
| Spending, access, audience and the decision to launch | Preparing the release, guiding personal account steps and checking what went live |

For example, a photographer selling limited-edition prints decides whether a print is held while a buyer checks out. The agent works out how to release that hold when a payment never completes. It asks about the policy only when the answer matters and the project hasn't already settled it.

## How a project takes shape

```mermaid
flowchart TD
    Idea["Describe an idea or a change"] --> Lead["Find the experience and what must stay"]
    Lead -->|Unfamiliar or consequential| Learn["Check real practice and exceptions"]
    Learn -->|Revise the interpretation| Lead
    Lead -->|Ready| Team["Choose the expertise and plan the checks"]
    Team --> Build["Build privately and integrate"]
    Lead -->|Clear small edit| Edit["Make the change"]
    Edit --> Check["Check what changed and what should stay"]
    Build --> Check
    Check -->|New evidence| Lead
    Check --> Preview["Try a private version and judge the feel"]
    Preview -->|Feedback| Lead
    Preview -->|Keep| Saved["Save a recoverable version"]
    Preview -->|Request a launch| Ready["Check readiness and explain the impact"]
    Saved -->|Request a launch| Ready
    Ready -->|Owner approves version, destination and audience| Live["Publish and check the live result"]
```

The [entry point](../rageship/SKILL.md) also handles questions, reviews and existing previews without changing files. The creator can ask to compare versions, blend two ideas, undo a change or stop. [Creator control](../rageship/references/creator.md) keeps those choices separate from release approval.

## You can describe a feeling

> **You** — Make walking around feel more like a movie.
>
> **RageShip** — I'll try warmer sunlight on the same walk first. I'll leave the controls and camera alone so you can see what the light changes.
>
> **You** — I love the light. The way the camera swings makes me sick. Keep the controls snappy.
>
> **RageShip** — I'll keep that light and steady the camera while you walk. Try the same stairs again and see how the turn feels.

The [interpretation guidance](../rageship/references/interpretation.md) treats the first idea as a possibility. Lighting, movement and sound could each matter. The agent can test a promising change without signing you up for every other idea.

The correction teaches the agent what “cinematic” means **while playing this game**. A trailer can have its own direction. An engineer can measure how quickly the controls respond. Only you can say whether the walk feels right.

### Where will you play it?

Imagine starting that game from an empty folder. “I want to walk through an island at sunset and see the shadows move in the wind.” A short scene in a browser could help you judge the light. Before building the whole game, RageShip needs to know how you picture playing it.

> **You** — On the computer by my TV. I want to pick up my controller and play even when the internet’s out.
>
> **RageShip** — I’ll try one path through the trees. I’ll check that you can start offline, get through the menus with just the controller and turn without the view wobbling. You can tell me if the sunset feels real.

That answer changes [how the agent compares ways to deliver the game](technical-reference.md#how-technology-gets-chosen). It researches input, lighting and performance on the intended machine. A browser version can qualify if it meets those needs. Until someone tries the actual build there, the agent can show you the light and say which checks still need the TV setup.

## When a fix keeps missing

> **You** — You've changed the pen twice. My cartoon still freezes when I add a page. Leave the pen alone.
>
> **RageShip** — I tried adding a blank page without drawing. It still paused. The app was redrawing every little picture along the bottom. I'll keep the pen as it is and try updating just the new picture.

In this example, both fixes assumed drawing was slow. The [repair procedure](../rageship/references/repair.md) asks the agent to test that assumption on a safe copy. It can repeat the change on a long cartoon, check the old drawings and reopen the saved result. Your edits and the last working version stay safe.

## When the conversation changes direction

The product lead should bring a useful next step to the conversation. These are illustrative replies.

| What you say | What the agent considers | What you hear |
| --- | --- | --- |
| “So they send the quote from the van… actually, just draft it there. Send it back at the office. Leave my contacts alone.” | Separate the submitted instructions from discarded ideas. Resolve a contradiction only if it changes the work. | “You want staff to draft a quote on site and send it later. I'll keep the customer list as it is.” |
| “People get lost in the dashboard.” | Find the first task customers struggle with. Compare the same account and data before moving controls. | “I'll make overdue jobs easier to spot and keep your saved filters.” |
| “Checkout feels sketchy.” | Check the point where totals change, who handles payment and what customers see after a retry. | “I'll show the final cost before people pay and check that trying again can't charge them twice.” |
| “The van and the office both book jobs, even when the van loses signal.” | Distinguish saving a request from guaranteeing a time. Test what happens when two people claim the same slot. | “The office could fill the same slot. I’d pencil in the van’s bookings until it reconnects. Do they need to promise a time on the spot?” |
| “Move that label a little to the left.” | Check alignment, clipping and nearby controls in the current preview. | “It's lined up with the field now. Try the narrow view too.” |

## What “finish it tomorrow” means

Imagine drawing a cartoon and closing your laptop. When you return, you expect the same drawings to open so you can keep working. You also expect a window you left open yesterday to leave today's changes alone.

RageShip asks the agent to [try the ways that promise can break](technical-reference.md#from-a-promise-to-a-failure-test). It should close and reopen the product, edit from two windows, and check what survives a failed save. If recovery depends on a backup, it should show you how to get your work back.

## From field knowledge to working software

Before selecting a team or an architecture, the agent [learns how the job is done](../rageship/references/discovery.md). It starts with the creator's own account, then checks consequential points against primary sources where it has access. It records which decisions come from published guidance, which are the creator's own policy and which are still assumptions. A finding earns a place in the project when it changes the advice, the product or a check.

### Check the rule and the software separately

A photographer sells a print in an edition of 25. A test could prove the shop sells exactly 25 and still be wrong, because she holds numbers 1 and 2 for the gallery that represents her. Only 23 are for sale online. The size of the edition could never have told the agent that.

Her account of how her editions work establishes the rule. Call it D1. Start with 22 sold, let two buyers race for the last one and confirm that exactly one succeeds. Reload the page and verify 23 sales and a closed edition. In the preview, she can check whether this matches how her last release went.

The agent puts D1 in the test name or links the rule to an existing check. At release, it accounts for each active rule on the actual build. A skipped check stays unchecked. If she changes the policy, the agent updates the rule and reruns the affected checks. [Follow D1 through the project files and test](technical-reference.md#worked-example-from-the-print-shop).

Where the creator doesn't know the practice, a rule written by the agent stays an assumption until there is a reliable basis for it: an existing procedure, a worked example from a practitioner or an applicable standard. A second agent can challenge the reasoning. It cannot supply missing professional judgment.

| New information | Product lead's response | What the team checks |
| --- | --- | --- |
| "Two of every edition go to my gallery." | Offer 23 of the 25 for sale online. | The 23rd buyer can pay. The 24th sees a sold-out edition. |
| "People abandon checkout all the time." | Revisit what counts as sold. Check the payment provider's guidance and ask how long to hold a print. | An interrupted payment, an expired hold and a repeated payment notification. |
| "I also sell at fairs." | Find out who records a sale made in person and whether it draws on the same edition. | Staff access, and one shared limit across online and in-person sales. |
| "Make the buy button a warmer color." | Apply the edit to the current preview. | Appearance, contrast and unchanged checkout behavior. |

In this example, the checkout question brings payment expertise into the team. The product lead also changes how it talks about availability. A print can now be held, sold or released after a hold expires. The page, the payment handling and the tests all have to agree on those three states.

### A practice drawn from an industry standard

Take a museum asking for "a way to find our objects." For a team using [Collections Trust's Spectrum 5.1 guidance on location and movement control](https://collectionstrust.org.uk/wp-content/uploads/2017/09/5-1-EN-03-Location-and-movement-control-print.pdf#page=2), the history of moves matters alongside the current location. Here is how that finding could travel through one project.

- **Product conversation.** "When an object goes to the photography room for the afternoon, who records the move?" This uncovers the museum's actual policy.
- **Project rule D1.** Give each location a stable identifier and retain the date of each recorded move. Cite the applicable standard, check date and local policy. Treat the choice of interface as a design decision.
- **Specialist work.** A collections workflow specialist checks terminology and exceptions. The data specialist preserves history. The designer makes recording a move simple at the point of handoff.
- **Integrated check.** Move a sample object from its shelf to photography and back. Search for it again. The shelf should be current and both dated moves should still be visible.

## No assumed stack

RageShip does not know in advance what a product should be built with or where it should run. A racing game, a print shop and a feedback tracker need different engines, data stores and delivery channels, and the right answer for each changes over time.

The agent breaks the product into areas that need particular expertise, such as payments, shared inventory or real-time play. For each one it looks for current primary sources, records practices and checks, then chooses technology that fits. The guides stay in the project so another agent can see which decisions came from the creator, which came from research and which still need confirmation.

Every project gets attention to security, performance, architecture, code quality and verification. The depth depends on the risks. For instance, the security review identifies threats specific to the chosen technology, records a defense and a test for each, and checks the candidate against that list.

What stays fixed across every product is a short list of outcomes: access enforced where the user cannot alter it, one authoritative source for shared state, recoverable data, and so on. The [technical reference](technical-reference.md#how-technology-gets-chosen) has the full list.

## What agents share

The project folder is how RageShip works. The agent saves useful, sanitized decisions in `.rageship/` in the creator's project, and where a file sits decides who reads it and when.

| Folder in `.rageship/` | Holds |
| --- | --- |
| [`CONTEXT.md`](../rageship/assets/workspace/CONTEXT.md) | The route: what the product is and which folder to open for which job. |
| [`product/`](../rageship/assets/workspace/product/domain.md) | The brief, and how the work is really done as rules with IDs. |
| [`scenarios/`](../rageship/assets/workspace/scenarios/CONTEXT.md) | What a real person does with the product from start to finish. Written first and kept away from whoever builds, so the result is judged from outside. |
| [`aspects/`](../rageship/assets/workspace/aspects/CONTEXT.md) | A map of what the product must get right, and one folder per aspect with its contract, practices, sources and findings. |
| [`decisions/`](../rageship/assets/workspace/decisions/000-template.md) | Technology and delivery choices, with the candidates that were compared. |
| [`work/`](../rageship/assets/workspace/work/_unit/CONTEXT.md) | One folder per piece of work, with a contract going in and a report coming out. |
| [`state/`](../rageship/assets/workspace/state/checks.md) | How to resume, and the result of every check on the current candidate. |

Each aspect and work folder says what to read, what to do and where to report back. For example, a worker assigned to `work/004-checkout-hold/` can find the photographer's policy, the relevant payment guidance and the checks for expired holds. A reviewer can trace that work back to the same decision. A developer taking over later can follow the same links.

The creator can judge the running product. The agent tries the scenarios written before the build and reports how many worked. When one agent does both jobs, it identifies the result as a self-check. For a small local product the notes can be just a few sections. A straightforward tweak needs no new paperwork. [The project workspace](../rageship/references/workspace.md) has the rules, and the [technical reference](technical-reference.md#records-written-in-the-creators-project) shows the full tree.

The [coordinator](../rageship/references/aspects.md) identifies missing expertise even in a solo session. Only when delegating does it use the [assignment guidance](../rageship/references/delegation.md). A specialist can challenge a rule with a source. The coordinator resolves conflicts, updates the one file that holds the fact, reissues affected work and checks the integrated result. The same folders inform [review](../rageship/references/experts/security.md) and [handoff](../rageship/references/handoff.md).

## From an empty folder to a live product

- **Start locally.** [Check what the environment supports](../rageship/references/foundations.md) and set up version history, builds and tests that fit the product. RageShip ships only Markdown and names no technology. The agent [researches current practice for each aspect](../rageship/references/practice.md), chooses the technology from the product's constraints and records why. A private trial can use sample data before the creator has a hosting account.
- **Check the experience.** Try the complete task, including failures and retries. Check access, data handling and [performance](../rageship/references/experts/performance.md) where they apply.
- **Launch deliberately.** Apply the [release criteria](../rageship/references/release.md) for the actual risk. Explain any unresolved limits, guide the creator through personal sign-in or billing steps and obtain specific approval. Follow the [deployment guide](../rageship/references/experts/operations.md) to check the live version, audience and recovery path.
- **Pick up where work stopped.** Use the project's resume pointer to find current decisions, verify assumptions against the actual files and refresh changed tool access. On deployed products, [check operational health](../rageship/references/experts/operations.md), advisories, alerts and backups as they come due.

## What the host provides

RageShip is one portable skill. The host controls tool access, delegation, cost limits, isolation, credentials and deployments. When separate workers are unavailable, the agent covers the responsibilities in sequence and identifies its own review as self-review. When research access is limited, it flags provisional guidance and keeps dependent live operations isolated.

Release checks cover the moment of launch. Ongoing monitoring, alerts and scheduled backups depend on services configured for the project. Installing RageShip starts no background service.

The creator should be able to tell what works, what is simulated, what remains unchecked and which decision is theirs. The [design sources](sources.md) explain the thinking behind the skill.
