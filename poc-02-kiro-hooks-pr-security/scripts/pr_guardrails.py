#!/usr/bin/env python3
"""Deterministic PR guardrails: secrets, risky IaC, unpinned actions.

Usage: pr_guardrails.py FILE [FILE...]
Exit 0 = pass, 1 = findings (block), 2 = usage/IO error.
"""
import re
import sys
from pathlib import Path

SECRET_PATTERNS = [
    ("AWS access key id", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("private key block", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
    ("hard-coded password", re.compile(r"""(?i)\b(password|passwd|secret|api[_-]?key)\s*[:=]\s*["'][^"'\s]{8,}["']""")),
    ("bearer token", re.compile(r"(?i)\bbearer\s+[A-Za-z0-9._\-]{20,}")),
]
RISKY_PATTERNS = [
    ("world-open CIDR 0.0.0.0/0 (review: only routes/NAT should use it)",
     re.compile(r"0\.0\.0\.0/0")),
    ("unpinned GitHub Action (pin to a full commit SHA)",
     re.compile(r"uses:\s*[\w.-]+/[\w.-]+@(?![0-9a-f]{40}\b)[\w.-]+")),
    ("TODO/FIXME without issue reference",
     re.compile(r"\b(TODO|FIXME)\b(?!\s*\(#\d+\))")),
]
# Lines where 0.0.0.0/0 is expected: route tables.
ROUTE_HINT = re.compile(r"(route|cidr_block\s*=\s*\"0\.0\.0\.0/0\"\s*$|nat|gateway)", re.I)

def scan_text(text, filename="<text>"):
    findings = []
    for lineno, line in enumerate(text.splitlines(), 1):
        for label, pat in SECRET_PATTERNS:
            if pat.search(line):
                findings.append((filename, lineno, "SECRET", label))
        for label, pat in RISKY_PATTERNS:
            if pat.search(line):
                if "0.0.0.0/0" in label and ROUTE_HINT.search(line) and "ingress" not in line.lower():
                    continue
                findings.append((filename, lineno, "RISK", label))
    return findings

def scan_file(path):
    return scan_text(Path(path).read_text(errors="ignore"), str(path))

def main(argv):
    if len(argv) < 2:
        print(__doc__.strip()); return 2
    all_findings = []
    for name in argv[1:]:
        try:
            all_findings += scan_file(name)
        except OSError as exc:
            print(f"ERROR: cannot read {name}: {exc}"); return 2
    for filename, lineno, kind, label in all_findings:
        print(f"{kind}: {filename}:{lineno}: {label}")
    if all_findings:
        print(f"\nBLOCKED: {len(all_findings)} finding(s). Fix or get a written human waiver.")
        return 1
    print("OK: no guardrail findings.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
