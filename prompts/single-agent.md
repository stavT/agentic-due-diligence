# Single-agent prompt

Paste this to one agent that can read this repo and the public web. Replace the angle-bracket fields. Delete the role line when the mode is not hire.

```text
Read AGENTS.md in https://github.com/stavT/Agentic-Due-Dilligence- and run a full diligence scan on <company URL>, mode: hire|invest|partner

Role, if hire: <title or delete this line>
City constraint, if any: <city or none>
Clearance the candidate already holds, if any: <none or level>
Leads I heard, treat as unverified: <none or one sentence each>

Follow AGENTS.md exactly. Also open:
- playbook/01 through playbook/12 in order (phase 12 only if mode is hire)
- playbook/search-query-cookbook.md
- playbook/source-reliability.md
- templates/report.md, templates/evidence-log.md, templates/red-flag-rubric.md
- templates/role-fit.md if mode is hire
- examples/example-co-report.md for shape only. Do not copy its facts.

Rules that override your habits:
- Lock the legal entity before other phases. If you cannot, verdict is pass.
- Every claim gets an evidence-log row: id, claim, source URL, confidence (verified / company-claimed / secondary / unverified), verified? (yes only when verified).
- Write not found. Do not invent numbers, customers, quotes, or cases.
- Company pages are company-claimed. People patterns (phase 5) are mandatory.
- Do not contact anyone, apply, or create accounts to message people. Login walls are gaps.
- My leads stay unverified until a public source matches.
- Rank red flags with the rubric. Then green flags, gaps, and one verdict line:
  Verdict (hire|invest|partner): <allowed word> — <one reason>.
- No real-world color from other companies. Research only this target.
```

## What to expect

The agent should return one report. The headings match [templates/report.md](../templates/report.md). If it skips phase 5, or writes a verdict with no evidence ids, send it back to AGENTS.md. Do not accept a vibe paragraph as the deliverable.

You can check a saved report with:

```bash
scripts/check-report.sh path/to/report.md
```
