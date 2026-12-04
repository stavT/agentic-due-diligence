---
name: dd-entity-registry
description: "Lock the legal name, formation date, office, and domain, and reject lookalike companies. Use when a diligence scan starts or the company name could match more than one entity."
---

# Entity and registry

Use this at the start of every scan, before any other phase skill.

This skill is phase 1 of a diligence scan. The full module, with sources, queries, extraction fields, red flags, and the verify steps, is [references/module.md](references/module.md). Read that file and follow it. Do not replace it with a generic web summary.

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
