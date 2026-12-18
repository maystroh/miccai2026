# Agent setup

The skills are plain Markdown and the brain is a standard MCP server, so any agent that reads skills
and speaks MCP can use them. Build the brain first ([brain guide](../reports/miccai_brain/README.md#run)),
because most tools read `reports/miccai_brain/brain.sqlite`.

## Claude Code

Open Claude Code in the repo root. It picks up:

- `.mcp.json`, which registers the `miccai-brain` MCP server (`python -m src.miccai_brain serve`). Approve
  it when asked.
- `.claude/skills/` (miccai-brain, miccai-ideas, miccai-science, parsepdf), `.claude/agents/miccai-advisor.md`
  and the `/brain-help` and `/advisor` commands.

If `python` on your PATH is not the project's environment, register the server yourself:

```bash
claude mcp add miccai-brain -s local -- .venv/bin/python -m src.miccai_brain serve          # Linux/macOS
claude mcp add miccai-brain -s local -- .venv\Scripts\python.exe -m src.miccai_brain serve  # Windows
```

Check it with `/brain-help`.

## Codex

Add the server to `~/.codex/config.toml`, with `cwd` set to your clone:

```toml
[mcp_servers.miccai-brain]
command = "/path/to/miccai2026/.venv/bin/python"
args = ["-m", "src.miccai_brain", "serve"]
cwd = "/path/to/miccai2026"
startup_timeout_sec = 60
tool_timeout_sec = 120
```

The Codex skills are in [`.agents/skills/`](../.agents/skills): `miccai2026-brain`, `miccai2026-ideas`,
`miccai2026-advisor`, and the three paper-reasoning skills. Codex finds them when it runs in this repo. To
use them in other projects, ask Codex:

```text
Install the miccai2026 skills from https://github.com/maystroh/miccai2026/tree/main/.agents/skills for use across my projects.
```

## Claude Science and other agents

`miccai-science` is a thin adapter that tells Claude Science to use the MICCAI skills before its own
literature and analysis skills. For another agent, write a similar adapter rather than editing the core
skills, which stay agent-neutral on purpose ([why](MICCAI_SKILLS.md#what-is-here)).

## Without a brain

The paper-reasoning skills (`miccai2026-understand-paper-one-minute`, `-what-contribution-is-supported`,
`-experiment-that-changes-conclusion`) work on any paper URL or PDF and need no build:

```text
Use the miccai2026-understand-paper-one-minute skill on <paper URL or local path>.
```
