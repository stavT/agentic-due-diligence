---
name: due-diligence
description: Run a full evidence-backed diligence scan on a company.
argument-hint: <company-url> <hire|invest|partner> [role]
---

# Due diligence

User arguments: $ARGUMENTS

Claude Code namespaces this file as `/agentic-due-diligence:due-diligence`.

1. Read `${CLAUDE_PLUGIN_ROOT}/skills/using-due-diligence/SKILL.md` and follow it.
2. Read `${CLAUDE_PLUGIN_ROOT}/skills/startup-due-diligence/SKILL.md` and `${CLAUDE_PLUGIN_ROOT}/AGENTS.md`.
3. Treat the arguments as the company URL, the mode (`hire`, `invest`, or `partner`), and the role when the mode is hire.
4. Return the report from `${CLAUDE_PLUGIN_ROOT}/skills/startup-due-diligence/references/report.md`.
5. Do not contact the company or its people. Do not invent sources.

Example:

```text
/agentic-due-diligence:due-diligence https://example.com hire Senior engineer
```
