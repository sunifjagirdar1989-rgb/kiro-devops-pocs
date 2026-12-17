# POC 02 — Kiro hooks for PR review & security guardrails

AI agents are fast; guardrails must be deterministic. This POC pairs Kiro
agent hooks with plain scripts that any CI system can also run:

- `scripts/pr_guardrails.py` — scans changed files for likely secrets,
  world-open ingress, unpinned GitHub Actions, and TODO/FIXME without an
  issue reference. Exit code 1 = block, 0 = pass.
- `scripts/check_changed_files.sh` — shell wrapper for local/CI use.
- `.kiro/hooks/` — example hook definitions (adapt names/triggers to your
  Kiro version) that run the checks on save / before commit / on PR prep.
- `tests/` — unit tests proving the checks catch bad input and pass clean
  input. `examples/` contains intentionally bad + clean samples.

## Run it

```bash
python3 -m unittest discover -s tests -v
python3 scripts/pr_guardrails.py examples/clean.tf          # passes
python3 scripts/pr_guardrails.py examples/risky.tf          # blocks
git diff --name-only origin/main... | xargs python3 scripts/pr_guardrails.py
```

Design rule: the agent may *explain* a finding, but only a human waives it,
and the waiver is written down in the PR.
