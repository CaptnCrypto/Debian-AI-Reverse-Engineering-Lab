# Installation guide

## Prepare the VM

1. Download a Debian 13 amd64 installation ISO from https://www.debian.org/distrib/ and verify it using Debian's published integrity instructions.
2. Create a dedicated x86-64 VM in VMware or a suitable hypervisor. Allocate 6–8 virtual CPUs, 16 GB RAM (more for large workloads), and 150–200 GB disk as a starting point. Use NAT during setup, avoid shared folders/clipboard for evidence, and do not bridge into a production network.
3. Install Debian 13 with XFCE, create your own regular user with sudo rights, and take a clean snapshot. No Debian or Ubuntu image is included with this repository. Ubuntu users should use a Debian guest for this installer; Ubuntu itself is not tested or accepted by the OS check.
4. Install basic prerequisites if they are missing: `sudo apt update && sudo apt install -y git unzip ca-certificates sudo` (run from a sudo-enabled account). Ensure secure internet access for upstream software during installation.
5. Obtain the repo through GitHub's Download ZIP, a tagged release archive, or clone the published repository once it exists. Extract it, open a terminal in the folder containing `install-re-lab.sh`, and review the script.

## Install

```bash
bash install-re-lab.sh --help
bash install-re-lab.sh --agent codex --plan
bash install-re-lab.sh --agent codex
```

Substitute `claude`, `both`, or `none` for the client choice. The default remains Codex for backward compatibility. The plan does not change the host. Installation does an APT full upgrade, so take a snapshot first. Do not run the script as root. The installer may need considerable time and internet access. It requests approval for downloads without verifiable published digests and for every skill activation. `--yes` skips the initial confirmation only; it does not bypass these reviews.

## Installation phases

1. APT base dependencies and full upgrade; system Docker and VMware guest services enabled.
2. Create `~/re-lab`, per-user tool locations, shell environment and `uv`.
3. Install pinned Node.js and REA; selected AI client packages are installed separately, if not already on PATH.
4. Install JDK 25 and pinned Ghidra 12.2. Install matching bethington GhidraMCP extension and Python bridge.
5. Install mobile and static triage tooling; add user-level Flathub for ImHex.
6. Pull MobSF Docker image and record its digest, but do not start a container.
7. Install Reverse API Engineer with Codex/manual extras and Playwright Chromium.
8. Compile and statically import a harmless C demo into Ghidra without running it.
9. Install report dependencies, stage candidate skills, offer per-skill reviewed activation, and write verification output.

## Verify and configure

```bash
source ~/re-lab/env.sh
bash install-re-lab.sh --agent claude --check
bash install-re-lab.sh --agent claude --configure
```

Choose the same agent value for `--check`; choose either individual client for `--configure`, even if both were installed. `--agent none --check` verifies base tooling without checking an AI. Complete authentication directly using the vendor prompts. See [AI-CLIENTS](AI-CLIENTS.md) for details.

## Existing revision 2 installs

Use the new installer from its folder, choose the desired provider, and rerun. Existing checkpoints remain in `~/re-lab/.install-state`; selected client installations have separate checkpoints. Existing Codex skills and settings are not removed. The original Node checkpoint name is retained deliberately. Back up your lab and existing instructions; use `--skills --agent claude` to review separately for Claude. Do not delete or overwrite case folders.

## Updating

All downloads are recorded where the prior installer supports it; selected npm package versions appear in logs. Updates upstream can change compatibility. Rerunning skips completed phases, not a full refresh. Review upstream releases, back up the lab, and repair specific stages only after inspecting logs and corresponding markers. Do not run arbitrary third-party scripts from a downloaded skill.
