# Kiro DevOps POCs

Hands-on proof-of-concepts showing how [Kiro](https://kiro.dev) fits real
DevOps/platform work: spec-driven infrastructure, agent hooks as guardrails,
and MCP-assisted AWS operations.

Built by **Sunif Asmat Jagirdar (Sunny)** — TechOps/DevOps leader
(15.5 years in IT, 9 years in leadership; AWS/Azure/GCP, Kubernetes,
Terraform, GitHub Actions, SRE/FinOps/DR) and trainer at
**Sunny's Tech World**. Companion article:
[Moving Beyond Copilot: Implementing the AI-Driven Lifecycle (AI-DLC) with
Kiro & AWS Agents](https://dev.to/sunnys_techworld_2f5465/moving-beyond-copilot-implementing-the-ai-driven-lifecycle-ai-dlc-with-kiro-aws-agents-55p)
(DEV Community, featured in the AWS Builder Center Kiro Weekly Reading List).

## The three POCs

| POC | What it proves | Start here |
|---|---|---|
| 01 Spec-driven Terraform VPC/EKS | Requirements → design → tasks in `.kiro/specs/`, steering files, then Terraform modules that follow the spec | `poc-01-spec-driven-terraform-eks/` |
| 02 Kiro hooks for PR review & security | Agent hooks that run deterministic checks (secrets, risky Terraform, missing tests) before code ships | `poc-02-kiro-hooks-pr-security/` |
| 03 MCP + AWS agents operations lab | Safe, read-first MCP configuration and runbooks for AWS operations knowledge transfer | `poc-03-mcp-aws-operations-lab/` |

## Knowledge transfer

`docs/knowledge-transfer-sessions.md` is a session-by-session outline used to
teach these POCs (Sunny's Tech World batches: DevOps, Cloud, Python).

## Run the checks (no AWS account needed)

```bash
python3 -m unittest discover -s poc-02-kiro-hooks-pr-security/tests -v
python3 -m unittest discover -s poc-03-mcp-aws-operations-lab/tests -v
python3 poc-02-kiro-hooks-pr-security/scripts/pr_guardrails.py --help
python3 poc-03-mcp-aws-operations-lab/scripts/validate_mcp_config.py   poc-03-mcp-aws-operations-lab/.kiro/settings/mcp.json.example
```

Terraform in POC 01 is an example module layout. Review it, set your own
backend/variables, and run `terraform init && terraform validate && terraform plan`
in `terraform/examples/dev/` with your own AWS credentials. Nothing here
creates resources by itself, and no secrets are stored in this repo.

## Principles

- Specs before code; steering files encode team standards once.
- Hooks run deterministic checks — the agent proposes, scripts verify.
- MCP access is read-first, least-privilege, and human-approved for changes.
- No fabricated metrics: these are teaching POCs, not production claims.

## License

MIT — see `LICENSE`.
