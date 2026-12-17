# Design — VPC + EKS platform

## Decisions
- **Two modules, not one.** `network` (VPC/subnets/NAT/routes) and `eks`
  (cluster/node group/IAM) change at different rates and are owned by
  different reviewers in larger teams.
- **Private nodes only.** Worker nodes never get public IPs; egress goes
  through NAT. This is the single highest-value default in the design.
- **Single NAT in dev.** Cheaper, but an AZ failure affects egress.
  Production: set `single_nat_gateway = false`.
- **API endpoint allow-list.** Public endpoint stays on for laptop access
  in dev, restricted by `cluster_public_access_cidrs`. Production should
  prefer private-only plus VPN/bastion/SSM access.
- **Managed node group.** Less undifferentiated work than self-managed
  nodes; Karpenter/cluster-autoscaler is a later, separate spec.

## Trade-offs explicitly accepted
- No VPC endpoints in dev (cost) — add S3/ECR/STS endpoints before
  production to cut NAT traffic and improve reliability.
- No IRSA roles beyond the defaults — each workload gets its own spec.
- Logging: control-plane logs are a variable, off by default in dev.

## Security notes
- IAM roles are least-privilege for cluster/node functions only.
- Security groups rely on EKS-managed defaults; no hand-opened ingress.
- State must live in a remote backend with locking + encryption
  (configure in your environment; example uses local state for teaching).
