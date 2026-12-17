# Design and implementation sources

These sources explain the design choices behind [RageShip’s workflow](how-rageship-works.md). The agent researches the creator’s specific field and checks current primary guidance for each project. Offline work can use local evidence and provisional assumptions.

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
- [Roblox MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler)
- [Stripe Checkout fulfillment guidance](https://docs.stripe.com/checkout/fulfillment)

## Agent tools and project guidance

- [Claude Code Agent Teams](https://code.claude.com/docs/en/agent-teams)
- [Vercel Agent Skills](https://github.com/vercel-labs/agent-skills)
- [GitHub Spec Kit](https://github.com/github/spec-kit)

## Performance

- [Chrome DevTools Performance panel](https://developer.chrome.com/docs/devtools/performance/reference)
- [Lighthouse](https://developer.chrome.com/docs/devtools/lighthouse/)
- [Vercel's React best-practices skill](https://github.com/vercel-labs/agent-skills/blob/main/skills/react-best-practices/SKILL.md)
- [Lighthouse CI](https://github.com/GoogleChrome/lighthouse-ci)

## Project memory

- [OpenWiki](https://github.com/langchain-ai/openwiki)
- [Cline Memory Bank](https://github.com/cline/cline/blob/main/docs/best-practices/memory-bank.mdx)
- [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)

## Quality and release

- [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/)
- [NIST SSDF](https://csrc.nist.gov/pubs/sp/800/218/final)
- [Google's code review guide](https://google.github.io/eng-practices/review/reviewer/looking-for)
- [Google SRE's monitoring guidance](https://sre.google/sre-book/monitoring-distributed-systems/)

## Team handoff

- [original ADR guidance](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions)
- [Google SRE production readiness](https://sre.google/sre-book/evolving-sre-engagement-model/)

## Engineering checks

- The CI starter follows GitHub's [secure use guidance](https://docs.github.com/en/actions/reference/security/secure-use) and pins [checkout](https://github.com/actions/checkout/commit/d23441a48e516b6c34aea4fa41551a30e30af803) and the [Gitleaks archive](https://github.com/gitleaks/gitleaks/releases/tag/v8.30.1). Recheck both before adopting the starter.

- The [Django deployment checklist](https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/) and [framework security guide](https://docs.djangoproject.com/en/5.2/topics/security/) inform web defaults.
- OWASP covers [REST controls](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html), [SQL parameters](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html), [output handling](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html), [CSRF](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Request_Forgery_Prevention_Cheat_Sheet.html), [sessions](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html), [password storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) and [secret management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html).
- Use the relevant provider rules for [Supabase row-level policies](https://supabase.com/docs/guides/database/postgres/row-level-security), [Stripe webhooks](https://docs.stripe.com/webhooks) and [Roblox client and server responsibilities](https://create.roblox.com/docs/scripting/security/client-server-boundary).
- See [npm audit](https://docs.npmjs.com/cli/v11/commands/npm-audit/) for registry data disclosure, [pip-audit](https://github.com/pypa/pip-audit) for pinned inputs and [Gitleaks](https://github.com/gitleaks/gitleaks) for dedicated directory or history scanning.

## Deployments

- [Cloudflare Pages Direct Upload](https://developers.cloudflare.com/pages/get-started/direct-upload/) and [Render deployments](https://render.com/docs/deploys) cover static files and specific service revisions.
- Render documents [initial service creation](https://render.com/docs/web-services), [filesystem persistence](https://render.com/docs/disks) and [managed databases](https://render.com/docs/databases).
- [Roblox publishing](https://create.roblox.com/docs/production/publishing/publish-games-and-places) covers places and audience changes.
- [GitHub Releases](https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository) and [protected environments](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments) cover packaging and gated jobs.
