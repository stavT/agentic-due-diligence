---
name: due-diligence
description: Run a full evidence-backed diligence scan on a company.
argument-hint: <company-url> <hire|invest|partner> [role]
---

# Due diligence

User arguments: $ARGUMENTS

1. Read `skills/using-due-diligence/SKILL.md` and follow it.
2. Read `skills/startup-due-diligence/SKILL.md` and `AGENTS.md`.
3. Treat the arguments as the company URL, the mode (`hire`, `invest`, or `partner`), and the role when the mode is hire.
4. Return the report from `skills/startup-due-diligence/references/report.md`.
5. Do not contact the company or its people. Do not invent sources.

Example:

```text
/agentic-due-diligence:due-diligence https://example.com hire Senior engineer
```
