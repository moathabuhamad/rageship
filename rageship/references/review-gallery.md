# Review gallery

Use this when judging alternatives is easier by seeing or interacting than by reading.

- **Games / 3D:** Make a private comparison scene, never edit the live level to create the gallery. Spawn reviewed copies at labeled spots, with the same lighting, scale reference, initial camera, controls, and test path. Support a walk-through plus a predictable next/previous or reset shortcut where the engine supports it. For animations, synchronize timing and allow replay; for audio, level-match and allow solo/replay. Keep variants and source assets separately versioned. If a render or editor is unavailable, supply labeled screenshots or a manual setup and state the limitation.
- **Web or app:** Show side-by-side previews or a toggle with the same fixture data, viewport, state and interaction. Provide stable A/B labels, keyboard-accessible controls, and text descriptions. No real user data in previews. Keep private previews truly private.
- **Voice / accessibility:** State what each variant changes and where it is. Accept “show B again,” “what changed?”, “keep A,” “B with A's wheels,” and “none.” Work with screen readers by using semantic names and an equivalent list or keyboard path wherever supported. Avoid requiring visual cues or a spoken reply.
- **Evidence:** Tie each variant to its own revision and compare the same relevant metric (e.g. frame time, asset size, or page responsiveness). Flag visible tradeoffs without overriding aesthetic judgment.
- **Selection:** Record variant ID/revision, the creator's reason, and leave all other candidates unchanged. A mix is a new candidate. Promote only the accepted revision into the local working branch, then run checks on the integrated revision. Publication is a separate decision.
