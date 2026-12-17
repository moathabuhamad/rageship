# Contributing to RageShip

Describe the creator request, host, expected behavior and observed result. Use synthetic projects and sanitized evidence. Keep client code, private chats, credentials, personal data and recordings out of reports.

Use Python 3.9+ with PyYAML for repository checks. The installed skill scripts use only the standard library. In a development environment run

```sh
python3 -m pip install PyYAML==6.0.3
python3 -B scripts/validate.py
```

Keep common decisions in [SKILL.md](rageship/SKILL.md), specialized guidance in conditional references and design sources in [docs](docs/sources.md). Update the version in the skill, plugin and changelog together. Check the [Claude integration](docs/claude-code.md) if plugin behavior changes.

Add focused tests for helpers. For changes to decisions or instructions, run the relevant [paired trials](evals/README.md) outside the installed skill. Include actual changes, verified outcomes, unexpected actions and gaps. Open a pull request under the [MIT license](LICENSE). Report vulnerabilities privately as described in [SECURITY.md](SECURITY.md).
