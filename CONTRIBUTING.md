# Contributing to RageShip

Start with a change a creator would notice. Can someone describe a problem in their own words, try the result and decide what to ship without managing the engineering? The [product guide](docs/how-rageship-works.md) describes the work behind that experience.

For changes to how RageShip makes decisions, include an example of a request and a follow-up that changes the work. Explain which industry practice matters, how the agent adapts its advice and which behavior a creator can try. For public copy or artwork, use the [brand kit](docs/brand.md).

Keep shared instructions in [SKILL.md](rageship/SKILL.md) and specialized guidance in the relevant reference. Describe the request and how your change helps. Use synthetic examples and keep private project data out of reports.

Keep one self-contained [Agent Skill](https://agentskills.io/specification) in `rageship/`. Ship only Markdown guidance and project notes. Use relative links and host-independent instructions. Keep repository maintenance tools outside the installed skill.

For repository maintenance, use Python 3.9+ with PyYAML and run `python3 scripts/validate.py`. This checks the single skill entry point, metadata, changelog version and local links. Contributions use the [MIT license](LICENSE). Report vulnerabilities privately as described in [SECURITY.md](SECURITY.md).
