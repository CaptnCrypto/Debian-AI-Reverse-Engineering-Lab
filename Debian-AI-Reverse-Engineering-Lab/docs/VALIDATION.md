# Validation and acceptance

Local/offline checks: Bash syntax and plan modes; Python synthetic Git archive, approval, tamper, symlink/traversal, reference-only, and client destination tests. The CI workflow runs only these offline checks, not a package install.

Remaining before a stable release: clean Debian 13 amd64 VM installation for each client option; check packages and pinned versions, review third-party licenses and digests, authenticate each agent interactively, confirm Ghidra plugin activation and loopback binding, test REA and each AI MCP client independently on demo, verify MobSF/ImHex UI and Playwright runtime, test reporting, restart and resume, review settings and logs, and verify no case data leaves the lab. Record results, errors, exact versions and fixes. Use only synthetic data. Do not advertise live Claude compatibility until independently demonstrated.
