# How RageShip works

“I want to make a little cartoon. I can't draw the ball in the right place unless I can see where it was.”

That's enough to start. Your agent can make a version where you draw the ball, turn the page and see a faint copy as you draw the next frame. Play the bounce. Is the old drawing too dark? Does the ball hang in the air too long?

Animators call that faint view *onion skinning*. You don't need the word. “Make the old drawing fainter” works too.

A software company would put several people on that cartoon. RageShip makes your agent the project manager and gives it a page for each of the others, such as the solution architect and the QA lead. What they find out goes into a folder in your project, and every agent works from there.

[Install](../README.md#install) · [Technical reference](technical-reference.md) · [Read the skill](../rageship/SKILL.md)

## Who decides what

| You decide | The agent handles |
| --- | --- |
| What the product has, a login page included | Learning how your trade does the job and which odd cases are normal |
| How it looks and feels, your rules and what must stay the same | Choosing the technology, designing the parts, building it, testing it and telling you before something will hurt later |
| What to try, keep, undo or stop | Private copies to try and a way back to the version you had |
| Spending, publishing, messaging people, tracking visitors, who gets in and deleting anything of yours | Preparing each step, then waiting for your yes |

Do you set a print aside while someone checks out? That's your call. If you haven't said, the agent takes the usual choice in your field and tells you at the end.

## Talk, research and build

```mermaid
flowchart TD
    You["You talk with the main agent"] <--> Main["It asks what goes wrong today and shows you the drawing"]
    Blank["Five blank pages, the same for every product"] --> Folder
    Main -->|"What you want"| Folder[(".rageship/ in your project")]
    Trade["Research on your trade"] -->|"Rules and odd cases"| Folder
    Tech["Research on technology and code"] -->|"What fits and best practices"| Folder
    Folder --> Build["Building agents"]
    Folder --> Check["QA agents"]
    Build -->|"What they learned"| Folder
    Build --> Try["You try it"]
    Check --> Try
```

- **You talk.** The agent asks up to three questions at the start, each with its own guess, so “yes” is a full answer. It doesn't wait for you. After that it asks one thing at a time.
- **Research runs beside you.** One agent looks up how your trade does the job. Another compares technology and looks up the best practice for software like yours. If something else decides what gets built, such as a law or a device, a third looks into that.
- **The folder fills up.** [Five blank pages](../rageship/assets/project-folder/) turn into a description of your product. [Here's what's in it](#what-the-project-remembers).
- **Agents build from it.** A building agent hasn't seen your chat. It gets one job, reads the pages for that job and writes back what it learned. A small product gets one builder, because in our practice builds splitting one took longer. A big one gets up to three.

If your app can't start more than one agent, the main agent does all of this in order and fills the same pages.

## What happens to each message

```mermaid
flowchart TD
    You["You say something, calm or in capitals"] --> Hear["Hear what you mean"]
    Hear --> Hold{"Hold it against what the team knows"}
    Hold -->|It fits| Team["Bring in whoever it needs"]
    Hold -->|It bends a part or a rule| Redraw["Change the page and the drawing"] --> Team
    Hold -->|It's hard to undo later| Ask["Ask you one question, with a recommendation"]
    Ask -->|Your answer| Redraw
    Team --> Build["Build it, then check it as deep as it could hurt"]
    Build --> Risk{"Going live, money or other people's details?"}
    Risk -->|Yes| QA["A second agent tries to break it"] --> Tell
    Risk -->|No| Tell["Tell you the stage, what changed and one thing worth learning"]
    Tell --> You
```

- **Hear what you mean.** One angry message can hold a new wish, something the agent misread and something that broke. It sorts them and answers each one. Capitals mean it matters, and they never count as a yes to spending, deleting or publishing.
- **Hold it against what the team knows.** The folder says what your product is, and `Drawing.html` shows you the same thing as one picture. Most messages fit, and the agent builds them straight away. Some bend a part or a rule, so the page and the drawing change first. A few would be hard to undo, such as where your customers' details live. Then you get one question, with what each answer would mean for you in a year.
- **Bring in who it needs.** A change of wording needs nobody. “Let them pay when they book” needs the solution architect, the software architect and the QA lead.
- **Build it, then check it.** A new color gets a look. A new price rule gets tried by hand and leaves a test behind. Anything with money, a login or a launch also goes to a second agent that hasn't seen the work.
- **Tell you.** You hear which stage it's in, what changed, what to try and what wasn't checked. Then there's one thing worth learning and one question.

If something you ask for will hurt later, the agent says so before it builds it, in two sentences, with what it would do instead. If you still want it your way, you get it, unless it would put other people at risk.

## The first version

```mermaid
flowchart LR
    A["It tells you what it understood and asks up to three things"] --> B["In about three minutes, the drawing"]
    B --> C["The research is in and the building starts"]
    C --> D["The main job works. You try it"]
    D --> E["The QA lead checks it while you play"]
    E --> F["It's ready"]
```

You aren't left waiting for a finished product. The times are what the page asks for, and nobody has measured them on this version yet.

- **Pre-sales** works out the trouble behind your request and the smallest thing that would end it. What's left for later goes on the drawing, so nothing is dropped without you knowing.
- **The trade expert** looks up how your job is done. It works out what you repeat by hand and who is let down when something slips, and fills `industry.md`.
- **The designer** makes the answer you came for the biggest thing on the screen. How it looks stays your call.
- **The two architects** choose the technology, split the product into parts and decide what each part keeps. [Here's what they argue about](#what-the-engineers-would-argue-about).
- **The QA lead** gets interrupted, presses twice, types nonsense and puts a mistake right a day later. Whatever turns up is fixed in one go.

## When you want your own AutoCAD

“Create an AutoCAD clone” is four words, but the people who draft all day have hundreds of habits. They type `L` and a length without looking at the screen. They expect a dimension to follow the wall it measures. A plan checker sends a drawing back when the text prints too small.

When you ask for your own version of a program people work in all day, the [trade expert](../rageship/references/trade-expert.md) learns the trade first. Each page has a part for products like this.

```mermaid
flowchart TD
    Ask["You name the product"] --> Draw["The drawing, with the one job it will do first"]
    Ask --> Work["Learn the work and who rejects it"]
    Ask --> Rivals["Study open products of the same kind"]
    Ask --> Tech["Test the technology on the hardest part"]
    Work --> Notes["industry.md holds about 20 checks"]
    Rivals --> Notes
    Draw --> Job
    Tech --> Job["One whole job, from an empty file to the finished page"]
    Notes --> Job
    Job --> Expert["A second agent switches from the product you named"]
    Expert --> Hand["Fix it, then hand it over with a list of what's missing"]
```

The aim is one job done properly instead of a thin copy of every menu. The product has its own name, look and code. In practice builds with an earlier copy it took two to two and a half times as long as asking without RageShip. When it's done, the reply says where it still falls short of the product you named. Only AI helpers will have tried it as an expert, so check your first real jobs against the program you use now.

## You can describe a feeling

> **You:** Make walking around feel more like a movie.
>
> **RageShip:** I tried warmer sunlight on the same walk first. The controls and camera are as they were, so you can see what the light changes.
>
> **You:** I love the light. The way the camera swings makes me sick. Keep the controls snappy.
>
> **RageShip:** I kept that light and steadied the camera while you walk. Try the same stairs again.

The agent's [first reading](../rageship/SKILL.md) was lighting. Changing one thing makes it easier to tell what you liked. A dislike covers the thing and the place you named, so the trailer can still have sweeping camera moves. Only you can say whether the walk feels right.

### When you can't picture it yet

> **You:** Our branches email me when they need to buy something. I honestly don't know what I want it to look like.
>
> **RageShip:** Here's the same list of requests in three layouts. I'd pick the first. Below them are two ideas that aren't built yet. Someone could answer for a manager who's away, and each branch could see what it has spent this month. Which layout feels right?

The agent uses the same real screen and entries in each layout, so you're [comparing the design](../rageship/references/designer.md) and nothing else. It marks the one it recommends. “None” is a fine answer. Picking a look doesn't settle a rule or approve a feature.

### Where will you play it?

Say you want to walk through an island at sunset and see the shadows move in the wind.

> **You:** On the computer by my TV. I want to pick up my controller and play even when the internet's out.
>
> **RageShip:** It's one path through the trees, and it runs on that computer with the internet off. I tried every menu with simulated controller presses, so try them once with yours. Does the sunset feel real?

You name the place and the agent picks the tools. “I want my friends to join me in Roblox” tells it where the game has to run. “I like the blocky look of Roblox” tells it about your taste.

Two copies on two devices don't share anything. If you want the same work on both, the agent [picks a way to share it](../rageship/references/solution-architect.md) and tells you what it costs and who could see it.

### What the engineers would argue about

Three salons share their stylists, and two clients keep getting booked into the same hour. You'd ask for one shared calendar. An engineer would ask other things. Can two phones save at the same moment? If the price of braids goes up in May, what happens to April's bookings? Where's the copy if the hosting company closes the account?

The two architects answer those before anything real is built, in three steps.

- **The stack.** It compares the simplest technology that could do the job with the strongest alternative, and tries out the one thing that has to work. Standard work goes to well-kept tools.
- **The big picture.** It names the parts, what each one owns and what still works when one fails.
- **The inside.** It decides what the product keeps, what must always be true and what later changes must never touch. April's bookings keep April's price.

You see the answers on the drawing, in plain words with the engineer's word in small print under each box. It says which choice would be hardest to change and what would mean you've outgrown it. Ask “why did you build it that way?” when you want the rest.

The reasons go in `architecture.md`, and one test fails if the parts start leaning on each other the wrong way. That's for the developer who takes over, or for your agent in six months.

## When a fix keeps missing

> **You:** You've changed the pen twice. My cartoon still freezes when I add a page. Leave the pen alone.
>
> **RageShip:** I added a blank page without drawing, and it still paused. The app was redrawing every little picture along the bottom. I'll leave the pen and update just the new picture.

Both fixes assumed the pen was slow. After a second miss, the [QA lead's page](../rageship/references/qa-lead.md) tells the agent to stop editing. It makes the fault happen on the version you saw, then writes down what both fixes took for granted and tries to prove that wrong. For something slow, it tells you the difference in seconds, or says it didn't help.

### When a bug comes back

> **You:** I drew a star on the copy, and now the first picture has a star too.

Suppose the two frames share one list of marks. Erasing the extra star would leave the next drawing at risk. The agent should give each copy its own marks and leave a check behind. Copy a blank frame and draw one dot. Only the copy should have it. That check has to fail on the broken version and pass on the fixed one.

## When the conversation changes direction

| What you say | What the agent does |
| --- | --- |
| “So they send the quote from the van… actually, just draft it there. Send it back at the office.” | Follows the newest clear correction. |
| “The dashboard is overwhelming.” | Asks itself whether there's too much on it or no clear next step, then shows you one thing changed. |
| “Swarm it.” | Uses up to three helpers on pieces that stand on their own and asks before using more. |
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

If she changes the 23 later, the agent asks [from which day](../rageship/references/software-architect.md) the new number counts and what happens to prints already sold. Until she answers, it leaves the past alone.

### When two wishes collide

> **You:** It has to work when the van has no signal. And everyone should see bookings the second they're made.
>
> **RageShip:** In the van it can do one of those. I built it so the crew can pencil a booking in. It shows as waiting until they're back online. The other way is to book only with a signal, and every booking is final. Which would your customers mind less?

The agent looks for a design that does both. When there isn't one, it shows you the difference on a real case and builds the one it recommends.

## When you want a login

If you ask for a login page, the first version should have [one that works](../rageship/references/solution-architect.md). How people sign in and who sees what is up to you.

Passwords go through a service or library that somebody maintains. You're told what it costs, and you get made-up accounts to try. If something isn't safe the way you asked, the agent says why in a sentence and builds a safer way to get it.

## Going back and going live

Ask to undo something and only that change goes. The entries you've made since should stay. If anything would be lost, the agent says so first.

Publishing waits for your yes to the version you tried.

> **RageShip:** Publish the Saturday page you just tried to your workshop site? Anyone with the link will be able to book.

You sign in, accept the terms and pay. The agent never asks for a password in the chat. Once the page is live, it [opens it](../rageship/references/devops.md) the way a customer would and does the main job.

## What the project remembers

A chat ends, or gets so long that your app condenses it. So what the team knows is kept [in the project](../rageship/references/project-memory.md), and each fact has one page.

| In `.rageship/` | What it holds | Who fills it |
| --- | --- | --- |
| `CONTEXT.md` | The map of which page each job needs, the stage, the open questions and what nobody has checked | The project manager |
| `product.md` | The trouble, the people, what's in this version and what you decided | Pre-sales, from you |
| `industry.md` | The rules of your trade, the odd cases, its words and what has to be on a bill or an offer | The trade expert |
| `architecture.md` | The technology, the parts, what's kept, who gets in and why | The solution architect |
| `engineering.md` | The best practices for this kind of product on this technology, and what went wrong here before | The software architect |

- **Every line changes what someone would build.** “Validate input” would fit any product, so it stays out. “A hire can end after midnight, so store the return time and not the day” belongs there.
- **Every line says where it came from.** You said it, a source with the date it was read, or a guess until you confirm it.
- **Pages get added when they're needed.** A clinic might have one for the law, and a robot one for its motors.

Outside the folder, a few lines in your project's own instructions send every agent to the map. `Drawing.html` is for you, and the README is for a developer. The next session can start there, and so can a developer who takes over.

## What the host provides

RageShip is only written instructions. The app you run your agent in decides which tools it can use and what that costs you. When the agent can't reach a real service, it uses a stand-in and says so.

The [design sources](sources.md) explain where the thinking came from.
