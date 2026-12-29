# Debian AI Reverse Engineering Lab

**A reproducible, analyst-controlled Linux workstation for reverse engineering, digital forensics, static malware triage, Android application review, and offline network analysis.**

Maintained by [CaptnCrypto](https://github.com/CaptnCrypto). Preview release **0.2.0** (based on installer revision 2).

## What it does

One Bash installer prepares a dedicated Debian 13 amd64 virtual machine, installs specialist analysis tools, creates a consistent local workspace and benign training project, and optionally installs an AI terminal client. The local tools work without an AI subscription. The AI helps select tools, interpret results, document reproducible findings, and teach the analyst; it does not replace evidence review or make autonomous investigative decisions.

### Choose your AI

| Selection | Installation | Launch | Support status |
|---|---|---|---|
| OpenAI Codex | `--agent codex` (default) | `codex` | Original configuration workflow; live validation pending |
| Anthropic Claude Code | `--agent claude` | `claude` | New client selection, project instructions and skill paths; live integration pending |
| Both | `--agent both` | Either CLI | Separate authentication and configuration |
| No AI | `--agent none` | Use local tools directly | No AI CLI installation |

Claude Code and Codex subscriptions/credentials are separate. Ordinary web chat alone cannot directly operate the VM's local tools. No account password or API key is embedded in this repository.

## Architecture

```mermaid
flowchart TD
  A[Analyst] --> B[Codex CLI or Claude Code]
  A --> C[Local commands and GUI]
  B --> D[Project instructions and approved skills]
  B --> E[Reviewed Ghidra MCP bridge]
  B --> C
  E --> F[Ghidra 12.2 local GUI]
  C --> G[Static triage, APK, PCAP and file analysis]
  C --> H[MobSF local Docker dashboard]
  C --> I[REA headless analysis]
  G --> J[Local case findings and reports]
  F --> J
  I --> J
  H --> J
```

The VM is the primary isolation boundary. Docker is for MobSF, not a sandbox for executing hostile samples. The AI clients may send content to their remote providers; keep real evidence out of AI context unless expressly permitted.

## Quick start

**Host:** fresh Debian 13 x86-64 VM with XFCE, normal sudo-enabled user, at least 16 GB RAM recommended, 150–200 GB virtual disk. No operating system image is bundled. See [OS preparation](docs/INSTALLATION.md#prepare-the-vm) first.

After cloning this repository or unpacking its release ZIP, enter the project directory:

```bash
bash install-re-lab.sh --agent codex --plan
bash install-re-lab.sh --agent codex
```

For Claude Code instead:

```bash
bash install-re-lab.sh --agent claude --plan
bash install-re-lab.sh --agent claude
```

Run as a normal user, **not** with `sudo`. The script asks for confirmation and uses sudo for system changes. Review upstream downloads and skills carefully.

```bash
source ~/re-lab/env.sh
bash install-re-lab.sh --agent claude --check
bash install-re-lab.sh --agent claude --configure
```

Replace `claude` with `codex` if using Codex. Complete browser authentication and remaining GUI/configuration checks yourself. See [AI configuration](docs/AI-CLIENTS.md).

## Key components

- **Ghidra + matching GhidraMCP:** disassembly, decompilation, and optional local AI bridge.
- **REA:** local headless reverse-engineering workflow.
- **JADX, Apktool, MobSF, ADB, Frida:** Android and application analysis tools; live-device actions are not automated.
- **capa, FLOSS, YARA, ImHex:** static file capabilities, strings, signatures, and hexadecimal inspection.
- **Wireshark, Tshark, mitmproxy, Reverse API Engineer:** network captures and authorized API analysis; no interception or external testing is triggered.
- **Python, Node.js, JDK, Docker, uv, LibreOffice and PDF libraries:** tool runtimes, containers, and reporting.
- **Reviewed skill catalog:** staged from upstream repositories with commit and SHA-256 records and separate per-client approval.

[Full component inventory](docs/COMPONENTS.md) · [Installation guide](docs/INSTALLATION.md) · [Daily workflow](docs/USER-GUIDE.md) · [Architecture](docs/ARCHITECTURE.md) · [Troubleshooting](docs/TROUBLESHOOTING.md) · [Security policy](SECURITY.md) · [Release notes](CHANGELOG.md)

## Validation and limitations

Local tests use synthetic fixtures: bash syntax, CLI plan/argument checks and skill staging, approval, non-overwrite, hash and archive checks. No clean Debian VM installation, package downloads, provider login, GUI MCP handshake, or live integration test was performed for this release. See [validation](docs/VALIDATION.md).

Ubuntu is not a supported target for the installer; the OS is a separate prerequisite. ARM/Apple Silicon guests are not supported by this AMD64 build. Some tools use current upstream releases; availability may change. REA and Reverse API Engineer are not assumed to have native Claude integrations: use the manual CLI paths and verify any integration independently.

## Usage boundary

For authorized, lawful analysis only. Use working copies, preserve originals, verify results independently, and avoid sharing sensitive case data with remote AI. Do not run unknown samples on the workstation. This project does not establish evidentiary admissibility or provide an accredited forensic process.

## License

See [LICENSE-NOTICE.md](LICENSE-NOTICE.md). Maintainer must select a license before advertising the repository as open source. Third-party tools and skills remain governed by their own terms.
