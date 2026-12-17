#!/usr/bin/env python3
"""Validate an MCP config example: no secrets, no wildcards, read-first.

Usage: validate_mcp_config.py CONFIG.json
Exit 0 = ok, 1 = problems, 2 = usage/IO error.
"""
import json, re, sys
from pathlib import Path

SECRET_RE = re.compile(r"(AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----|(?i:secret|password|token)\s*[:=]\s*[^<\s][^\s]{7,})")

def validate(data):
    problems = []
    text = json.dumps(data)
    if SECRET_RE.search(text):
        problems.append("possible committed secret found")
    servers = data.get("mcpServers")
    if not isinstance(servers, dict) or not servers:
        return problems + ["mcpServers missing or empty"]
    for name, srv in servers.items():
        if not isinstance(srv, dict):
            problems.append(f"{name}: server entry must be an object"); continue
        for tool in srv.get("autoApprove", []) or []:
            if tool.strip() in ("*", "all"):
                problems.append(f"{name}: wildcard autoApprove is not allowed")
        env = srv.get("env", {}) or {}
        for key, val in env.items():
            if "KEY" in key.upper() and val and not str(val).startswith("<"):
                problems.append(f"{name}: env {key} looks like a real credential")
    return problems

def main(argv):
    if len(argv) != 2:
        print(__doc__.strip()); return 2
    try:
        data = json.loads(Path(argv[1]).read_text())
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}"); return 2
    problems = validate(data)
    for p in problems: print(f"PROBLEM: {p}")
    if problems: return 1
    print("OK: MCP config passes safety checks (still review before use).")
    return 0

if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
