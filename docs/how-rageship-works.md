# How RageShip works

“I want to make a little cartoon. I can't draw the ball in the right place unless I can see where it was.”

That’s enough to start. Your agent can make a private version where you draw the ball, turn the page and see a faint copy as you draw the next frame. Play the bounce. Is the old drawing too dark? Does the ball hang in the air too long?

Animators call that faint view *onion skinning*. Once you know the name, you can ask for lighter onion skinning. “Make the old drawing fainter” still works. Your agent can keep both phrases together so the next session knows which view you mean.

RageShip helps your coding agent choose what to build first and keep going through the rest of your request. You can decide how it should feel while the agent handles the engineering.

[Install](../README.md#install) · [Technical reference](technical-reference.md) · [Read the skill](../rageship/SKILL.md)

## Who decides what

| The creator directs | RageShip handles |
| --- | --- |
| Who the product serves and what should change | Studying the field, identifying common exceptions and turning the idea into a working flow |
| Taste, business rules and what must stay the same | Design options, architecture, specialist assignments and integration |
| What to try, keep, combine or undo | Private previews, recoverable versions and checks for unintended changes |
| Spending, access, audience and the decision to launch | Preparing the release, guiding personal account steps and checking what went live |

Do you set a print aside while someone checks out? That's your call. If you do, the agent needs a way to put the print back on sale when someone abandons checkout. If you've already settled the policy, the agent can get on with it.

## How a project takes shape

```mermaid
flowchart TD
    Idea["Describe an idea or a change"] --> Lead["Find the experience and what must stay"]
    Lead -->|Unfamiliar or consequential| Learn["Check real practice and exceptions"]
    Learn -->|Revise the interpretation| Lead
    Lead -->|Ready| Build["Build the smallest version that does the whole job"]
    Lead -->|Clear small edit| Edit["Make the change"]
    Edit --> Check["Check what changed and what should stay"]
    Build --> Check
    Check -->|New evidence| Lead
    Check --> Preview["Try a private version and judge the feel"]
    Preview -->|Feedback| Lead
    Preview -->|More requested work| Build
    Preview -->|Keep| Saved["Save a recoverable version"]
    Preview -->|Request a launch| Ready["Check readiness and explain the impact"]
    Saved -->|Request a launch| Ready
    Ready -->|Owner approves version, destination and audience| Live["Publish and check the live result"]
```

If the question is how the bounce feels, you need to watch it move. A mock-up of a toolbar won't help much. If the question is whether you can safely finish tomorrow, the agent needs to try saving, closing and reopening a drawing. It should protect your work before you entrust it with anything you want to keep.

A quick experiment might be worth throwing away. The agent should tell you when that's the case, what it learned and which parts still need to be built. You don't need to say “keep going” after each preview.

The [entry point](../rageship/SKILL.md) also handles questions, reviews and existing previews without changing files. The creator can ask to compare versions, blend two ideas, undo a change or stop. [Creator control](../rageship/references/creator.md) keeps those choices separate from release approval.

## You can describe a feeling

> **You** — Make walking around feel more like a movie.
>
> **RageShip** — I'll try warmer sunlight on the same walk first. I'll leave the controls and camera alone so you can see what the light changes.
>
> **You** — I love the light. The way the camera swings makes me sick. Keep the controls snappy.
>
> **RageShip** — I'll keep that light and steady the camera while you walk. Try the same stairs again and see how the turn feels.

The agent's [first guess](../rageship/references/interpretation.md) was lighting. Movement and sound might matter too. Trying one change on the same walk makes it easier to tell what you liked.

That tells the agent you like this light and want the view steady on foot. It still has to find out which other details make a scene feel cinematic to you. The trailer can still have sweeping camera moves. The agent can measure how quickly the controls respond, but only you can say whether the walk feels right.

### When you can't picture it yet

> **You** — Our branches email me when they need to buy something. I honestly don't know what I want it to look like.
>
> **RageShip** — Here's the same to-do list in three styles. Below it are two things you didn't mention. Someone can answer for a manager who's away, and a price that goes up after approval can go back for another yes. Which would you want before your team uses this?

People often know what they want when they see it. The [choices page](../rageship/references/choices.md) shows looks, features and undecided rules with an everyday example of each. A suggested feature can be a picture or a worked example. The agent builds it once you pick it.

A rough drawing, a photo of a paper form or a recording works as well as a description. The agent should say what it took from it and what it left open.

### Where will you play it?

Imagine starting that game from an empty folder. “I want to walk through an island at sunset and see the shadows move in the wind.” Before the agent starts building, it needs to know how you picture playing it.

> **You** — On the computer by my TV. I want to pick up my controller and play even when the internet’s out.
>
> **RageShip** — I’ll try one path through the trees. I’ll check that you can start offline, get through the menus with just the controller and turn without the view wobbling. You can tell me if the sunset feels real.

That changes [how the agent chooses tools](technical-reference.md#how-technology-gets-chosen). It can start with one trail in the game project. You can judge the light there. To check the rest, someone needs to take the computer by your TV offline, start the game and walk the trail with your controller.

“I want my friends to join me in Roblox” tells the agent where the game has to run. “I like the blocky look of Roblox” tells it something about your taste. And if you ask for a project you can edit in Unreal Engine, you should get that project. If the agent can't run the editor, it should say which checks still need the editor.

## When a fix keeps missing

> **You** — You've changed the pen twice. My cartoon still freezes when I add a page. Leave the pen alone.
>
> **RageShip** — I tried adding a blank page without drawing. It still paused. The app was redrawing every little picture along the bottom. I'll keep the pen as it is and try updating just the new picture.

Both fixes assumed the pen was slow. Following the [repair procedure](../rageship/references/repair.md), the agent tests that idea on a separate copy. It can add a page to a long cartoon, check the old drawings and reopen the saved result without risking your edits or the last working version.

> **You** — It feels quick now. How will we know if it slows down again?
>
> **RageShip** — I’ll save a sample book with as many drawings as yours. I’ll time how long a new page takes to appear and finish saving. When we change the editor, I can repeat that check on the same laptop and compare it with today’s version.

### When a bug comes back

> **You** — I drew a star on the copy, and now the first picture has a star too.

Suppose the two frames share one list of marks. Removing the extra star would leave the next drawing at risk. The agent can give each copy its own marks, then try copying, drawing, deleting and undoing in different orders. The simplest check is just two actions. Copy a blank frame and draw one dot. Only the copy should have a dot.

The agent can [file that check](technical-reference.md#finding-a-feature-again) under your words, “the picture I copied.” If you change how copying works a month later, the next session can find the test and run it again.

## When the conversation changes direction

These examples show how a correction can change what the agent does next.

| What you say | What the agent considers | What you hear |
| --- | --- | --- |
| “So they send the quote from the van… actually, just draft it there. Send it back at the office. Leave my contacts alone.” | Separate the submitted instructions from discarded ideas. Resolve a contradiction only if it changes the work. | “You want staff to draft a quote on site and send it later. I'll keep the customer list as it is.” |
| “People get lost in the dashboard.” | Find the first task customers struggle with. Compare the same account and data before moving controls. | “I'll make overdue jobs easier to spot and keep your saved filters.” |
| “Checkout feels sketchy.” | Check the point where totals change, who handles payment and what customers see after a retry. | “I'll show the final cost before people pay and check that trying again can't charge them twice.” |
| “The van and the office both book jobs, even when the van loses signal.” | Distinguish saving a request from guaranteeing a time. Test what happens when two people claim the same slot. | “The office could fill the same slot. I’d pencil in the van’s bookings until it reconnects. Do they need to promise a time on the spot?” |
| “Move that label a little to the left.” | Check alignment, clipping and nearby controls in the current preview. | “It's lined up with the field now. Try the narrow view too.” |

## What “finish it tomorrow” means

Suppose you add a few drawings to your cartoon tonight. Tomorrow you open the book and there they are. Then you find an older copy still open in another window. What happens if you hit Save there?

RageShip asks the agent to [try the ways that promise can break](technical-reference.md#from-a-promise-to-a-failure-test). It should close and reopen the product, edit from two windows, and check what survives a failed save. If recovery depends on a backup, it should show you how to get your work back.

## From field knowledge to working software

Before choosing tools or dividing up the work, the agent [learns how you do the job](../rageship/references/discovery.md). It starts with your account and checks important details against primary sources when it can. When a finding changes the advice, the product or a test, the agent records where it came from. That lets you tell a published requirement from your own policy or a guess that still needs checking.

### Check the rule and the software separately

A photographer prints an edition of 25. Her shop passes a test that sells all 25 copies, but she's promised numbers 1 and 2 to her gallery. Only 23 are for sale online.

The photographer's agreement with the gallery gives us a rule we can test. Call it D1. Start with 22 sold and let two buyers race for the last copy. Exactly one should succeed. Reload the page and check for 23 sales and a closed edition. The photographer can compare the preview with her last release.

The agent links D1 to a test named in plain words. At release, it accounts for each active rule on the actual build. A skipped check stays unchecked. If she changes the policy, the agent updates the rule and reruns the affected checks. [Follow D1 through the project files and test](technical-reference.md#worked-example-from-the-print-shop).

If the creator is unsure, the agent needs evidence before it treats a guess as a rule. An existing procedure, a practitioner's example or an applicable standard may settle the question. A second agent can challenge the reasoning, but professional judgment still has to come from someone qualified to give it.

| New information | Product lead's response | What the team checks |
| --- | --- | --- |
| "Two of every edition go to my gallery." | Offer 23 of the 25 for sale online. | The 23rd buyer can pay. The 24th sees a sold-out edition. |
| "People abandon checkout all the time." | Revisit what counts as sold. Check the payment provider's guidance and ask how long to hold a print. | An interrupted payment, an expired hold and a repeated payment notification. |
| "I also sell at fairs." | Find out who records a sale made in person and whether it draws on the same edition. | Staff access, and one shared limit across online and in-person sales. |
| "Make the buy button a warmer color." | Apply the edit to the current preview. | Appearance, contrast and unchanged checkout behavior. |

Once the photographer decides to hold prints at checkout, the agent needs to check how the payment service handles abandoned orders. The shop page, the payment service and the tests must agree on when a print is on hold, sold or available again.

### A practice drawn from an industry standard

A museum asks for "a way to find our objects." If the team follows [Collections Trust's Spectrum 5.1 guidance on location and movement control](https://collectionstrust.org.uk/wp-content/uploads/2017/09/5-1-EN-03-Location-and-movement-control-print.pdf#page=2), it needs the history of each object's moves as well as its current location.

- **Product conversation.** "When an object goes to the photography room for the afternoon, who records the move?" This uncovers the museum's actual policy.
- **Project rule D1.** Give each location a stable identifier and retain the date of each recorded move. Cite the applicable standard, check date and local policy. Treat the choice of interface as a design decision.
- **Specialist work.** A collections workflow specialist checks terminology and exceptions. The data specialist preserves history. The designer makes recording a move simple at the point of handoff.
- **Integrated check.** Move a sample object from its shelf to photography and back. Search for it again. The shelf should be current and both dated moves should still be visible.

### Looking past the software

Someone asks for a way to approve purchases. The screens are the easy part. What happens to a request when the manager leaves the company? If the final price is higher, does the old approval still count? Can finance prove who said yes last spring?

For anything a team, customers or another business relies on, the agent takes on two jobs behind the scenes.

- **As [solution architect](../rageship/references/experts/solution.md)** it looks at the whole situation. Who takes part, what the product replaces or joins, how people get in and what happens on a bad day.
- **As [software architect](../rageship/references/experts/architecture.md)** it decides how the parts fit, where each rule is enforced and how work survives a failure.

The questions stay the same for a clinic, a warehouse or a studio. The answers come from research into that field and from you. What a promise needs gets built. The best of the rest is suggested, and built if you want it. A cartoon maker for one person can skip most of this.

### Would another developer want to inherit it?

You can try the screens yourself. The code behind them is harder to judge, so the agent has to show it holds up.

Each [business rule lives in one place](../rageship/references/experts/code-design.md), and automatic checks keep the code tidy. Then the agent [reviews what it built](../rageship/references/experts/code-review.md), with a second agent when your coding tool allows one. It removes what nobody needs, tries each action on its own screen and breaks things on purpose to see whether the checks notice. The project's [README](../rageship/assets/project/README.md) explains the parts, the rules and the reasons to whoever works on it next.

You hear only what it means for you. “I found a way to order more than was approved, and fixed it before you tried it.”

### When two wishes collide

> **You** — It has to work when the van has no signal. And everyone should see bookings the second they're made.
>
> **RageShip** — In the van it can do one of those. I'd let the crew pencil a booking in and confirm it once they're back online. Or they can only book with a signal, and every booking is final. Which would your customers mind less?

Both wishes are reasonable, and each hides a cost for the other. The agent looks for a design that honors both first. When there isn't one, it shows you the [difference on a real case](../rageship/references/interpretation.md).

### Did it help?

Suppose a theatre director wants fewer messages about rehearsal changes. Try moving a scene with two actors who also appear in other scenes. Can the director find everyone affected without checking three group chats? Can the actors tell where to go? Compare it with the last time a rehearsal moved.

If everyone still needs a follow-up message, the schedule may be correct and the problem still there. Try a clearer change notice first. Once the same routine works reliably and often enough to justify the effort, the agent can help automate it. Drafting a notice lets the director check it before anyone receives it. Sending messages needs permission.

## No assumed stack

A racing game and a print shop have different reasons to care about timing. The game has to respond the moment a player steers. The shop has to settle two orders for the same print. Those differences shape which tools the agent chooses and where the software runs.

Before writing its own solution, the agent checks what your project and established tools already handle well. For instance, can the shop's existing software reserve the last copy safely when two orders arrive together? If it can, the agent can use that and test it. If it can't, the agent needs to explain the gap before you take orders.

Every first version gets a code review before you see it. Other reviews depend on the risks. When a product saves or shares work, the agent plans how to protect it from failures and clashing edits. A login page, or real information about other people that a second device can reach, calls for a security review. That review names the threats to the chosen technology, records a defense and a test for each, and checks the candidate against that list. Performance gets a closer look when something feels slow or a list will reach thousands.

Some requirements hold across projects. Users shouldn't be able to grant themselves access. Two sellers need one reliable stock count. Saved work needs a way to recover it. The [technical reference](technical-reference.md#how-technology-gets-chosen) lists the checks.

## What agents share

A quick experiment can stay in the conversation. When work needs to carry over, the agent keeps important decisions in your existing notes or in `.rageship/`. It uses only the parts of this layout the project needs and keeps private details out.

| Folder in `.rageship/` | Holds |
| --- | --- |
| [`CONTEXT.md`](../rageship/assets/workspace/CONTEXT.md) | The project notes: what you asked for and decided, what was assumed, what was checked and what comes next, with links to any other records. |
| [`product/`](../rageship/assets/workspace/product/domain.md) | The brief, and how the work is really done as rules with IDs. |
| [`scenarios/`](../rageship/assets/workspace/scenarios/CONTEXT.md) | What a real person does with the product from start to finish. Written first and kept away from whoever builds, so the result is judged from outside. |
| [`aspects/`](../rageship/assets/workspace/aspects/_aspect/CONTEXT.md) | Separate guides for specialist work and consequential risks. |
| [`decisions/`](../rageship/assets/workspace/decisions/000-template.md) | Technology and delivery choices, with the candidates that were compared. |
| [`work/`](../rageship/assets/workspace/work/_unit/CONTEXT.md) | Assignments for other agents, with a contract going in and a report coming out. |
| [`state/`](../rageship/assets/workspace/state/checks.md) | How to resume, and the result of every check on the current candidate. |

Each aspect and work folder says what to read, what to do and where to report back. For example, a worker assigned to `work/004-checkout-hold/` can find the photographer's policy, the relevant payment guidance and the checks for expired holds. A reviewer can trace that work back to the same decision. A developer taking over later can follow the same links.

You can try the running product yourself. When someone who didn't build it will judge the result, the agent writes scenarios before building and reports how many worked. If it built and tested the product alone, it tells you. A small project may need only a few sections of notes. A simple tweak needs no new paperwork. See [the workspace rules](../rageship/references/workspace.md) and [full folder layout](technical-reference.md#records-written-in-the-creators-project).

The coordinator works out which expertise is missing even when it works alone. It uses the [assignment guidance](../rageship/references/delegation.md) when handing work to another agent. “Swarm it” starts with up to three workers on independent parts. The agent asks before a larger run. If a specialist finds evidence that contradicts a rule, the coordinator resolves the conflict, updates the rule at its source and reopens the work that depends on it. The same records support [review](../rageship/references/experts/security.md) and [handoff](../rageship/references/handoff.md).

## From an empty folder to a live product

- **Start locally.** [Check what the environment supports](../rageship/references/foundations.md) and set up version history, builds and tests that fit the product. RageShip ships only Markdown and names no technology. The agent [looks up the few facts that could sink the build](../rageship/references/practice.md), chooses the technology from the product's constraints and records why. A private trial can use sample data before the creator has a hosting account.
- **Check the experience.** Try the complete task, including failures and retries. Check access, data handling and [performance](../rageship/references/experts/performance.md) where they apply.
- **Launch deliberately.** Apply the [release criteria](../rageship/references/release.md) for the actual risk. Explain any unresolved limits, guide the creator through personal sign-in or billing steps and obtain specific approval. Follow the [deployment guide](../rageship/references/experts/operations.md) to check the live version, audience and recovery path.
- **Change what already works.** Before editing an existing product, the agent [runs its checks and traces what the change could reach](../rageship/references/experts/verification.md). It repeats the same checks afterwards, so a new problem stands out from an old one.
- **Pick up where work stopped.** Use the project's resume pointer to find current decisions, verify assumptions against the actual files and refresh changed tool access. On deployed products, [check operational health](../rageship/references/experts/operations.md), advisories, alerts and backups as they come due.

## What the host provides

Your coding environment controls tool access, delegation, spending limits, isolation, credentials and deployments. An agent working alone covers each job in turn and reports its own review as a self-check. If it can't verify an assumption, it flags the gap and keeps any live operation that depends on it switched off.

Release checks cover the moment of launch. Ongoing monitoring, alerts and scheduled backups depend on services configured for the project. Installing RageShip starts no background service.

The creator should be able to tell what works, what is simulated, what remains unchecked and which decision is theirs. The [design sources](sources.md) explain the thinking behind the skill.
