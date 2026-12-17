# Contributing to RageShip

Keep shared instructions in [SKILL.md](rageship/SKILL.md) and specialized guidance in the relevant reference. Describe the request and how your change helps. Use synthetic examples and keep private project data out of reports.

Keep one self-contained [Agent Skill](https://agentskills.io/specification) in `rageship/`. Use standard Markdown, relative links and host-independent instructions. The same directory must work across compatible hosts.

For repository maintenance, use Python 3.9+ with PyYAML and run `python3 scripts/validate.py`. This checks the single skill entry point, metadata, changelog version and local links. Contributions use the [MIT license](LICENSE). Report vulnerabilities privately as described in [SECURITY.md](SECURITY.md).
