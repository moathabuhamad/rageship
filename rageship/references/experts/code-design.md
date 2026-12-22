# Expert: code design

Good code makes the next change small, safe and easy to find. Write the least code that keeps the promises. A first version usually fits in about two thousand lines, checks included. When it's heading past that, find what the job doesn't need or what's written twice.

## Set the standard first

Follow the project's own conventions. For a new project of several files, set up the usual formatter and linter for the language before writing most of the code. Turn on a limit for complexity. Add type checking when the language has it. One command formats, lints, builds and tests. Declare every tool it needs. Look up the maintainers' current guidance for whatever you're least sure of.

## Put each thing in one place

Rules, storage and screens are usually enough parts for a first version. Add another only when something uses it now.

- **Rules are plain functions.** They take the facts, the settings and the time, and return an answer. They run without screens, storage or a network. Every path asks them. Screens show the answer and never work it out again.
- **Storage only keeps facts.** It adds, replaces and lists records. It may filter by a plain fact, such as an owner or a range of dates. It never decides what counts, what's due or what's allowed.
- **Give a rule the facts behind the question, not one answer worked out elsewhere.** A rule handed only the latest record can't later look at two.
- **Think one change ahead.** Picture a rule that needs something it doesn't use yet, such as what happened last week or who is asking. It should touch the rule, the call that hands it the facts and the words on screen. If storage would change too, fix the shape now.
- **Work out the current state from recorded facts,** in one function that returns one named state. Flags that several places must reset will drift apart.
- **Every change has one way in.** The shared safeguards live there: who may do it, whether the screen was old, whether it was sent before and whether anything is damaged. Each action holds only its own rule. A safeguard copied into each action gets forgotten in some.
- **One undo for everything.** Keep what was saved before the last change and offer to go back to it. That replaces a reversing action for each kind of change. When several people share the data, put back only what that change touched.
- **One form for adding and correcting** the same thing.
- **Say each thing once.** That covers the list of operations, each kind of input such as money or dates, and each limit. Screens take limits and their wording from the rule.
- **Keep practice things together.** Sample people, sample data, looks and the choices page sit in one folder. Delete it and the product still runs.

## Write it to be read

- Name things in the creator's words. Give each function one job. Loading, deciding and drawing are three.
- Keep code beside the one screen or step that uses it until a second one needs it. Don't split files just to have more of them.
- Prefer the platform's own facilities to a new dependency or a hand-made version.
- Refuse wrong input at the edge and say why. Never shorten or guess. One bad request must not stop the product for everyone. Log the cause without private data.
- Comment the reason a reader couldn't guess. State a rule in words. Keep note codes out of code, test names and messages.
- A silenced warning needs a written reason.

## Test what people rely on

Keep two sets. The quick one covers rules, saving and requests, and finishes in seconds. Run it after each change. The screen one follows each main task once and presses every control that changes something. Run it when the screens settle and again after the last fix.

- Take the expected result from what the creator asked for, never from the code.
- Try each number in a rule at its limit and one step past it, each kind of person and each exception.
- For anything shared, booked or counted, run random valid actions from a saved seed, including undo and screens opened several steps ago. After each one, check that the main promise still holds.
- After a save, reopen and compare.
- Wait for what a person would see, never for a fixed time. Give every wait an end.
- A test that can't fail isn't a check. One that fails at random soon gets ignored.
