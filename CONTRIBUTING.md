# Contributing to RageShip

What will a creator be able to do after your change? They should be able to describe the problem in their own words, try the result and decide what ships without managing the engineering. The [product guide](docs/how-rageship-works.md) has examples and the [technical reference](docs/technical-reference.md) explains the files.

If your change affects how RageShip behaves, send one example request, a follow-up that changes the work and what the creator could try. Use made-up examples and keep private project data out. For public copy or artwork, use the [brand kit](docs/brand.md).

The `rageship/` folder is one self-contained [Agent Skill](https://agentskills.io/specification).

- Put what most first versions need in [SKILL.md](rageship/SKILL.md). Put what only some jobs need in the playbook for that situation, under [references](rageship/references/).
- Link each playbook from the table in `SKILL.md` and nowhere else in the skill. Use plain inline Markdown links.
- Ship only Markdown. Keep maintenance tools outside the skill.
- Write instructions that work in any coding agent. Don't name a framework, database, engine, provider or hosting service, and don't set a default one.
- Use an industry example only when it shows a rule that applies anywhere.
- Keep `SKILL.md` under 500 lines.

Run `python3 scripts/validate.py` with Python 3.9+ and PyYAML. It checks packaging, metadata, the changelog version, local links and that `SKILL.md` links every playbook. Update the technical reference when you change what the skill loads or writes.

When you change how the agent behaves, run the affected [trials](https://github.com/moathabuhamad/rageship-evals) and record what happened, including results that don't favor RageShip.

Contributions use the [MIT license](LICENSE). Report vulnerabilities privately as described in [SECURITY.md](SECURITY.md).
