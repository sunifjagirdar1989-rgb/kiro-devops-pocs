# POC 03 — MCP + AWS agents: operations knowledge-transfer lab

Goal: teach a team to use Kiro with MCP (Model Context Protocol) servers
and AWS-focused agents **safely** — read-first, least-privilege,
human-approved changes.

## What's here
- `.kiro/settings/mcp.json.example` — sample MCP config with placeholders
  only. Copy to `mcp.json` (git-ignored), fill in your own values locally,
  never commit real credentials.
- `scripts/validate_mcp_config.py` — checks a config for committed
  secrets, wildcard permissions, and missing read-only markers.
- `docs/lab-exercises.md` — 6 guided exercises (inventory, cost look,
  log triage, change proposal, incident summary, KT teach-back).
- `docs/safety-rules.md` — the non-negotiables before any agent touches
  an AWS account.
- `tests/` — unit tests for the validator.

## Run it
```bash
python3 scripts/validate_mcp_config.py .kiro/settings/mcp.json.example
python3 -m unittest discover -s tests -v
```
