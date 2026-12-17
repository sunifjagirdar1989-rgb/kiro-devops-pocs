# Safety rules — agents + AWS accounts

1. **Read-first.** Start every MCP/agent setup with a read-only IAM role.
   Write access is a separate, reviewed decision per environment.
2. **No long-lived keys in config.** Use SSO/profiles/roles; placeholders
   in examples, real values only in git-ignored local files.
3. **Human approves changes.** Agent proposes a plan/diff/command; a human
   runs or approves anything mutating. Auto-approve only named read tools.
4. **Sandbox first.** Labs run in a dev/sandbox account with budgets and
   alarms — never learn in production.
5. **Audit everything.** CloudTrail on; agent sessions summarised into the
   ticket/PR so reviewers see what was asked and done.
6. **Data boundaries.** No customer data, secrets, or PII in prompts.
   Redact logs before sharing them with any model.
