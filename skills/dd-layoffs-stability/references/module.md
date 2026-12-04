# Phase 7 — Layoffs and stability

This file is the full phase module. Start at [SKILL.md](../SKILL.md). Shared references live in [startup-due-diligence/references](../../startup-due-diligence/references/).

Rules: [AGENTS.md](../../../AGENTS.md). A missing notice is not a clean record. Small cuts often never appear on a WARN list.

## Goal

Find public layoff and restructuring evidence, and, when the company is owned by a private-equity sponsor, see whether the debt load is public.

## Sources

- State WARN notice pages. Search "<STATE> WARN notices" and open the labor department list. Federal WARN practice is aimed at larger employers and larger cuts. A common threshold is on the order of 50 employees and a cut of about 50 people at a single site, with state rules that vary. Below that, expect nothing here even if people were let go.
- https://layoffs.fyi and TrueUp (https://trueup.io) as secondary indexes.
- News search for layoffs and "restructuring."
- Company blog posts that say "we parted ways with" or "we are focusing." Those are `company-claimed` and still count as an admission of a cut.
- For PE-owned companies: S&P and Moody's public rating announcements, and debt described in filings or lender press releases. If the company is not PE-owned, write `not applicable` for leverage. Do not estimate a debt multiple from a vibe.

## Queries

```text
"<COMPANY>" (layoffs OR "laid off" OR "reduction in force" OR RIF OR restructuring)
"<LEGAL_NAME>" WARN
"<STATE>" WARN notice "<COMPANY>"
site:layoffs.fyi "<COMPANY>"
"<COMPANY>" ("private equity" OR "growth equity" OR recap OR "credit rating" OR Moody OR "S&P")
"<SPONSOR NAME>" "<COMPANY>" (acquisition OR portfolio OR debt)
```

## What to extract

| Field | Rule |
| --- | --- |
| Each event | Date, headcount if stated, site, source, confidence. |
| WARN row | State, date posted, number affected, or **not found**. Add one line on whether the company is even large enough for the threshold to matter. |
| Repeat events | Two or more distinct cuts. |
| What leadership said vs. what the notice said | Keep both if the counts differ. |
| Ownership | Founder-owned, VC-backed, PE-owned, public, unknown. |
| Leverage | Rating, outlook, and any stated multiple. Label estimates. If you cannot find a rating, **not found**, not "probably fine." |

## Red-flag signals

| Signal | Typical score |
| --- | --- |
| Repeated layoffs or restructurings | 4 |
| One documented cut, then a stable hiring pattern | 3 |
| WARN **not found** at a company under the size threshold | no score — explain the threshold in Gaps |
| Company says "performance exits" and a notice or a tracker says a mass layoff in the same month | 4 — the conflict is the flag |
| PE-owned and a public downgrade, a distressed multiple, or interest that filings say the business does not cover | 4 |
| PE-owned and no rating found | no score — gap, not a clean bill |
| A filing shows cash that does not cover stated burn or near-term obligations | score once, from the funding rubric row. Do not add a second flag for the same cash figure. The PE row above does not cover a company with no PE sponsor. |

Phase 5 departures of a few executives are not automatically a layoff. Say which one you are looking at.

## How to verify

1. Search the state list for the legal name and the brand name.
2. Open the notice PDF if it exists. Quote the number and the date.
3. Check one secondary tracker and one news query. Zero hits go in Gaps with the query text.
4. Only then decide whether "no WARN" means "too small to appear" or "you have not looked at the right state."
5. For leverage, quote the rating action. Do not compute a multiple unless the filing gives the inputs. If you do the arithmetic, show it and label it an estimate.
