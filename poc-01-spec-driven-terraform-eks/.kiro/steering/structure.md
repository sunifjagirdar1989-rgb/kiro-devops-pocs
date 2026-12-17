# Structure steering
- `terraform/modules/<name>/` — reusable modules (main/variables/outputs).
- `terraform/examples/<env>/` — thin compositions; no resources directly.
- `.kiro/specs/<feature>/` — requirements.md, design.md, tasks.md.
- Names: `<project>-<environment>-<resource>`; tags on everything.
