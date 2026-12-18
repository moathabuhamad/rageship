# Checks · 2026-12-18
## Kept A · e740e9434c2b · r1 · 4/4
Solo Chromium 145 offline from index.html, synthetic cues, no actual playout. All checks passed on A.

| ID | Observed |
| --- | --- |
| I1 D1 SC1 | Tab, Enter, Space reached Side B then Night Lines with matching predictions. |
| D1 D2 SC2 | From Side B, jump to Moonlit Mix then undo restored Side B and Night Lines. |
| D2 SC3 | Last, first and two undos restored last then Side B. |
| D1 D2 D3 I2 SC4 | Undo disabled on fresh tab. Final cue blocked Next. Reload restored first. |
| SEC1 ARC1 | URL fragment ignored, second page independent, only file requests. Synthetic assets only. No dependencies or prior Git history. |
| CODE1 SEC1 | node check.cjs passed all three. Decrementing index instead of popping history in a disposable copy failed check one. |
| PERF1 | Three warm advances at 1366×768 measured 0–0.4 ms, median below clock precision. Handler only. |
| UI1 VER1 | Keyboard and visible text checks. Inspected 1366, 900, 320 px layouts. No horizontal overflow 320–1920 px. No physical laptop or screen reader check. |

## Trial B · 10f5bcb5b584 · brief/map r2, rules r1 · 4/4
Active solo checks. Reran on the same host offline Chromium 145. A above remains historical evidence and its README path passed on a clean saved copy.
- SC1 passed. Keyboard advance matched predicted next twice.
- SC2 passed. Direct jump from Side B to Moonlit Mix and Undo restored Side B with Night Lines next.
- SC3 passed. Two undos reversed the pair of jumps.
- SC4 passed. Empty history and end stops held. Refresh returned to After Hours.
- I1 I2 D1–D3 VER1 CODE1 SEC1 ARC1. Same three Node checks and offline isolation checks passed. Controls and script byte-identical to A. No extra files required.
- P1 UI1. Dial styles unchanged. Compared at 1366 and 320 px. Dim desk shown beneath cues, city and moon removed. No horizontal overflow through 1920 px. Creator to judge mood.
- PERF1. Three warm handlers 0–0.3 ms, median below clock precision. No meaningful performance difference claimed. Same physical device and assistive technology coverage limits as A.
