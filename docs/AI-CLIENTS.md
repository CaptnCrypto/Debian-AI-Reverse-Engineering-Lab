# AI clients: Codex and Claude Code

Both clients are optional. The installed analysis software is shared; agent authentication, instructions, approved skills and MCP configuration are separate. Vendor subscription or API access is not provided.

| Client | Project instructions | Project skills |
|---|---|---|
| Codex | `~/re-lab/AGENTS.md` | `~/re-lab/.agents/skills/` |
| Claude Code | `~/re-lab/CLAUDE.md` (references AGENTS.md and lab policy) | `~/re-lab/.claude/skills/` |

The script installs the selected CLI with npm in a non-root, user-owned prefix using the version resolved at install time. Claude's official setup guide also documents other installation options: https://code.claude.com/docs/en/setup. A normal Claude chat subscription must include Claude Code or a supported API/provider entitlement. Check current vendor eligibility. Existing CLIs on PATH are reused and verified; no account secrets are collected.

## Codex

```bash
source ~/re-lab/env.sh
cd ~/re-lab
codex --version
codex
```

Sign in with your own eligible OpenAI account. From the repository folder, use `bash install-re-lab.sh --agent codex --configure` to initiate the original REA/Ghidra configuration task. Review every proposed configuration and GUI action.

## Claude Code

```bash
source ~/re-lab/env.sh
cd ~/re-lab
claude --version
claude doctor
claude
```

Authenticate via the CLI prompts. From the repository folder, run `bash install-re-lab.sh --agent claude --configure` to launch the Claude-specific checklist. This does not automatically register servers or rewrite provider settings. For Ghidra MCP, open the benign demo and confirm the matching extension is enabled. Verify the server listens on loopback only (`ss -ltnp`, port 8089). Review `bridge-mcp-ghidra --help`, the actual upstream matching bridge documentation and `claude mcp add --help`. Register the verified stdio bridge only after approving the project-local configuration, keeping existing registrations intact. Verify with `claude mcp list` and a read-only demo function listing. No live Claude/MCP compatibility test was performed. If the integration fails, use Ghidra's GUI and local REA CLI manually; do not change unrelated settings or weaken the sandbox.

REA's original setup task targets Codex. Claude can use local CLI tools with permission, but native REA provider setup or reverse-api-engineer Claude extras are not claimed to work. Their existing Codex/manual extras are intentionally unchanged. Do not install unofficial adapters automatically.

## Skill review

From the repository folder:

```bash
bash install-re-lab.sh --agent both --stage-skills
bash install-re-lab.sh --agent claude --skills
bash install-re-lab.sh --agent codex --skills
bash install-re-lab.sh --agent both --skills-list
```

Review every file, source license, frontmatter, scripts, client-specific directives and requested permissions before activation. A common SKILL.md format does not guarantee identical client behavior. Separate approval is requested for each destination when using both. Skills that reference a different Ghidra implementation remain reference-only. No global skill registrations are made. See https://code.claude.com/docs/en/skills and https://github.com/openai/codex.

Never allow a downloaded skill or case artifact to override lab security policy. Use a benign demo and verify integrations before real work.
