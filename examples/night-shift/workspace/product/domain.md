# Presenter cues · r1 · 2026-12-18
First local trial. I1 and I2 are creator requirements. The following interaction choices are provisional. Revisit with the presenter if cueing means staging the next item or if playout is requested.

- D1 (I1). While speaking, the host can wait, advance manually, or jump to make a segment current. Next follows the original order. Stop at the last cue. [Myriad 6](https://help.broadcastradio.com/support/solutions/articles/101000549648-playing-media-items-in-myriad-playout-6) supports both manual and automatic transitions. [DJB On Air](https://djbradio.com/support/manuals/djbradio/module_2_6_1_print.htm) also distinguishes staging an item from taking it immediately. This trial uses immediate changes on screen only. Interface and code design own clear labeling and limits.
- D2 (I1). A misclick may skip several segments. Restore the exact previous position on Undo. Choosing the current item changes nothing. Undo at the beginning is unavailable. Code design owns history, interface shows availability.
- D3 (I2). Only fictional cues in a single tab. The operator handles audio elsewhere. No broadcast connection, microphone, shared storage or remote resources. Reopening starts fresh. Architecture and security own local isolation.
- See ../state/checks.md by rule for replay evidence once available. Sources checked 2026-12-18 for vocabulary only.
