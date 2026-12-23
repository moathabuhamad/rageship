# Expert: software architecture

## Protect saved work

- Choose the one true copy of the data and list everything that can write to it, including a second window. Two separate copies can't show that people share something.
- Give each record a number that goes up with every change, and send back the one the person opened. For one person, one number for everything is enough. If it has changed since, refuse the save, keep what was typed and show what's there now. Do this once, in the one way in. This covers settings too.
- Check the rules on the combined result and save it in one indivisible step. Checking first and writing later lets both saves through.
- Record what moved, such as two more or one fewer, instead of a new total.
- When saves travel to another computer, give each action its own ID so a retry counts once. If the contents differ from the first try, treat it as a correction or refuse it. Never report it as saved and drop it.
- Undo everything the action changed, as a new change, so the number still goes up. Refuse if someone has built on it since.
- Read a replacement or import separately. A replacement goes in whole or not at all. From a list they type or paste, the clear lines go in together and the unclear ones stay in the box. Bad input leaves content and undo history alone.
- Mark saved data with a format version. When it's read, check that and the main lists, not every field. If it can't be read, say so once. Never show it as empty or write over it. When the format changes, open real content saved by the earlier version.
- When a save fails, keep what was typed, say it isn't saved and offer another try.

## Write it down

The README holds how it's built for a first version, as the workspace playbook describes. When that outgrows a screen, move it to the one-page [overview](../../assets/workspace/aspects/architecture/overview.md). If the project already describes its architecture somewhere, update that instead. Check it against the code before Keep.

For parts that change separately or outside consumers, keep the [contract register](../../assets/workspace/aspects/architecture/contracts.md).

## When the shape has to change

Move a rule with several writers to one owner and check every path into it. A shop and a fair selling the same print must claim it through the same operation. Agree on interfaces, units and failure behavior before anyone builds in parallel. Record a choice that's costly to reverse.
