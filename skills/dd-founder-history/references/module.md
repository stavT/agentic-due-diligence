# Phase 3 — Founders and leadership history

This file is the full phase module. Start at [SKILL.md](../SKILL.md). Shared references live in [startup-due-diligence/references](../../startup-due-diligence/references/).

Rules: [AGENTS.md](../../../AGENTS.md). Use locked legal name and the officer names from phase 1.

## Goal

Rebuild each leader's public timeline. See how earlier companies ended. Check credentials and public legal or regulatory records. Do not merge two people who share a name.

## Sources

- LinkedIn or other public résumés, the company team page, conference bios, and podcast intros. All of these are claims until they agree with each other or with a record.
- Secretary of state officer lists for prior companies.
- CourtListener (https://www.courtlistener.com) before paid docket sites. PACER (https://pacer.uscourts.gov) when you need a docket you cannot see elsewhere. State court public search portals for the states where the person worked.
- SEC EDGAR (https://www.sec.gov/edgar/search/) and FINRA BrokerCheck (https://brokercheck.finra.org).
- Bankruptcy court records via CourtListener or PACER. Do not infer insolvency from a lifestyle.
- Public university commencement programs, thesis indexes, and license lookups for regulated professions (bar, medical, CPA) when they claim that license.
- News search on the person plus the company, after the name is disambiguated.

## Queries

```text
site:linkedin.com/in "<FOUNDER>" "<COMPANY>"
"<FOUNDER>" "<PRIOR_COMPANY>" (shutdown OR "shut down" OR acqui-hire OR acquired OR "laid off" OR bankruptcy)
"<FOUNDER>" (lawsuit OR sued OR indicted OR convicted OR "consent order")
"<FOUNDER>" site:courtlistener.com
"<FOUNDER>" site:brokercheck.finra.org OR site:sec.gov
"<FOUNDER>" "<UNIVERSITY>" (commencement OR alumni OR thesis)
"<LEGAL_NAME>" (CEO OR founder OR "chief") (resigned OR departed OR "steps down")
```

Add a middle initial, a city, or a prior employer as soon as a second person appears.

## What to extract

For each founder and each C-level or VP you can actually find:

| Field | Rule |
| --- | --- |
| Name as used at this company | Then aliases on filings. |
| Timeline | Role, organization, start, end, months. A table, not a story. |
| How each prior company ended | Operating, acquired, acqui-hire, shutdown, unknown. Cite the source. "Layoffs while they were there" needs dates that overlap their tenure. |
| Education and licenses | What they claim, and whether a public record matches. |
| Court and regulatory hits | Court, case name, year, status, and why you believe it is the same human. |
| Same-name rejections | Who you refused to merge, and the field that differed. |

Visa or immigration issues: record them only when a public order, a news report that cites an order, or a filing says so. Do not infer status from a name, a school, or an accent.

## Red-flag signals

| Signal | Typical score |
| --- | --- |
| Several roles under about a year, immediately before this company | 2, or 3 if phase 5 also shows exec exits |
| Prior startup ended in a shutdown or an acqui-hire and the current bio says a clean win | 3 |
| Layoffs at a prior company during their leadership, hidden on the current bio | 3 |
| Credential that does not appear in the public record they would be in | 3, or 4 if the role requires the license |
| Active fraud judgment, professional ban, or contracting bar | 5 |
| Civil suit that is theirs, still open, and about this business | 4 |
| Same-name docket you could not separate | 3, labeled as an identity gap, not as their case |
| Regulatory or visa order that is public and still limits their ability to operate | 4 |

A short career is not a flag. An empty early career is not a flag. Write **not found**.

## How to verify

1. Build the timeline from the résumé.
2. Check the formation and dissolution dates of the prior company on a registry.
3. Search CourtListener with the full name and the city. Open the case. Require overlap on middle name, age, address city, or employer before you attach it.
4. If you cannot separate two people, log the collision under Gaps and do not describe the case in Findings as theirs.
5. For a degree, open a commencement PDF or a license search. "LinkedIn says so" stays `company-claimed` (the person claimed it).
