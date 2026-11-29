#!/usr/bin/env python3
"""Cross-check the Claude plugin manifests.

Run by scripts/validate.sh, or directly:

    python3 scripts/check-plugin.py
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PLUGIN = ROOT / ".claude-plugin/plugin.json"
MARKETPLACE = ROOT / ".claude-plugin/marketplace.json"

errors = []

if not PLUGIN.exists():
    sys.exit(0)

plugin = json.loads(PLUGIN.read_text())
name = plugin.get("name", "")
version = plugin.get("version", "")

if not name:
    errors.append("plugin.json has no name")

parts = version.split(".")
if len(parts) != 3 or not all(part.isdigit() for part in parts):
    errors.append(f"plugin.json version {version!r} is not major.minor.patch")

if MARKETPLACE.exists():
    market = json.loads(MARKETPLACE.read_text())
    plugins = market.get("plugins") or []
    if not plugins:
        errors.append("marketplace.json lists no plugins")

    root_entries = [p for p in plugins if str(p.get("source", "")) in ("./", ".")]
    if not root_entries:
        errors.append("marketplace.json has no entry with source ./ for the plugin at the repo root")

    for entry in root_entries:
        if entry.get("name") != name:
            errors.append(
                f"marketplace entry {entry.get('name')!r} must match plugin.json name {name!r}"
            )

    for entry in plugins:
        source = entry.get("source")
        if isinstance(source, str) and source.startswith("./"):
            target = (ROOT / source).resolve()
            if not target.exists():
                errors.append(f"marketplace entry {entry.get('name')!r} points at missing path {source}")

    if not market.get("owner", {}).get("name"):
        errors.append("marketplace.json has no owner.name")

if errors:
    for error in errors:
        print(f"  FAIL {error}")
    sys.exit(1)

print(f"  plugin: {name} {version}, marketplace entry matches")
