# Installed software and purpose

The table reflects actual install stages, not a claim that upstream packages installed successfully on every VM.

| Component | Installation source / version policy | Purpose |
|---|---|---|
| Debian base utilities, git, curl, wget, jq, unzip, compiler, file, binutils | Debian APT | Dependencies, source retrieval, metadata, compiling benign example, inspecting files |
| Python 3, pipx, uv | Debian APT and user pipx | Isolated Python tool environments |
| open-vm-tools / desktop | Debian APT | VMware guest integration; disable unsafe host sharing separately |
| Node.js 24.24.0 / npm | Official Node archive and published SHA256 list | JavaScript tool distribution in local prefix |
| Codex CLI | `@openai/codex` npm package, selected | Optional OpenAI terminal agent |
| Claude Code | `@anthropic-ai/claude-code` npm package, selected | Optional Anthropic terminal agent |
| REA | `rea-agents`, npm | Native/headless reverse-engineering workflow; verify provider compatibility |
| Temurin JDK 25 | Eclipse Adoptium metadata and checksum | Ghidra Java runtime |
| Ghidra 12.2 | NSA GitHub release and pinned SHA256 | Native binary disassembly, decompilation and projects |
| GhidraMCP 7.2.0 | bethington release extension and matching wheel | Local stdio bridge for reviewed GUI integrations |
| JADX | Official stable GitHub release | Android DEX/APK Java-like source inspection |
| Apktool | Debian APT | Android resource and Smali inspection |
| ADB | Debian APT | Authorized Android device interface; not automatically connected |
| Frida CLI | uv | Application instrumentation tooling; not used automatically |
| capa | Official Mandiant stable release | Static capability identification |
| FLOSS | Official Mandiant stable release | Static string extraction and decoding |
| YARA | Debian APT | Rule-based file classification |
| ImHex | User-level Flathub | Hexadecimal inspection and patterns |
| Docker | Debian `docker.io` | Runs the optional MobSF analysis dashboard; no Docker group granted |
| MobSF | Docker image, resolved to digest | Android/mobile assessment dashboard, loopback-only when launched |
| Wireshark / Tshark | Debian APT | Network packet capture file inspection; default non-root capture privilege disabled |
| mitmproxy | Debian APT | Authorized test proxy; no interception or CA installation automated |
| Reverse API Engineer | uv with `codex,manual` extras | API-related workflow tooling; manual operation preferred until provider tested |
| Playwright Chromium | Reverse API Engineer environment | Browser runtime, installed without contacting targets |
| LibreOffice Writer, python3-docx, ReportLab, pypdf, Poppler tools | Debian APT | Local Word/PDF reports and inspection |
| Skill importer and catalog | Included Python script, upstream Git repositories | Stage exact commits, hash contents, review and optionally install per AI client |

Licenses, third-party documentation and trust decisions remain with each publisher. The installer never intentionally runs untrusted samples or initiates target scanning. See [original revision notes](ORIGINAL-INSTALLER-NOTES.txt) for upstream links and original design history.
