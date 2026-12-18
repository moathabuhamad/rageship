# Night Shift, a radio cue board

A presenter wants a private board that shows the current segment and the next one. This example follows what happens when the first preview gets “late-night” only partly right.

## The two requests

> Make me a private little cue board for a live radio show. I want to see what’s on now and what’s next, move through a few made-up segments and undo a jump. Give it a late-night studio feel. Just for one laptop.

The [first brief](night-shift/first-brief.md) treats the atmosphere as provisional. Preview A showed a moon above a city.

> Keep this version. I like the colors and the dial. When I said late-night, I meant the dim light on a studio desk. Try it without the city and the moon. Leave Next and Undo exactly how they work.

The [revised brief](night-shift/workspace/product/brief.md) records that meaning for this cue board. Preview B used softly lit faders. The [current state](night-shift/workspace/state/now.md) still identifies A as the kept version. The creator has yet to judge B.

## Follow the work

| Record | What to look for |
| --- | --- |
| [Project route](night-shift/workspace/CONTEXT.md) and [domain rules](night-shift/workspace/product/domain.md) | The board controls what the presenter sees. It has no connection to a broadcast. |
| [Aspect map](night-shift/workspace/aspects/CONTEXT.md) | The visual preference changed. The navigation rules stayed at revision 1. |
| [Work unit](night-shift/workspace/work/001-board/CONTEXT.md) and [return report](night-shift/workspace/work/001-board/output/report.md) | The initial build returned with browser checks still to do. |
| [Strategy](night-shift/workspace/aspects/verification/strategy.md), [scenarios](night-shift/workspace/scenarios/scenarios.md) and [observations](night-shift/workspace/state/checks.md) | Compare both versions. Undo after a jump should restore the actual previous selection, even across several segments. |

## Provenance and limits

On 18 December 2026 a fresh Codex agent used a copy of RageShip 0.17.0 in an empty local project. The two creator messages above were scripted for this example. The second followed inspection of the first preview. The agent had public research access and local browser tooling. It worked alone without account access, installation, commits or publication.

`first-brief.md` is the brief from the saved copy of A. `workspace/` contains the final project's `.rageship/` Markdown files. These records were copied byte for byte. References to application files, tests, snapshots and local commands describe the temporary project. Those files are excluded from this repository.

The agent reported four scenarios passing on each version. The maintainer also replayed the same navigation sequence on both builds in offline Chromium. The agent used compact prose for the work contract and combined several practices in the aspect map. Its solo replay shared context with the build. This local run did not exercise independent scenario isolation, a live deployment, operations records or a real presenter's preference.

[Technical reference](../docs/technical-reference.md#how-intent-travels) · [Back to RageShip](../README.md)
