# Publish on GitHub

Suggested repository: `CaptnCrypto/Debian-AI-Reverse-Engineering-Lab`. Description: AI-optional Debian reverse-engineering lab installer with Ghidra, mobile and static analysis tools, reviewed skills, and Codex/Claude Code support.

1. Review all files and confirm that you own or can publish the source. Choose and add a license if you want to grant open-source rights. Do not upload secrets, credentials, sample binaries, evidence, case logs, or the installed lab directory.
2. On GitHub, create an empty repository with the suggested name. Start private until a clean VM install and review are complete. Do not initialize with README or license if you are pushing these source files.
3. Unpack the release ZIP and enter the directory containing README.md.
4. Run these commands after creating your actual repository (replace the remote if using another name):

```bash
git init -b main
git add .
git status
git diff --cached --stat
git commit -m "Initial Debian AI RE Lab preview"
git remote add origin https://github.com/CaptnCrypto/Debian-AI-Reverse-Engineering-Lab.git
git push -u origin main
```

Authenticate via your own GitHub-approved method. Never paste tokens into repository files. Verify the rendered README, check the Actions run, and complete the clean Debian VM acceptance tests. When ready, create a release tag `v0.2.0` and mark it as a **pre-release** until validation is complete; use CHANGELOG.md as the release text. No repo has been created or pushed by this package.
