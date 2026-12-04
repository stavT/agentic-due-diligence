---
name: dd-role-fit
description: "Check that an open role belongs to the locked entity, including location, clearance, pay, and whether the team has peers or a mentor. Use when the mode is hire or someone asks about a specific job."
---

# Role fit

Use in hire mode. In invest or partner mode, write skipped unless the user also asked whether hiring is real.

This skill is phase 12 of a diligence scan. The full module, with sources, queries, extraction fields, red flags, and the verify steps, is [references/module.md](references/module.md). Read that file and follow it. Do not replace it with a generic web summary.

## Instructions

1. Use the entity lock. If you are phase 1, produce the lock before any other claim. If the lock is missing and you are not phase 1, stop and say so.
2. Work the module's queries. Record empty searches as **not found** with the query and the date.
3. Add evidence rows: id, claim, source URL, confidence (`verified`, `company-claimed`, `secondary`, or `unverified`), and verified? (`yes` only when the label is `verified`).
4. Return phase notes that cite those ids. Do not write the verdict. The orchestrating skill scores flags.
5. When the notes are drafted, load [references/acceptance.md](references/acceptance.md) and do not finish until the criteria hold.

Shared ladder and queries: [source reliability](../../startup-due-diligence/references/source-reliability.md), [query cookbook](../../startup-due-diligence/references/search-query-cookbook.md). Rules that always apply: [AGENTS.md](../../../AGENTS.md).

## Do not

- Contact, message, connect with, or apply to anyone.
- Create an account.
- Fabricate a URL, a number, a quote, or a case.
- Merge two people or two companies because the short name matches.
