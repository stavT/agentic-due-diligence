# Source reliability ladder

Use the highest rung you actually opened. A famous outlet does not upgrade a company quote into a fact. Record the rung in your head, then assign the confidence label from [AGENTS.md](../../../AGENTS.md).

| Rung | What it is | Usual label | Notes |
| --- | --- | --- | --- |
| 1 | Primary records: secretary of state, registry extracts, SEC filings, court dockets, trademark status, SAM.gov, USAspending, FPDS, SBIR award records, WARN notices, USPTO, sanctions and export lists, WHOIS, GitHub commit history you opened | `verified` for the field the record states | The record proves that field only. A Form D proves the notice, not that the cash arrived or that a later round does not exist. |
| 2 | Company-authored material: website, blog, docs, careers page, deck, press release, founder posts, RFP response written by the company | `company-claimed` | This is a claim. Compare it to rung 1. |
| 3 | Independent reporting with a byline and specific facts (dates, amounts, documents) | `secondary` until you open the document they cite; `verified` only for facts you then see in the document | "People familiar with the matter" stays `secondary`. |
| 4 | Aggregators: Crunchbase, PitchBook, layoff trackers, review-site scores | `secondary` | Useful index. Not a filing. Paywalls become gaps, not guesses. |
| 5 | Employee reviews and anonymous forums: Glassdoor, Blind, Indeed, Fishbowl, Reddit | `secondary` for "this text was posted on this date"; `unverified` for the story inside the post | Weigh the last 12 months over older posts. A timing burst is a reason to discount a cluster, not proof the posts are fake. |
| 6 | Social posts, screenshots, undated charts | `unverified` | A lead. Search for the underlying record. |
| 7 | Tips from the requester | `unverified` | Stays in Leads until a public source matches. |
| 8 | Sponsored or partner content, award-mill pages, undated logo walls | `company-claimed` | Treat as the company's own speech even if it sits on a media domain. See [../../dd-press-forensics/references/module.md](../../dd-press-forensics/references/module.md). |

## Conflict rule

When two sources disagree, keep both rows. Do not invent a midpoint ("about $20 million" from a $4 million filing and a $40 million press release). The conflict is the finding.

## Dates

Write the date you checked a database that has no stable URL. A search you ran last month is not a search you ran today.

## What not to do with sources

- Do not cite a source you did not open.
- Do not upgrade a claim because it is repeated on several company-owned pages. Repetition is one claim.
- Do not treat domain age as company age. Buying an aged domain is normal. Note it and move on.
- Do not treat a missing WARN notice as proof there were no layoffs. Many notices exist to cover larger cuts (often around 50 employees). See [../../dd-layoffs-stability/references/module.md](../../dd-layoffs-stability/references/module.md).
