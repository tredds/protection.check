# Protection Checks

Open-source security check definitions for the [Protection](https://protection.dev) platform.

Every check is a single YAML file following the [NIST mSCP](https://github.com/usnistgov/macos_security) format with Protection extensions for threat-model-aware scoring.

## Structure

```
checks/              # Security check definitions
  authentication/    # Screen lock, passwords, admin accounts
  browser/           # Extensions, password storage
  developer/         # SSH, git, Docker, npm
  encryption/        # FileVault, Time Machine
  network/           # Firewall, sharing, DNS, AirDrop
  privacy/           # TCC permissions, analytics, tracking
  software/          # Updates, login items, password manager
  system/            # SIP, Gatekeeper, XProtect, updates
  system_ui/         # Terminal, wake behavior
  threat/            # Novel checks (passkeys, persistence, Apple ID)
profiles/            # Threat-model scoring profiles
schema.json          # JSON Schema for validation
```

## Check Format

```yaml
id: filevault
title: FileVault disk encryption
discussion: |
  FileVault encrypts your entire startup disk.
check:
  type: shell
  command: "/usr/sbin/diskutil info / | /usr/bin/grep -ci 'FileVault:.*Yes'"
result:
  integer: 1
fix: |
  1. Open System Settings > Privacy & Security > FileVault
  2. Click Turn On FileVault
severity: critical
macOS: ["14.0", "15.0", "26.0"]
references:
  cis:
    benchmark: ["5.1.1 (level 1)"]
protection:
  category: encryption
  impact: critical
  tier: none
  profiles:
    everyday: 1.0
    professional: 1.0
    technical: 1.0
  threat_context: |
    If your Mac is stolen, FileVault prevents data access.
  tags: [essential, physical-security]
```

## Profiles

Three threat-model profiles weight checks differently:

- **Everyday** — Personal use, browsing, email. Developer checks irrelevant.
- **Professional** — Remote work, freelance, small business.
- **Technical** — Developer, journalist, or high-risk user. All checks matter.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for how to submit new checks.

All community-contributed checks run in a read-only sandbox (`deny file-write*`, `deny network*`) — no code review risk.

## Execution Security

| Check Source | Execution | Access |
|---|---|---|
| Bundled (signed) | Unsandboxed | Full system (TCC, Apple Events) |
| Community (unsigned) | Sandboxed | Read-only filesystem, no network |

Signatures use Ed25519 (CryptoKit). The Protection app verifies signatures before execution.

## License

MIT. See [LICENSE](LICENSE).
