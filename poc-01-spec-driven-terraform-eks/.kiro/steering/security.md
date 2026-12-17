# Security steering (non-negotiable)
- No secrets, keys, or tokens in code, specs, or steering files.
- No 0.0.0.0/0 ingress. Public exposure needs a spec decision + allow-list.
- Private subnets for workloads; public subnets only for NAT/ALB.
- IAM: least privilege; no AdministratorAccess, no wildcard actions
  without a written exception in design.md.
