# Optional Claude Code plugin

The portable `rageship/` directory works on its own. This plugin adds a read-only reviewer, a session reminder and a PreToolUse filter to Claude Code. The [manifest](../.claude-plugin/plugin.json) points at the same skill directory. Install one version per project to avoid duplicate discovery.

## Try it locally

Inspect [the hook configuration](../hooks/hooks.json), [filter](../hooks/guard.py) and [reviewer](../agents/reviewer.md). Use a trusted checkout. Python 3.9 or later must be on the host's PATH. From a disposable project run

```sh
claude --plugin-dir /absolute/path/to/rageship-repository
```

For installation from GitHub use the following Claude Code commands. Choose project scope when offered.

```text
/plugin marketplace add moathabuhamad/rageship
/plugin install rageship@rageship-tools
```

Check the plugin and hook listings in Claude Code. Invoke `/rageship:rageship` for the workflow. The coordinator can select `rageship:reviewer` for independent review of a named candidate. It supplies scoped files, relevant domain rules, sanitized evidence and expected behavior. The reviewer has Read, Grep and Glob. It cannot run tests or make changes. Enforce file access separately with the host.

## What changes during a session

While enabled the hooks apply across the session, even outside the skill.

- At SessionStart, the hook checks for regular files named `.rageship/now.md` and `.rageship/domain.md` under the working directory. It reminds the agent to read the available notes for project work and check the current state. Only fixed paths enter startup context. The hook skips symlinks and never injects file contents.
- Direct Read, Write, Edit and MultiEdit calls to selected credential paths such as .env, private keys and .npmrc receive a deny decision. The Bash filter also checks literal arguments such as `cat .env`. Sanitized .env.example files remain usable.
- Common push, publish, merge and deployment commands request a host permission decision. Examples include Fly, Firebase, Railway, Google Cloud, AWS S3, Supabase and GitHub CLI. The hook never returns an automatic allow. Review the exact build and destination before granting permission.
- The filter cannot interpret arbitrary shell programs, aliases, alternate tools, every credential name or remote automation. Host policies can affect prompts. A shell, search tool or missing Python runtime can leave gaps. Enforce least privilege, protected release jobs and separate credentials independently. Never rely on this filter for isolation.

To validate without installing, run `claude plugin validate . --strict --json` in the repository. The Python tests invoke the hook with synthetic tool events and inspect decisions without executing deployment commands. See the [Claude plugin manifest](https://code.claude.com/docs/en/plugins/manifest-reference), [marketplace format](https://code.claude.com/docs/en/plugins/marketplace-reference), [hook protocol](https://code.claude.com/docs/en/hooks) and [subagent tools](https://code.claude.com/docs/en/sub-agents).
