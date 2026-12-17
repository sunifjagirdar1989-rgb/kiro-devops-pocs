# Knowledge-transfer sessions — Kiro for DevOps teams

Session outline for Sunny's Tech World (DevOps / Cloud / Python batches)
and internal team KT. Each session: concept (15m) → live demo (20m) →
hands-on lab (30m) → teach-back + Q&A (15m).

## Session 1 — AI-DLC and spec-driven development with Kiro
- Why specs beat prompt-and-pray: requirements/design/tasks lifecycle.
- Demo: POC 01 spec files; generate/review one Terraform task.
- Lab: write requirements + acceptance criteria for a small module.
- Outcome: learners can structure a `.kiro/specs/` feature.

## Session 2 — Steering files: encoding team standards
- Product/tech/structure/security steering; what belongs where.
- Demo: steering change → visibly different agent output.
- Lab: write security steering for your own stack; test it with a
  deliberately risky request.
- Outcome: a reusable steering set per team.

## Session 3 — Hooks and guardrails
- Deterministic checks vs model judgement; exit codes as policy.
- Demo: POC 02 guardrails blocking world-open ingress + a fake secret.
- Lab: add one check (e.g. unpinned action) with a unit test.
- Outcome: hooks wired locally and mirrored in CI.

## Session 4 — MCP + AWS agents, safely
- MCP concepts, server config, read-first IAM, auto-approve discipline.
- Demo: POC 03 validator + read-only inventory exercise.
- Lab: exercises 1–3 from the lab doc in a sandbox account.
- Outcome: learners can configure MCP without leaking credentials.

## Session 5 — Operations workflows
- Log triage, incident summaries, change proposals, runbook drafting.
- Demo: redacted-log triage with ranked hypotheses.
- Lab: draft a runbook from a past (sanitised) incident.
- Outcome: agent-assisted ops with human approval gates.

## Session 6 — Capstone + teach-back
- Teams ship a small spec → code → hooks → PR, agent-assisted.
- Each learner teaches one concept back; peer review against steering.
- Outcome: portfolio-ready POC + confidence to mentor others.

## Materials
This repo's three POCs, the DEV.to AI-DLC article, and the blog series in
`blogs/` (published versions linked once live).
