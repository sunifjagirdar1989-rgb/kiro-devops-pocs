#!/usr/bin/env bash
# Run guardrails on files changed vs a base ref (default origin/main).
set -euo pipefail
BASE="${1:-origin/main}"
cd "$(git rev-parse --show-toplevel)"
mapfile -t FILES < <(git diff --name-only "$BASE"... --diff-filter=ACM)
if [ "${#FILES[@]}" -eq 0 ]; then echo "No changed files."; exit 0; fi
python3 poc-02-kiro-hooks-pr-security/scripts/pr_guardrails.py "${FILES[@]}"
