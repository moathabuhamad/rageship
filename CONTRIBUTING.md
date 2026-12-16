# Contributing to RageShip

Start with the behavior you want to improve. Include the prompt, host, the expected behavior, and what you observed. Use a synthetic project; do not attach client code, private chats, recordings, credentials, or personal data.

1. For a behavior change, update [the skill](rageship/SKILL.md) or the relevant reference. Put specialized guidance in a reference rather than expanding the main instructions.
2. Run `python3 scripts/validate.py` and add a focused test if you change a checker. For a workflow change, describe how you tried it and what remains unverified.
3. Open a pull request with the scope, test results, and any limits. Contributions are licensed under the repository's [MIT License](LICENSE).

Report vulnerabilities privately as described in [SECURITY.md](SECURITY.md).
