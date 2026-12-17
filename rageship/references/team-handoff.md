# Hand this to my team

Provide a usable packet even when production work is incomplete. Keep it proportional to the product. Distinguish a draft, a packet with gaps, a verified production-path handoff and permission to publish.

1. Fill the [handoff index](../assets/templates/HANDOFF.md). Link runtime versions, locked dependencies, clean setup, build, tests, sample data, the actual entry point, code revision and branch. Use roles for access and ownership. Exclude credentials.
2. Include [portable project state](project-memory.md), requirements and acceptance IDs, accepted previews, design and accessibility decisions, interface and data-flow maps, licensing and significant [decisions](../assets/templates/ADR.md). Confirm records survive a clean checkout or are in the authorized packet.
3. Document CI, configuration names, provisioning, expected traffic and measured limits. Include monitoring, incident owner, staging, deployment, migrations, rollback and restore. For games include engine setup, server limits, assets and publishing ownership.
4. For full verification, have a fresh reviewer build from the packet without the old chat, replay acceptance and CI, explain an ADR, make an isolated tested edit and rehearse deploy and recovery on staging or an isolated equivalent. Record duration, gaps, questions and evidence. Keep untested steps explicit.
5. Fill the [manifest](../assets/templates/handoff-evidence.json). Use verified, failed, blocked, mocked or not_run. A verified row needs revision, reviewer, environment, relative evidence path and SHA-256 hex digest in `sha256`. Use small sanitized files. Export review checks the packet and proposed audience without sending anything.

Set `SKILL_DIR` to the absolute loaded skill directory, `PACKET` to the prepared folder and `REV` to the independently observed candidate.

```sh
python3 -B "$SKILL_DIR/scripts/check_handoff.py" "$PACKET/handoff-evidence.json" --revision "$REV" --artifacts "$PACKET"
```

Without the artifact option the check only compares declarations. Confirm artifact contents and recipient access manually. Full production-path verification needs all nine checks. A small project can be handed over with accurately described gaps. Sharing requires separate authorization.
