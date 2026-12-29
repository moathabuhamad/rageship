# How RageShip works

“I want to make a little cartoon. I can't draw the ball in the right place unless I can see where it was.”

That's enough to start. Your agent can make a version where you draw the ball, turn the page and see a faint copy as you draw the next frame. Play the bounce. Is the old drawing too dark? Does the ball hang in the air too long?

Animators call that faint view *onion skinning*. You don't need the word. “Make the old drawing fainter” works too.

RageShip is one page of instructions for your coding agent, plus ten short playbooks it opens only when they fit.

[Install](../README.md#install) · [Technical reference](technical-reference.md) · [Read the skill](../rageship/SKILL.md)

## Who decides what

| You decide | The agent handles |
| --- | --- |
| What the product has, a login page included | Learning how your trade does the job and which odd cases are normal |
| How it looks and feels, your rules and what must stay the same | Choosing the technology, designing the parts, building it and testing it |
| What to try, keep, undo or stop | Private copies to try and a way back to the version you had |
| Spending, publishing, messaging people, tracking visitors, who gets in and deleting anything of yours | Preparing each step, then waiting for your yes |

Do you set a print aside while someone checks out? That's your call. If you haven't said, the agent takes the usual choice in your field and tells you at the end.

## How a project takes shape

```mermaid
flowchart TD
    Ask["You describe an idea"] --> Sketch["Sketch it. You can open it in two or three minutes"]
    Ask --> Rival["A helper builds its own version from your message"]
    Sketch --> Know["Know the job"]
    Know --> Design["Design it. The stack, the parts and what each one keeps"]
    Design --> Build["Build it"]
    Build --> Works["The main job works. You can try it"]
    Works --> Fresh["Someone fresh compares the two"]
    Works --> Trouble["Another helper tries to break it"]
    Rival --> Fresh
    Works --> Tests["A third writes the tests"]
    Fresh --> Fix["Fix what they found and match what the other did better"]
    Trouble --> Fix
    Tests --> Fix
    Fix --> Hand["Hand it over"]
    Hand -->|Try| Copy["Play with a private copy"]
    Hand -->|Keep| Saved["Save this exact version"]
    Hand -->|Publish| Live["Ask for your yes, then check it live"]
    Hand -->|A change| Know
```

- **Sketch it.** Something new with more than one screen starts with one page, the screen you'll use most, on made-up entries. Its main button works and nothing is saved. The agent tells you its biggest guess, so you can correct it while the real product is being built.
- **Build a rival.** At the same moment a helper gets your message and nothing else, and has ten minutes to build the whole thing its own way. You won't see it. It's there to show what the real one is missing.
- **Know the job.** The agent looks for the checklist people in your job use. It works out what you repeat by hand and who is let down when something slips.
- **Design it.** Before the real build, the agent chooses the technology, splits the product into parts and decides what each part keeps. It writes that down in half a page for the next developer.
- **Build it.** The first version should solve the trouble that made you ask and feel like the way you do it now, with less to fill in. Before you save a choice, it shows you what that will change.
- **Check it from three sides.** Once the main job works, you can try it. Meanwhile three helpers start together. One, who saw neither version built, does the whole job in both and says which one you'd keep, without being told which is which. One tries to break yours. It gets interrupted, presses twice, types nonsense and puts a mistake right a day later. One writes the tests. The agent checks every main screen in a browser, fixes what the helpers found, then matches or beats whatever the rival did better.
- **Hand it over.** A short reply names the one thing to open, what to do next, what the product can't do and what wasn't checked. Three plain lines say how it's built. It lists the riskiest guesses and asks one question.

A small edit is quicker. The agent makes it, checks what should stay the same and shows you.

## When you want your own AutoCAD

“Create an AutoCAD clone” is four words, but the people who draft all day have hundreds of habits. They type `L` and a length without looking at the screen. They expect a dimension to follow the wall it measures. A plan checker sends a drawing back when the text prints too small.

When you ask for your own version of a program people work in all day, the agent opens the [professional playbook](../rageship/references/professional.md) and learns the trade first.

```mermaid
flowchart TD
    Ask["You name the product"] --> Sketch["Sketch the main screen"]
    Ask --> Work["Learn the work and who rejects it"]
    Ask --> Rivals["Study open products of the same kind"]
    Ask --> Tech["Test the technology on the hardest part"]
    Work --> Notes["FIELD.md holds about 20 checks and each technology choice"]
    Rivals --> Notes
    Tech --> Notes
    Notes --> Job["One whole job, from an empty file to the finished page"]
    Job --> Expert["A fresh helper switches from the product you named"]
    Job --> Tests["Tests compare results with outside tools"]
    Expert --> Second["Fix, then someone else hunts for lost or wrong work"]
    Tests --> Second
    Second --> Hand["Hand it over with a list of what's missing"]
```

The aim is one job done properly instead of a thin copy of every menu. The product has its own name, look and code. In practice builds it took two to two and a half times as long as asking without RageShip. When it's done, the reply says where it still falls short of the product you named. Only AI helpers will have tried it as an expert, so check your first real jobs against the program you use now.

## You can describe a feeling

> **You:** Make walking around feel more like a movie.
>
> **RageShip:** I tried warmer sunlight on the same walk first. The controls and camera are as they were, so you can see what the light changes.
>
> **You:** I love the light. The way the camera swings makes me sick. Keep the controls snappy.
>
> **RageShip:** I kept that light and steadied the camera while you walk. Try the same stairs again.

The agent's [first reading](../rageship/references/interpretation.md) was lighting. Changing one thing makes it easier to tell what you liked. A dislike covers the thing and the place you named, so the trailer can still have sweeping camera moves. Only you can say whether the walk feels right.

### When you can't picture it yet

> **You:** Our branches email me when they need to buy something. I honestly don't know what I want it to look like.
>
> **RageShip:** Here's the same list of requests in three layouts. I'd pick the first. Below them are two ideas that aren't built yet. Someone could answer for a manager who's away, and each branch could see what it has spent this month. Which layout feels right?

The agent uses the same real screen and entries in each layout, so you're [comparing the design](../rageship/references/choices.md) and nothing else. It marks the one it recommends. “None” is a fine answer. Picking a look doesn't settle a rule or approve a feature.

### Where will you play it?

Say you want to walk through an island at sunset and see the shadows move in the wind.

> **You:** On the computer by my TV. I want to pick up my controller and play even when the internet's out.
>
> **RageShip:** It's one path through the trees, and it runs on that computer with the internet off. I tried every menu with simulated controller presses, so try them once with yours. Does the sunset feel real?

You name the place and the agent picks the tools. “I want my friends to join me in Roblox” tells it where the game has to run. “I like the blocky look of Roblox” tells it about your taste.

Two copies on two devices don't share anything. If you want the same work on both, the agent [picks a way to share it](../rageship/references/sharing.md) and tells you what it costs and who could see it.

### What the engineers would argue about

Three salons share their stylists, and two clients keep getting booked into the same hour. You'd ask for one shared calendar. An engineer would ask other things. Can two phones save at the same moment? If the price of braids goes up in May, what happens to April's bookings? Where's the copy if the hosting company closes the account?

The agent answers those before it builds, in three steps.

- **The stack.** It compares the simplest technology that could do the job with the strongest alternative, and tries out the one thing that has to work. Standard work goes to well-kept tools.
- **The big picture.** It names the parts, what each one owns and what still works when one fails.
- **The inside.** It decides what the product keeps, what must always be true and what later changes must never touch. April's bookings keep April's price.

You see three lines of this at the end. They say what it's made with and why that suits you, which choice would be hardest to change and what would mean you've outgrown it. Ask “why did you build it that way?” when you want the rest.

## When a fix keeps missing

> **You:** You've changed the pen twice. My cartoon still freezes when I add a page. Leave the pen alone.
>
> **RageShip:** I added a blank page without drawing, and it still paused. The app was redrawing every little picture along the bottom. I'll leave the pen and update just the new picture.

Both fixes assumed the pen was slow. After a second miss, the [repair playbook](../rageship/references/repair.md) tells the agent to stop editing. It makes the fault happen on the version you saw, then writes down what both fixes took for granted and tries to prove that wrong. For something slow, it tells you the difference in seconds, or says it didn't help.

### When a bug comes back

> **You:** I drew a star on the copy, and now the first picture has a star too.

Suppose the two frames share one list of marks. Erasing the extra star would leave the next drawing at risk. The agent should give each copy its own marks and leave a check behind. Copy a blank frame and draw one dot. Only the copy should have it. That check has to fail on the broken version and pass on the fixed one.

## When the conversation changes direction

| What you say | What the agent does |
| --- | --- |
| “So they send the quote from the van… actually, just draft it there. Send it back at the office.” | Follows the newest clear correction. |
| “The dashboard is overwhelming.” | Asks itself whether there's too much on it or no clear next step, then shows you one thing changed. |
| “Swarm it.” | Uses up to three [helpers](../rageship/references/handoff.md) on pieces that stand on their own and asks before using more. |
| “You're fired.” | Stops, saves, leaves notes to resume from and deletes nothing. |

Strong words show that something matters. They don't approve spending, deleting or publishing.

## What “finish it tomorrow” means

You add a few drawings to your cartoon tonight. Tomorrow you open the book and there they are. Then you find an older copy open in another window. What happens if you hit Save there?

That save should be refused. What you drew in the old window is kept, and you see what's there now. Half-finished work should still be there when you come back, and one bad page shouldn't lock you out of the rest.

You can also save a copy elsewhere and bring it back. The agent tests that and tells you what would lose your work.

## What people in your trade already know

A theatre director moves a rehearsal. The product should have the new message ready for her to send and say which printed schedules are out of date. She may never think to mention those. The agent should cover them anyway, because they're normal in the job.

The same goes for what she hands out. The schedule on the stage door needs its date on it, because last week's is still in somebody's pocket.

### Check the rule and the software separately

A photographer prints an edition of 25. Her shop passes a test that sells all 25 copies, but she's promised numbers 1 and 2 to her gallery. Only 23 are for sale online. The software works and the rule is wrong.

Only she can settle the rule. The agent keeps it in one place and tests it there. Start with 22 sold and let two buyers race for the last copy. One should get it. Reload the page and look for 23 sales and a closed edition.

| Then she says | What the agent tries |
| --- | --- |
| “I also sell at fairs, out of the same 23.” | Sell the last print at the fair while someone buys it online. |
| “People abandon checkout all the time.” | Stop halfway through paying and see when the print goes back on sale. |

If she changes the 23 later, the agent asks [from which day](../rageship/references/changes.md) the new number counts and what happens to prints already sold. Until she answers, it leaves the past alone.

### When two wishes collide

> **You:** It has to work when the van has no signal. And everyone should see bookings the second they're made.
>
> **RageShip:** In the van it can do one of those. I built it so the crew can pencil a booking in. It shows as waiting until they're back online. The other way is to book only with a signal, and every booking is final. Which would your customers mind less?

The agent looks for a design that does both. When there isn't one, it shows you the difference on a real case and builds the one it recommends.

## When you want a login

If you ask for a login page, the first version should have [one that works](../rageship/references/security.md). How people sign in and who sees what is up to you.

Passwords go through a service or library that somebody maintains. You're told what it costs, and you get made-up accounts to try. If something isn't safe the way you asked, the agent says why in a sentence and builds a safer way to get it.

## Going back and going live

Ask to undo something and only that change goes. The entries you've made since should stay. If anything would be lost, the agent says so first.

Publishing waits for your yes to the version you tried.

> **RageShip:** Publish the Saturday page you just tried to your workshop site? Anyone with the link will be able to book.

You sign in, accept the terms and pay. The agent never asks for a password in the chat. Once the page is live, it [opens it](../rageship/references/release.md) the way a customer would and does the main job.

The project keeps its tests, a short README and about a page of notes in `.rageship/CONTEXT.md`. The next session can start there, and so can a developer who takes over.

## What the host provides

RageShip is only written instructions. The app you run your agent in decides which tools it can use and what that costs you. When the agent can't reach a real service, it uses a stand-in and says so.

The [design sources](sources.md) explain where the thinking came from.
