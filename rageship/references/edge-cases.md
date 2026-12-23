# Settle what each action does on a bad day

Most surprises come from an ordinary action meeting an ordinary disruption. People rarely mention these. A sweep done in your head gets forgotten in some of the actions, so write it down once the main action works and before you build the rest. Never show the creator the list.

## List the actions

Skip this for a toy that saves nothing. For a personal product, list only the actions that could lose work.

Write one row for each action that changes something, as a table the test reads, at the top of one test file. Include the quiet ones, such as undo, cancel, edit, settings and import. If a row serves nothing the creator asked for and no promise needs it, leave that action out of the product.

For each row, settle who may do it and every number in its rule. Then settle what happens in these situations. Most answers are the same for every row, because every change has one way in. Write those once at the top, and in each row only what differs. When everything you're building saves only on the computer it runs on, no answer can get lost, so skip the two “sent” situations.

- **Old screen.** They opened it, someone did something else to the same thing, then they saved.
- **Sent twice.** The answer got lost, so they sent it again.
- **Sent corrected.** The answer got lost, and they changed something before sending again.
- **Damaged.** One field is missing, the wrong kind or far too big.
- **Changed later.** Something behind it changed afterwards, such as a price, a date or one more person. What was worked out from it is worked out again, or says it's out of date. A new price or rule in the settings leaves alone what was already agreed or paid.
- **Taken back late.** Something else happened before it was undone. Nobody drops out of the record because of it.

Under the table, list what the product tells people as fact, such as a yes, a warning or a total. Give each a case where it should appear and a close one where it shouldn't.

## Turn the list into one check

Have that file run every row through every situation on one small day of data, without opening the screens, and compare everything they would show before and after.

- “Saved” when the change isn't there is a failure. So is a refusal for some other reason.
- An action the product offers that belongs in the table but isn't there is a failure.
- Where the screen says yes, do it and see it accepted. Where it warns, carry on and see the trouble arrive.

Read the conditions below once, for the whole product. Handle what the rows missed, take a sensible default or leave it out on purpose. Spend the effort where a miss would lose work, money, trust or access. Ask the creator only about facts of their world.

## Conditions

- **Amount.** None, exactly one, far more than expected. Zero, negative, the exact limit and just past it.
- **Meaning.** Unknown, not applicable and zero kept apart. A planned day that went by without a tick is unknown, so ask, and keep holding what was promised. Totals that match the parts shown. Units, currency and rounding stated.
- **Words.** Blank, very long, other scripts, emoji, text that looks like code or a formula, or one of the language's own names.
- **Names.** Two things sharing a name. One thing under two names. A link to something deleted. A record nobody owns.
- **Time.** A limit on how far back or ahead it looks, hiding something that matters. Midnight, month end, a clock change, another time zone, the exact deadline, events arriving out of order.
- **People.** Two at once. The same person in two windows. Someone who leaves, loses access or is away halfway through.
- **Repeats.** A double press, a retry after an unclear result, a job that runs twice or overlaps itself.
- **Interruptions.** Closed halfway, asleep, offline, storage full, an old answer arriving after a new one.
- **Incoming material.** Missing, half written, damaged, renamed fields, one bad entry among good ones, content that tries to give instructions.
- **Partial results.** Some sources loaded and others failed. Old information shown as current.
- **Change.** Edited after it was approved. Old data opened by a new version. Two places that disagree about one fact.
- **Undoing.** Deleted by mistake, reversed after others relied on it, restored on top of newer work.
- **Access.** A direct link, search, export or notification that shows more than the screen would.
- **Generated content.** An answer that is malformed, invented or confidently wrong. A consequential step taken without a person.

When a defect gets through and nothing here describes it, note the condition with the project's checks.
