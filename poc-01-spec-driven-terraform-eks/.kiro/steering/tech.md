# Tech steering
- Terraform >= 1.6, AWS provider >= 5.0. Pin versions in versions.tf.
- Modules take variables; never hard-code account IDs, CIDRs, or regions
  inside modules.
- Prefer managed AWS services over self-run equivalents unless the spec
  says otherwise.
- Run `terraform fmt` and `terraform validate` before proposing a change.
