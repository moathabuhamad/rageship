# Design and implementation sources

These sources informed [RageShip’s workflow](how-rageship-works.md). For each project, the agent researches the creator’s field and checks current primary sources. The skill leaves the framework, provider and host open, so the project guides cite the relevant vendor documentation. Offline, the agent works from local evidence and flags assumptions it still needs to check.

## Coordination

- [Team Topologies](https://teamtopologies.com/key-concepts)
- [Anthropic’s orchestrator–workers pattern](https://www.anthropic.com/research/building-effective-agents)
- [Scrum Guide](https://scrumguides.org/scrum-guide.html)
- [Azure Architecture Center’s domain analysis](https://learn.microsoft.com/en-us/azure/architecture/microservices/model/domain-analysis)

## Product guidance and creative control

- [Microsoft HAX guidance on interruption timing](https://www.microsoft.com/en-us/haxtoolkit/guideline/time-services-based-on-context/)
- [Shneiderman's direct manipulation](https://doi.org/10.1109/MC.1983.1654471)
- [Horvitz's mixed-initiative principles](https://www.microsoft.com/en-us/research/publication/principles-mixed-initiative-user-interfaces/)
- [Microsoft Research's human–AI interaction guidelines](https://www.microsoft.com/en-us/research/blog/guidelines-for-human-ai-interaction-design/)

## Designing the experience

- [GOV.UK Service Manual: user needs](https://www.gov.uk/service-manual/user-research/start-by-learning-user-needs)
- [Nielsen Norman Group usability heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/)
- [WCAG 2.2](https://www.w3.org/TR/WCAG22/)
- [W3C's radio group pattern](https://www.w3.org/WAI/ARIA/apg/patterns/radio/)

## Examples of industry and platform research

- [Collections Trust’s Spectrum 5.1 guidance on location and movement control](https://collectionstrust.org.uk/wp-content/uploads/2017/09/5-1-EN-03-Location-and-movement-control-print.pdf#page=2) informs the museum example in the technical guide.

## Agent tools and project guidance

- The [pstack playbooks](https://github.com/cursor/plugins/tree/6ddd43568b1b1629fa4a51a7e834324e8fae88eb/pstack/skills) informed how RageShip tests competing interpretations, challenges assumptions after repeated failures and prepares checks another session can repeat. RageShip runs independently.
- [Agent Skills specification](https://agentskills.io/specification) and [Anthropic's skill authoring guidance](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices). These inform the short entry point and direct links to playbooks.
- [Superpowers](https://github.com/obra/superpowers), [Spec Kit](https://github.com/github/spec-kit) and Vercel's [comparison of skills with project instructions](https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals). These informed the workspace kit and optional project pointer.
- [OpenAI's skill discovery and invocation guide](https://learn.chatgpt.com/docs/build-skills) and [Claude Code's skills guide](https://code.claude.com/docs/en/skills) describe how to find and invoke installed skills.
- [Claude Code Agent Teams](https://code.claude.com/docs/en/agent-teams)
- [Vercel Agent Skills](https://github.com/vercel-labs/agent-skills)

## Performance

- [Chrome DevTools Performance panel](https://developer.chrome.com/docs/devtools/performance/reference)
- [Lighthouse](https://developer.chrome.com/docs/devtools/lighthouse/)
- [Lighthouse CI](https://github.com/GoogleChrome/lighthouse-ci)

## Project memory

- [Interpretable Context Methodology](https://github.com/RinDig/Interpretable-Context-Methodology) and its [paper](https://arxiv.org/abs/2603.16021) by Jake Van Clief and David McDermott inspired the workspace layout. Each folder defines what to read, what to do and where to write the result. The agent opens files as needed and keeps each fact in one place. RageShip revisits earlier work when the creator changes direction, so it leaves out numbered pipeline stages.
- [OpenWiki](https://github.com/langchain-ai/openwiki)
- [Cline Memory Bank](https://github.com/cline/cline/blob/main/docs/best-practices/memory-bank.mdx)
- [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)

## Quality and release

- [StrongDM Software Factory](https://factory.strongdm.ai/) and [Simon Willison's account of it](https://simonwillison.net/2026/Feb/7/software-factory/). Source of held-back scenarios, the satisfaction count and stand-ins for outside services.
- [Harness engineering](https://openai.com/index/harness-engineering/) from OpenAI. Source of the short route file, plans kept in the repository and recurring cleanup.
- [Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) from Anthropic. Source of the resume routine and the rule against editing checks to pass.
- [Ralph](https://ghuntley.com/ralph/) by Geoffrey Huntley, [Beads](https://github.com/gastownhall/beads) and [Gas Town](https://github.com/gastownhall/gastown) by Steve Yegge, [Spec Kit](https://github.com/github/spec-kit) and the [BMAD Method](https://github.com/bmad-code-org/BMAD-METHOD). Sources of one unit at a time, blocked-by, writing state before work, clarification markers and builders stopping short of done.
- [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/)
- [NIST SSDF](https://csrc.nist.gov/pubs/sp/800/218/final)
- [Google's code review guide](https://google.github.io/eng-practices/review/reviewer/looking-for)
- [Google SRE's monitoring guidance](https://sre.google/sre-book/monitoring-distributed-systems/)

## Team handoff

- [original ADR guidance](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions)
- [Google SRE production readiness](https://sre.google/sre-book/evolving-sre-engagement-model/)

## Engineering checks

- GitHub’s [secure use guidance](https://docs.github.com/en/actions/reference/security/secure-use) covers permissions and dependency pinning for projects using Actions.
- OWASP covers [REST controls](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html), [SQL parameters](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html), [output handling](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html), [CSRF](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Request_Forgery_Prevention_Cheat_Sheet.html), [sessions](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html), [password storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) and [secret management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html).
