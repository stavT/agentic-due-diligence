#!/usr/bin/env bash
# Check a finished diligence report for the output contract in AGENTS.md.
# Usage: scripts/check-report.sh path/to/report.md
set -euo pipefail

file="${1:-}"
if [[ -z "$file" || ! -f "$file" ]]; then
  echo "usage: scripts/check-report.sh <report.md>" >&2
  exit 2
fi

missing=0
for h in "Run header" "Leads from the requester" "Entity lock" "Evidence log" "Findings by phase" "Red flags" "Green flags" "Gaps" "Verdict"; do
  if ! grep -q "$h" "$file"; then
    echo "missing section: $h"
    missing=1
  fi
done

if ! grep -Eq "verified|company-claimed|secondary|unverified" "$file"; then
  echo "missing confidence labels"
  missing=1
fi

if ! grep -Eq "not found" "$file"; then
  echo "missing an explicit not-found (gaps or empty searches)"
  missing=1
fi

if ! grep -Eq "Verdict \((hire|invest|partner)\): (apply|backup|pass|invest|watch|partner) —" "$file"; then
  echo "missing one-line verdict (Verdict (mode): word — reason)"
  missing=1
fi

if [[ "$missing" -eq 0 ]]; then
  echo "ok: $file"
fi
exit "$missing"
