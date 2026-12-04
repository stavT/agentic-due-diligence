# Phase 5 — People patterns

This file is the full phase module. Start at [SKILL.md](../SKILL.md). Shared references live in [startup-due-diligence/references](../../startup-due-diligence/references/).

Rules: [AGENTS.md](../../../AGENTS.md). This is the highest-signal module. Do not skip it to save time. Do not treat a LinkedIn headcount as a census. It is a sample. Write the sample size next to every ratio.

## Goal

Read the workforce as a pattern: who gets hired, who leaves, how long people stay, whether anyone builds the product, and whether titles match the size of the company.

## Sources

- LinkedIn company people view, public profiles, and the company's own posts about hires.
- The careers page and historical job posts (search engines often keep reposts).
- Wayback snapshots of the team page (phase 1).
- Blog "spotlight" posts and their dates, then the person's current public profile.
- Optional: public org charts the company posted. Those are `company-claimed`.

You are reading pages, not exporting a private network. Do not message anyone.
A browser session the operator is already signed into may be read. That is still passive. Do not message, connect, apply, or export contacts. If you have no session, write **not found (login wall)**. If the people list is truncated or behind a login, record the count you could see and write the gap.

## Queries

```text
site:linkedin.com/in "<COMPANY>"
site:linkedin.com/company "<COMPANY>" people
"<COMPANY>" ("we're hiring" OR "we are hiring" OR "joined" OR "welcome") (engineer OR sales OR "account executive")
"<COMPANY>" ("founded" OR founding) (engineer OR "account executive" OR VP OR head)
"<COMPANY>" (resigned OR "moved on" OR "last day" OR "excited to announce" OR "new role")
"<ROLE TITLE>" "<COMPANY>" (reposted OR "months ago")
```

Repeat the people search with the legal name if the short name collides.

## What to extract

| Pattern | How to record it |
| --- | --- |
| Headcount sample | "N public profiles associated, as of <date>." If you have two dates, show both. Do not draw a precise growth rate from one snapshot. |
| Hire waves | Month and function. "8 account executives in March" beats "they are scaling." |
| Silent departures | End dates clustered, people who dropped the employer, team-page names gone on Wayback. |
| Tenure | Months at this company for the profiles you opened. Report median and sample size. Do not invent a company-wide average. |
| Executive churn | Title, start, end. Where they went next, if public. |
| Destination of departures | Next employer, or "not found." A cluster leaving into the same new company is a fact. |
| Builders vs. sellers | Count titles that build the product (engineer, designer, researcher, technician) vs. sales, partnerships, and business development. Show the counts. |
| Recycled clusters | Several people whose immediate prior employer is the same. Name the prior employer. |
| Spotlight then gone | URL and date of the feature, and what the profile shows now. |
| Reposted jobs | Same req id or same body text, first-seen and last-seen dates. |
| Title inflation | Count of "Founding X," VP, and Head titles against the sample size. |
| Founder hopping | From phase 3. Cite it here only if it changes the people story. |

## Red-flag signals

| Signal | Typical score |
| --- | --- |
| No visible engineers (or the function that would build the product) while the company sells a product it claims to build | 4 |
| Sales and BD are most of the visible company | 4 when builders are missing; 3 when builders exist but are a small minority |
| Several execs left within a year, especially the function you care about | 4 |
| Hire wave and a quiet departure wave in the same function | 3 |
| Cluster recycled from one prior employer, with no other source of talent | 2, or 3 if that prior team was itself laid off and this is the whole company |
| Employee featured by the company, then absent from the people list soon after | 3 |
| Same job body reposted for several months | 3 |
| Most titles are "Founding" or VP at a company past a handful of people | 2, or 3 if it conceals an empty senior bench |
| Median tenure of a few months with a sample large enough to mean something (say 15 or more profiles) | 3 |

A company of eight people can honestly call early employees founding. The flag is everyone holding an executive title when the work is still a small build.

## How to verify

1. Write the sample size before any ratio.
2. Open the profiles you are counting. A title search snippet is not a person you verified.
3. For a departure, prefer an end date on a profile or a team-page diff over a rumor.
4. For a reposted job, save both URLs or both "posted on" dates.
5. If LinkedIn will not show the list, say so in Gaps and use the team page, the blog, and job posts. Do not invent a headcount from a funding article ("the 50-person startup") without logging that article as `secondary`.
