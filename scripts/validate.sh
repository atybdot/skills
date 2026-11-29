#!/usr/bin/env bash
# Check every skill in this repo before it is committed.
# Run from anywhere: ./scripts/validate.sh
set -uo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$root" || exit 1

fail=0
note() { printf '  %s\n' "$*"; }
bad() { printf '  FAIL %s\n' "$*"; fail=1; }

found=0

for dir in skills/*/; do
  [ -d "$dir" ] || continue
  name="$(basename "$dir")"
  file="${dir}SKILL.md"

  if [ ! -f "$file" ]; then
    bad "$name: missing SKILL.md"
    continue
  fi
  found=$((found + 1))

  if [ ! -f "${dir}README.md" ]; then
    bad "$name: missing README.md for people, and the root README is a list, not a description"
  fi

  # Frontmatter must open on line one and close on its own ---.
  first="$(head -n 1 "$file")"
  if [ "$first" != "---" ]; then
    bad "$name: SKILL.md must start with --- frontmatter"
    continue
  fi

  fm="$(awk 'NR==1{next} /^---[[:space:]]*$/{exit} {print}' "$file")"
  fm_name="$(printf '%s\n' "$fm" | sed -n 's/^name:[[:space:]]*//p' | head -n 1 | tr -d '\r')"
  fm_desc="$(printf '%s\n' "$fm" | sed -n 's/^description:[[:space:]]*//p' | head -n 1 | tr -d '\r')"

  [ -n "$fm_name" ] || bad "$name: frontmatter has no name"
  [ -n "$fm_desc" ] || bad "$name: frontmatter has no description"

  if [ -n "$fm_name" ] && [ "$fm_name" != "$name" ]; then
    bad "$name: frontmatter name is '$fm_name', must match the directory"
  fi

  if [ -n "$fm_name" ] && printf '%s' "$fm_name" | grep -qEv '^[a-z0-9]+(-[a-z0-9]+)*$'; then
    bad "$name: name must be lowercase words joined by hyphens"
  fi

  desc_len=$(printf '%s' "$fm_desc" | wc -c)
  if [ "$desc_len" -lt 40 ]; then
    bad "$name: description is too short to help an agent decide ($desc_len characters)"
  fi

  # Referenced files must exist, because agents follow these paths literally.
  while IFS= read -r ref; do
    [ -n "$ref" ] || continue
    for candidate in "${dir}${ref#./}" "${dir}references/${ref#references/}"; do
      [ -e "$candidate" ] && continue 2
    done
    bad "$name: SKILL.md refers to '$ref', which does not exist"
  done < <(grep -oE '(references|scripts)/[A-Za-z0-9._/-]+' "$file" | sort -u)

  note "$name: ok"
done

if [ "$found" -eq 0 ]; then
  bad "no skills found under skills/"
fi

# JSON files must parse.
while IFS= read -r json; do
  if command -v python3 >/dev/null 2>&1; then
    python3 -c 'import json,sys; json.load(open(sys.argv[1]))' "$json" 2>/dev/null \
      || bad "$json: invalid JSON"
  fi
done < <(find . -name '*.json' -not -path './.git/*' -not -path '*/node_modules/*' | sort)

# The Claude plugin manifest and the marketplace entry must agree.
if [ -f .claude-plugin/plugin.json ]; then
  python3 scripts/check-plugin.py || fail=1
fi

# Python and shell scripts must be syntactically valid.
while IFS= read -r py; do
  python3 -c 'import sys; compile(open(sys.argv[1]).read(), sys.argv[1], "exec")' "$py" 2>/dev/null \
    || bad "$py: Python syntax error"
done < <(find . -name '*.py' -not -path './.git/*' | sort)

while IFS= read -r sh; do
  bash -n "$sh" 2>/dev/null || bad "$sh: shell syntax error"
  [ -x "$sh" ] || note "warn $sh is not executable"
done < <(find . -name '*.sh' -not -path './.git/*' | sort)

if [ "$fail" -ne 0 ]; then
  printf '\nValidation failed.\n'
  exit 1
fi

printf '\nValidation passed: %d skill(s).\n' "$found"
