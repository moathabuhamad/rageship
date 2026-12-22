# Contributing to RageShip

What will a creator be able to do after your change? They should be able to describe the problem in their own words, try the result and decide what to ship without managing the engineering. See the [product guide](docs/how-rageship-works.md) for examples and the [technical reference](docs/technical-reference.md) for the role of each file.

For changes to how RageShip makes decisions, include an example of a request and a follow-up that changes the work. Explain which industry practice matters, how the agent adapts its advice and which behavior a creator can try. For public copy or artwork, use the [brand kit](docs/brand.md).

Keep shared instructions in [SKILL.md](rageship/SKILL.md) and specialized guidance in the relevant reference. Describe the request and how your change helps. Use synthetic examples and keep private project data out of reports.

The `rageship/` folder contains one self-contained [Agent Skill](https://agentskills.io/specification).

- Ship only Markdown guidance and project notes. Use relative links and keep maintenance tools outside the installed skill.
- Write instructions that work across hosts. Leave the choice of tools to project research. Don't name a framework, database, engine, provider or hosting service in the skill, or set a default or fallback stack.
- Keep `SKILL.md` under 500 lines. Link each playbook from `SKILL.md` only.
- Define project records in the workspace kit. Keep technology names out of the templates.

Run `python3 scripts/validate.py` with Python 3.9+ and PyYAML to check packaging, metadata, the changelog version, local links and playbook routing. Use direct inline Markdown links in the entry point. Update the technical reference when you change what the skill loads, writes or requires.

When you change how the agent behaves, run the affected [trials](evals/README.md) and record what happened, including results that don't favor RageShip. Keep industry examples out of the playbooks unless they illustrate a rule that applies anywhere.

Contributions use the [MIT license](LICENSE). Report vulnerabilities privately as described in [SECURITY.md](SECURITY.md).
