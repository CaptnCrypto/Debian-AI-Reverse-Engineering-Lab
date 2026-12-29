# Everyday operation

1. Start the dedicated VM. Source the environment: `source ~/re-lab/env.sh`.
2. Start Ghidra with `re-lab-ghidra`; open the demo at `~/re-lab/projects/RELabDemo.gpr`. Practice with the provided benign training file first.
3. Start the desired optional agent in `~/re-lab` (`codex` or `claude`). Ask it to describe and verify local tools before any analysis. Keep default approval protections; never use unrestricted permissions to avoid prompts.
4. For a new authorized case, use approved evidence-preservation procedures. Store originals separately and work on verified copies. For each finding document tool version, command, hash, offset/address, artifact, observation, interpretation, confidence, limits, and review status.
5. For the harmless demo only, request: "Identify the training file type and hash, inspect its embedded strings without execution, explain the findings and save a report. Do not contact external services or read case evidence." Review proposed operations.
6. Use the relevant local tool: Ghidra for binaries, JADX or Apktool for authorized APK copies, ImHex for bytes, or Wireshark/Tshark for existing authorized packet captures. For real data, review whether exposure to remote models is permitted before invoking an agent.
7. Optional MobSF GUI: `re-lab-mobsf start`, browse to `http://127.0.0.1:8000` within the guest, follow official authentication guidance. Export reports before stopping the ephemeral container with `re-lab-mobsf stop` in another terminal. Do not expose it publicly.
8. Review all outputs independently and export local PDF/Word as needed. Secure reports and logs, which may contain sensitive data. Never commit case materials to GitHub.
