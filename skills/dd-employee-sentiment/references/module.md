# Phase 6 — Employee sentiment

This file is the full phase module. Start at [SKILL.md](../SKILL.md). Shared references live in [startup-due-diligence/references](../../startup-due-diligence/references/).

Rules: [AGENTS.md](../../../AGENTS.md). Reviews are evidence that someone posted a review. They are not evidence that every detail inside the review happened. Weigh the last 12 months over older text.

## Goal

See how people talk about the work lately, whether the reviews arrived in a natural spread, and whether interview reports match the careers page.

## Sources

- Glassdoor: rating, trend, CEO approval, recommend-to-friend, review dates.
- Blind, Reddit, Indeed, Fishbowl.
- Layoff threads and interview-experience posts.
- The company's replies to reviews, which are `company-claimed`.

If a site is behind a login, write `not found (login wall)` for the part you could not read. Use whatever counts and dates are public. Do not create an account to argue with reviewers. A browser session the operator is already signed into may be read. That is still passive. Do not message, connect, apply, or export contacts. If you have no session, write **not found (login wall)**.

## Queries

```text
site:glassdoor.com "<COMPANY>" reviews
"<COMPANY>" Glassdoor (rating OR "CEO approval" OR "recommends")
site:reddit.com "<COMPANY>" (interview OR layoff OR "laid off" OR culture OR manager)
site:teamblind.com "<COMPANY>"
site:indeed.com "<COMPANY>" reviews
site:fishbowlapp.com "<COMPANY>"
"<COMPANY>" "interview experience" OR "onsite" OR "take-home"
```

Add the city or the legal name when a national brand shares the short name.

## What to extract

| Field | Notes |
| --- | --- |
| Overall rating and review count | Date you saw it. |
| Trend | Up, down, or flat, and over what window. |
| CEO approval and recommend-to-friend | With the count, if shown. |
| Date spread | List months. A burst is a cluster of many reviews in a few days. |
| Themes in the last 12 months | Hours, pay, management, layoffs, co-living, "family" language. Quote short phrases and cite the URL. |
| Older themes | Mention, and mark them as older. |
| Interview reports | Loop length, unpaid projects, pressure, ghosting. One post is `unverified`. |
| Who is writing | Current vs. former, if the site labels it. |

## Red-flag signals

| Signal | Typical score |
| --- | --- |
| Burst of short, similar, top-score reviews in a few days | 3 — discount that cluster; do not call it proven fake |
| Last 12 months describe unpaid overtime, required co-living, or "we are a family" as a control story | 3 in hire |
| Interview posts describe a different job than the posting (different city, different level, unpaid labor presented as the interview) | 3 |
| A steady mix of specific reviews over years, good and bad | green flag that the page is not a one-week campaign — not proof the company is healthy |
| Single angry post | no score — log it as `unverified` |

Ignore a beautiful average that sits on nine reviews posted in one week. Report the average and the timing together.

## How to verify

1. Record rating, count, and the date you looked.
2. Read the newest reviews first. Note the oldest one you are willing to use.
3. If you see a burst, count it (how many, which days, how long the text is) instead of repeating the adjectives.
4. Search one theme in a second forum. If only one site has it, say so.
5. Do not quote a review as the company's policy unless the company wrote it or several independent reviews describe the same concrete practice.
