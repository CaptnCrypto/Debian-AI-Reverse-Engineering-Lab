# Contributing

Open an issue with Debian release, architecture, installer stage, relevant sanitized logs, expected behavior and reproduction steps. Do not attach case evidence, secrets or malicious samples. For changes, use a fresh branch; update documentation and add synthetic tests. Run `bash -n install-re-lab.sh` and `python3 test-import-skills.py`. Do not change pinned tool pairings or safety gates without a rationale, review and fresh isolated VM validation. No credential storage, sample execution or unattended external testing features. Maintainer review is required before merging.
