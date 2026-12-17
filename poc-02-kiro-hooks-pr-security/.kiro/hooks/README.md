# Hooks in this POC
- `pr-guardrails.json.example` — run checks on save for IaC/CI/Python files.
- Recommended second hook: on "prepare commit/PR", run
  `scripts/check_changed_files.sh` over the whole diff.
- Hooks advise and block; they never auto-fix security findings and never
  waive them. Waivers are human, written, and time-boxed.
