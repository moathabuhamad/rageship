# What we've measured

An exploratory cold-handoff pilot compared RageShip v0.6.0 and no skill on two local-only projects. Separate AI reviewers received repository snapshots, not the builder conversation. The requested edit was the same within each pair.

| Requested edit | No skill | RageShip v0.6.0 | Independent browser checks |
| --- | ---: | ---: | ---: |
| Clear packed items in a web checklist | 30 s | 31 s | 9/9 each |
| Undo a move in a browser game | 35 s | 32 s | 10/10 each |

Both groups completed the edits without blocking questions. RageShip's handoff docs included numbered requirements, architecture decisions, revision-linked evidence, and recovery steps. The no-skill READMEs were sufficient for these small changes. Times run from the reviewer's first shell step to their passing verification and include tool delays.

There was one pair per project. The source differed between conditions, the reviewers were AI agents rather than human teams, and nobody rehearsed a production deployment. This pilot does not establish a speed advantage, code security, adoption, or production readiness. It did not test live voice or Roblox Studio. The [evaluation reference](../rageship/references/benchmark-plan.md) describes further comparisons.
