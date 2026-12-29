# Troubleshooting

| Problem | Checks and next step |
|---|---|
| Unsupported OS | Use Debian 13 amd64, not an Ubuntu or ARM host. `cat /etc/os-release`; `uname -m`. |
| Script refuses root | Run as a normal sudo-enabled account, not `sudo bash ...`. |
| Package/download fails | Read `~/re-lab/logs/`, confirm network and official release metadata; rerun, preserving checkpoints. Never bypass a failed checksum. |
| Agent not found | Source `~/re-lab/env.sh`; run `command -v codex` or `command -v claude`; rerun with correct `--agent`. |
| Claude or Codex cannot authenticate | Follow vendor prompts and confirm account entitlement; do not enter credentials into installer or share keys. |
| Skill not available | Run `--skills-list` for the desired agent. Review staged content, check upstream source and client-specific format. Do not blindly overwrite. |
| Ghidra MCP unavailable | Confirm correct pinned extension, GUI activation and loopback binding; check actual bridge help and vendor configuration. Never enable external binding. |
| MobSF unavailable | Check Docker service and recorded digest; use `re-lab-mobsf status`. Do not add users to the Docker group just to skip approval. |
| Checkpoint exists but tool is broken | Back up state and inspect specific failed component. Remove only that stage's marker after understanding the issue. |
| Verification fails | Treat failure as unresolved; review the generated verification log and do not assume full compatibility. |

No uninstall script is provided: the installer modifies APT packages, services, home directories and shell startup files. Use the pre-install VM snapshot for clean rollback or perform carefully reviewed component-specific removal. Do not delete `~/re-lab` if it contains cases or evidence.
