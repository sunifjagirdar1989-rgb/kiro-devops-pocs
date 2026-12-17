# POC 01 — Spec-driven Terraform: AWS VPC + EKS

The point of this POC is the workflow, not just the Terraform:

1. `.kiro/specs/vpc-eks-platform/requirements.md` — what we need, in
   testable acceptance criteria.
2. `.kiro/specs/vpc-eks-platform/design.md` — architecture decisions and
   trade-offs a reviewer can challenge before code exists.
3. `.kiro/specs/vpc-eks-platform/tasks.md` — ordered implementation tasks
   Kiro (or a human) executes one by one.
4. `.kiro/steering/` — standing rules (naming, tagging, security, review)
   the agent must follow in every task.
5. `terraform/` — modules (`network`, `eks`) and a `dev` example that
   implement the spec.

## Try it

Open this folder in Kiro and ask it to implement the next unchecked task in
`tasks.md`, or review the Terraform against `requirements.md`. Then, with
your own AWS account:

```bash
cd terraform/examples/dev
terraform init
terraform validate
terraform plan   # review carefully; apply is your decision
```

Defaults are deliberately small/dev-sized. Production use needs your own
review of CIDRs, node sizing, IAM, logging, and cost.
