# Requirements — VPC + EKS platform (dev)

## Goal
A repeatable, reviewable AWS network + Kubernetes foundation that a small
platform team can provision per environment from Terraform modules.

## Functional requirements
- R1. One VPC per environment with public and private subnets across
  at least two Availability Zones.
- R2. Private subnets have outbound internet via NAT (single NAT in dev
  for cost; one per AZ is a documented production option).
- R3. One EKS cluster with a managed node group in private subnets only.
- R4. Cluster API endpoint: private access enabled; public access
  restricted to an explicit CIDR allow-list variable (never 0.0.0.0/0
  by default).
- R5. All resources tagged: Project, Environment, Owner, ManagedBy=terraform.
- R6. Outputs expose vpc_id, private_subnet_ids, cluster_name and
  cluster_endpoint for downstream stacks.

## Non-functional requirements
- N1. No secrets in code or state-adjacent files; variables for anything
  environment-specific.
- N2. Modules are composable: network and EKS usable independently.
- N3. `terraform validate` and `terraform fmt -check` pass.
- N4. Cost-aware dev defaults; every always-on resource is justified
  in design.md.

## Acceptance criteria
- A1. `terraform plan` in examples/dev shows VPC, subnets, NAT, EKS
  cluster and node group — and nothing public-facing beyond the NAT/IGW
  and the allow-listed API endpoint.
- A2. Changing `environment` changes names/tags consistently.
- A3. A reviewer can trace every resource back to R1–R6.
