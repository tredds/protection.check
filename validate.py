#!/usr/bin/env python3
"""Validate all YAML check files against schema.json."""

import json
import sys
from pathlib import Path

import jsonschema
import yaml


def main():
    schema_path = Path("schema.json")
    checks_dir = Path("checks")
    profiles_dir = Path("profiles")

    with open(schema_path) as f:
        schema = json.load(f)

    errors = 0
    checked = 0
    ids_seen = set()

    for yaml_file in sorted(checks_dir.rglob("*.yaml")):
        checked += 1
        try:
            with open(yaml_file) as f:
                data = yaml.safe_load(f)

            if data is None:
                print(f"SKIP {yaml_file} (empty)")
                continue

            jsonschema.validate(data, schema)

            # Check for duplicate IDs
            check_id = data.get("id", "")
            if check_id in ids_seen:
                print(f"FAIL {yaml_file}: duplicate id '{check_id}'")
                errors += 1
            else:
                ids_seen.add(check_id)

            # Verify shell checks have commands
            check_type = data.get("check", {}).get("type", "")
            if check_type == "shell" and not data.get("check", {}).get("command"):
                print(f"FAIL {yaml_file}: shell check missing command")
                errors += 1

            # Verify guided checks have questions
            if check_type == "guided" and not data.get("check", {}).get("question"):
                print(f"FAIL {yaml_file}: guided check missing question")
                errors += 1

        except jsonschema.ValidationError as e:
            print(f"FAIL {yaml_file}: {e.message}")
            errors += 1
        except yaml.YAMLError as e:
            print(f"FAIL {yaml_file}: YAML parse error: {e}")
            errors += 1

    # Validate profiles exist
    for profile_name in ["everyday", "professional", "technical"]:
        profile_file = profiles_dir / f"{profile_name}.yaml"
        if not profile_file.exists():
            print(f"FAIL missing profile: {profile_file}")
            errors += 1
        else:
            checked += 1

    print(f"\n{checked} files checked, {errors} errors, {len(ids_seen)} unique check IDs")

    if errors > 0:
        sys.exit(1)

    print("All checks valid.")


if __name__ == "__main__":
    main()
