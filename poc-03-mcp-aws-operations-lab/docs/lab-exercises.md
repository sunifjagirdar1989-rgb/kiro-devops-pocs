# Lab exercises (90–120 min total, sandbox account)

1. **Inventory (read-only).** Ask the agent to list VPCs/EKS clusters in
   one region via MCP. Verify against the AWS console. Discuss: what did
   it *not* see, and why (permissions)?
2. **Docs-grounded answer.** Ask a service-limits question with the AWS
   documentation MCP server; require citations to doc pages.
3. **Cost look.** Summarise last month's top services (read-only billing
   view if available). Identify one waste candidate; do not delete.
4. **Log triage.** Paste a *redacted* error log; agent proposes hypotheses
   ranked by evidence, plus the exact read-only commands to confirm each.
5. **Change proposal.** Agent drafts a Terraform change + plan summary.
   Human reviews the diff line by line; apply is out of scope for the lab.
6. **Teach-back.** Each learner explains one safety rule and one failure
   mode to the group. This is the knowledge-transfer checkpoint.

Success = learners can state what the agent may do alone (read, draft,
explain), what needs approval (any mutation), and what is never allowed
(secrets/PII in prompts, prod changes without review).
