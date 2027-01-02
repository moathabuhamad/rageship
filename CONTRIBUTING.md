# Contributing to RageShip

What will a creator be able to do after your change? They should be able to describe the problem in their own words, try the result and decide what ships without managing the engineering. The [product guide](docs/how-rageship-works.md) has examples and the [technical reference](docs/technical-reference.md) explains the files.

If your change affects how RageShip behaves, send one example request, a follow-up that changes the work and what the creator could try. Use made-up examples and keep private project data out. For public copy or artwork, use the [brand kit](docs/brand.md).

The `rageship/` folder is one self-contained [Agent Skill](https://agentskills.io/specification).

- Put what every message needs in [SKILL.md](rageship/SKILL.md), with the most important parts near the top. Some hosts keep only its first 5,000 tokens when a long chat is condensed. Put what one role needs on that role's page, under [references](rageship/references/).
- A role page starts with what that person leaves behind. If a new role wouldn't leave something a person or a test can check, add its work to a role that does.
- The pages in [assets/project-folder](rageship/assets/project-folder/) stay blank and fit any product. They ask for something. They never hold advice.
- Give each rule one home. Before you add a line, ask what the agent would do without it. If it would do the same, leave the line out.
- Write what to do, as a step the agent can take, and say why when it isn't obvious. Use a template or one good example for anything with a fixed shape.
- Link each page from `SKILL.md` and nowhere else in the skill. Use plain inline Markdown links.
- Ship only Markdown. Keep maintenance tools outside the skill.
- Write instructions that work in any coding agent. Don't name a framework, database, engine, provider or hosting service, and don't set a default one.
- Use an industry example only when it shows a rule that applies anywhere.
- Keep `SKILL.md` under 500 lines.
- If you change the drawing in `project-memory.md`, try it with two boxes and with nine, at phone and laptop width, in light and dark.

Run `python3 scripts/validate.py` with Python 3.9+ and PyYAML. It checks packaging, metadata, the changelog version, local links and that `SKILL.md` links every page. Update the technical reference when you change what the skill loads or writes.

When you change how the agent behaves, try it on a few requests with and without the change. Say in the pull request what you asked for and what happened, including results that don't favor RageShip. The maintainer's own test set is private.

Contributions use the [MIT license](LICENSE). Report vulnerabilities privately as described in [SECURITY.md](SECURITY.md).
