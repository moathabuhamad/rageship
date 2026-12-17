# Contributing to RageShip

Keep shared instructions in [SKILL.md](rageship/SKILL.md) and specialized guidance in the relevant reference. Describe the request and how your change helps. Use synthetic examples and keep private project data out of reports.

The portable skill is self-contained. For repository maintenance, use Python 3.9+ with PyYAML and run `python3 scripts/validate.py`. This checks package metadata, local links and the optional plugin's permission hooks. See the [Claude Code guide](docs/claude-code.md) for plugin changes.

Keep release versions consistent across the skill, plugin and changelog. Contributions use the [MIT license](LICENSE). Report vulnerabilities privately as described in [SECURITY.md](SECURITY.md).
