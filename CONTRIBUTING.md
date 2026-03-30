# Contributing Checks

Thanks for helping make everyone more secure.

## Quick Start

1. Fork this repo
2. Create a new YAML file in the appropriate `checks/` subdirectory
3. Validate against `schema.json`
4. Open a PR

## Writing a Check

Every check is a single `.yaml` file. Use an existing check as a template.

### Required Fields

| Field | Description |
|---|---|
| `id` | Unique identifier (lowercase, underscores, e.g. `filevault`) |
| `title` | Human-readable name |
| `discussion` | Why this matters (plain language, not jargon) |
| `check.type` | `shell` for automated, `guided` for manual verification |
| `check.command` | Shell command (absolute paths required) |
| `result.integer` or `result.string` | Expected output for a passing check |
| `fix` | Step-by-step remediation instructions |
| `severity` | `critical`, `high`, `medium`, or `low` |
| `macOS` | Supported macOS versions |
| `protection.category` | One of: `encryption`, `system`, `system_ui`, `network`, `authentication`, `privacy`, `software`, `developer`, `browser`, `threat` |
| `protection.impact` | `critical`, `high`, `medium`, or `low` |
| `protection.tier` | `none` (no special permissions), `fullDiskAccess`, or `admin` |
| `protection.profiles` | Weight for each profile (0.0-1.0) |

### Command Rules

- Use **absolute paths** for all binaries (`/usr/bin/grep`, not `grep`)
- Commands run in a **read-only sandbox** — no file writes, no network
- Output should be a single value: an integer or a string like `pass`/`fail`/`warn`
- Keep commands fast (under 5 seconds)
- Test on a clean macOS install, not just your machine

### Guided Checks

For things that can't be automated (e.g., "do you use passkeys?"):

```yaml
check:
  type: guided
  question: "Have you enabled two-factor authentication on your Apple ID?"
  deeplink: "x-apple.systempreferences:com.apple.preferences.AppleIDPrefPane"
```

### Profile Weights

Set weights based on relevance to each user archetype:

- `everyday: 1.0` — essential for everyone
- `everyday: 0.0` — irrelevant (e.g., developer checks for non-developers)
- Values between 0 and 1 indicate partial relevance

## Validation

CI runs JSON Schema validation on every PR. To validate locally:

```bash
pip install jsonschema pyyaml
python validate.py
```

## Review Process

1. CI validates YAML against schema
2. Maintainer reviews the check logic and fix instructions
3. Community checks run sandboxed — no security audit needed for execution safety
4. Merged checks appear in the next Protection app update

## Code of Conduct

Be helpful. Write checks that protect people. Don't submit checks that shame users or create unnecessary fear.
