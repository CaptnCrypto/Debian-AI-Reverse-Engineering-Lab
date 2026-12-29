# Security and responsible disclosure

Use only on files, networks, devices and systems for which you have authorization. The intended workflow is static analysis and benign training. No targets or sample execution are automated. Isolate the VM, disable unnecessary host integrations, and keep evidence separate. Docker is not a complete isolation boundary for malware.

The installer obtains packages through APT, official releases and package registries. Some artifacts are pinned or checked using publisher-provided hashes; this is not equivalent to independent publisher signature verification. Missing release digests require interactive provenance review. Treat package install scripts and skill scripts as third-party code. The installer preserves existing agent instructions and requires per-skill approval. Do not run as root. Never disable approvals, expose MCP/MobSF beyond loopback, or commit secrets, evidence, real case reports, or machine-specific credentials.

Report suspected vulnerabilities privately to the maintainer via a GitHub private vulnerability report if enabled. Otherwise request an appropriate private contact without posting exploit data or sensitive evidence publicly. No service-level response commitment is made.
