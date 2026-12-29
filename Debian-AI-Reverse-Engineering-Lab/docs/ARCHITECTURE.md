# Architecture and files

The repository is the installer source. The installed lab lives in `~/re-lab`; AI clients run inside that VM as the normal user. Only reviewed integrations connect to the loopback Ghidra plugin. MobSF starts separately using its recorded image digest and binds host port 8000 to loopback.

| Path | Contents |
|---|---|
| `~/re-lab/env.sh` | Managed environment variables and tool PATH |
| `~/re-lab/tools/` | JDK, Ghidra, Node, npm and local binaries |
| `~/re-lab/downloads/` | Upstream release metadata and archives |
| `~/re-lab/.install-state/` | Stage checkpoints, image digest and plugin markers |
| `~/re-lab/projects/` | Ghidra demo and local analysis projects |
| `~/re-lab/training/` | Benign C sample and compiled binary |
| `~/re-lab/cases/demo/` | Originals, work, findings and reports directories |
| `~/re-lab/logs/` | Install logs, inventory and verification reports |
| `~/re-lab/skill-review/` | Staged skills, exact commit records and manifest |
| `~/re-lab/.agents/skills/` | Approved Codex project skills |
| `~/re-lab/.claude/skills/` | Separately approved Claude project skills |
| `~/.local/bin/` | User-level tool launchers |

No original evidence is collected automatically. The case layout is organizational, **not** a technical read-only mount or chain-of-custody enforcement system. Evidence protection is an analyst responsibility. AI access and network requirements are provider-dependent. Explicitly review any file or output transferred outside the VM.
