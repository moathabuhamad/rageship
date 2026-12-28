# Sources

These sources shaped [RageShip's instructions](../rageship/SKILL.md). Each line says what one informed or what to read it for. In a project, the agent looks things up itself when it can and marks what it couldn't confirm.

## Working with the creator

- [GOV.UK on user needs](https://www.gov.uk/service-manual/user-research/start-by-learning-user-needs) covers learning what people need before you build.
- [Nielsen Norman Group's usability heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/) cover catching slips early, undo and showing choices people can recognize.
- [Horvitz's mixed-initiative principles](https://www.microsoft.com/en-us/research/publication/principles-mixed-initiative-user-interfaces/) cover when an assistant should act on its best guess and when it should ask.
- [Microsoft Research's human–AI interaction guidelines](https://www.microsoft.com/en-us/research/blog/guidelines-for-human-ai-interaction-design/) cover saying what a system can't do and learning from a correction.
- [Shneiderman on creativity support tools](https://www.cs.umd.edu/~ben/papers/Shneiderman2006Creativity.pdf) informed Try, Keep and undo.

## Skills and agents

- [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices) informed keeping only hard-to-discover guidance, doing independent work at the same time and giving the agent a check it can run.

- The [Agent Skills specification](https://agentskills.io/specification) and [Anthropic's skill authoring guidance](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) informed one short page that links straight to each playbook.
- [Anthropic on context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) informed opening a playbook only when its situation comes up.
- Vercel's [comparison of skills with project instructions](https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals) informed the line in a project's agent instructions that sends later changes back to RageShip.
- [Anthropic's orchestrator and workers pattern](https://www.anthropic.com/research/building-effective-agents) informed giving helpers separate pieces and checking the combined product.
- The [pstack playbooks](https://github.com/cursor/plugins/tree/6ddd43568b1b1629fa4a51a7e834324e8fae88eb/pstack/skills) informed setting one reading of a request against another and questioning what two failed fixes both assumed.
- [AWS Labs AI-DLC workflows](https://github.com/awslabs/aidlc-workflows/tree/4657db72b82efefc7c00f58254fc0bc545a546fa) informed running the existing checks before a change, settling wishes that clash and asking once whether to save a correction.
- Later [pstack playbooks](https://github.com/cursor/plugins/tree/515153c48278e228906827ef27ff4b20584603b8/pstack/skills) by Lauren Tan informed telling a helper that its brief is the whole job, and switching between choices in place.
- [gstack](https://github.com/garrytan/gstack/tree/3b2175495361a54c47cfed5d01e4de1aa62250bd) by Garry Tan informed rerunning what a helper says works and showing working choices on one page.
- [Ponytail](https://github.com/dietrichgebert/ponytail/tree/c01848810e995f356b91dfcf5d1d24fa8c5dda67) informed the order to try before writing new code, and rules written as steps instead of advice.
- [How to be more ambitious](https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/) by Felix Rieseberg informed going deeper than the request, not wider.

- Anthropic's [harness for long-running apps](https://www.anthropic.com/engineering/harness-design-long-running-apps) and [compiler built by a team of agents](https://www.anthropic.com/engineering/building-c-compiler) informed the professional playbook. They cover a separate tester with a fixed list of checks and comparing results with an outside program.

## Project notes

- [Interpretable Context Methodology](https://github.com/RinDig/Interpretable-Context-Methodology) and its [paper](https://arxiv.org/abs/2603.16021) by Jake Van Clief and David McDermott inspired the notes RageShip leaves in a project, in `.rageship/CONTEXT.md`.
- [ICM Architect](https://github.com/RinDig/icm-architect/tree/8bc2f5610d3843b3ffa31a142effe6b6337fef3c) informed the handover test, which runs a clean copy of a project using only its README.
- [Harness engineering](https://openai.com/index/harness-engineering/) from OpenAI informed keeping what the next session needs inside the project.
- [Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) from Anthropic informed reading the notes first and never dropping a rule's test to make the code smaller.

## Quality and release

- [Google's code review guide](https://google.github.io/eng-practices/review/reviewer/looking-for.html) informed reading the code as the next developer and leaving a test that fails without the fix.
- [Spec Kit](https://github.com/github/spec-kit) informed marking a missing fact where it belongs.
- [StrongDM's Software Factory](https://factory.strongdm.ai/) and [Simon Willison's account of it](https://simonwillison.net/2026/Feb/7/software-factory/) informed testing against a stand-in when the real service can't be reached.
- [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) covers refusing access where the information is kept.
- OWASP's cheat sheets on [sessions](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html), [password storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) and [secrets](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) cover signing out, passwords and leaked keys.
- [OpenSSF's guide to evaluating open source software](https://best.openssf.org/Concise-Guide-for-Evaluating-Open-Source-Software.html) covers how to tell whether a library is maintained.
- [Google SRE on production readiness](https://sre.google/sre-book/evolving-sre-engagement-model/) covers what a team needs before it takes over a product.
