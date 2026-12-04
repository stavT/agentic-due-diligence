# Phase 4 — Family, nepotism, and governance

This file is the full phase module. Start at [SKILL.md](../SKILL.md). Shared references live in [startup-due-diligence/references](../../startup-due-diligence/references/).

Rules: [AGENTS.md](../../../AGENTS.md). Stay inside the business. Leadership, board, advisors, and ownership only.

## Goal

See whether control sits with operators who can disagree with the founder, or with one household and a masthead of famous names. A family company can be well run. The flag is hidden control and related-party deals, not the existence of a family.

## Sources

- Team, board, and advisor pages. `company-claimed`.
- Registry officer and director lists. Incorporator names.
- SEC filings and Form D related-person lists. See phase 8.
- News, wedding announcements, and obituaries that state a relationship in plain language ("sibling," "spouse," "parent").
- LinkedIn only as a lead: shared surname plus a public relationship mention. A connection count is not evidence.
- Holding-company filings. A parent LLC that shares an address or an agent with the operating company.

## Queries

```text
"<COMPANY>" (board OR advisor OR director) (independent OR chair)
"<LEGAL_NAME>" ("related party" OR "related-party" OR spouse OR sibling OR "wholly owned")
"<FOUNDER>" (spouse OR brother OR sister OR son OR daughter) (director OR founder OR president OR "<COMPANY>")
"<SURNAME>" "<COMPANY>" (board OR director OR advisor)
"<HOLDING_NAME>" "<STATE>" corporation OR LLC
```

Do not search a relative's private life, address, or children. If a page is an obituary, use only the sentence that states the business relationship.

## What to extract

| Question | What to write |
| --- | --- |
| Who is on the board, with what prior operating role? | "Operator in <function>" or "name only, no operating overlap found." |
| Who is an advisor in what year, and do they still list it? | A stale logo on a masthead is a claim. |
| Shared surnames | Lead only, until a source states the relationship. |
| Stated family link | Who said it, URL, confidence. |
| Holding entities | Legal name, owner if public, overlap of agent or address. |
| Related-party transactions | Amount, parties, document, date. If none found, say **not found**. |
| Decision circle | Are the same three people the officers of every related entity? |

## Red-flag signals

| Signal | Typical score |
| --- | --- |
| Shared surname, relationship not confirmed | no score — gap or lead, not nepotism |
| Company or a filing states relatives hold operating roles or board seats | 3 |
| Those seats plus related-party payments or a board with no independent operator | 4 |
| Advisors who are well known and show no work with the company (no talks, no filings, no tenure) | 2 |
| Same small group is the officer of the opco and every holding company | 3 |

## How to verify

1. List every board name from the site.
2. Match each name to a registry or filing. Drop names you cannot match and say so.
3. For a suspected relative, require a source that states the relationship. A surname is not that source.
4. Read any "related party" note in a filing. Quote the sentence.
5. If the only evidence is the surname, the finding is: "shared surname, relationship not found."
