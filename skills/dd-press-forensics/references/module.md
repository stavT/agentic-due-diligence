# Phase 10 — Press and PR forensics

This file is the full phase module. Start at [SKILL.md](../SKILL.md). Shared references live in [startup-due-diligence/references](../../startup-due-diligence/references/).

Rules: [AGENTS.md](../../../AGENTS.md). Volume is not traction. A story that quotes only the company is a press release with a logo.

## Goal

Tell independent reporting from sponsored pages, award mills, and founder posts. Compare how often they announce to what phases 2, 5, and 8 already found.

## Sources

- News search on the legal name and the brand, sorted by date.
- The article page itself: byline, labels ("sponsored," "partner content," "brand voice"), photo credits, who is quoted.
- The company's newsroom. That folder is `company-claimed` even when a wire service hosts it.
- Award pages: methodology, cohort size, whether you can apply by paying.
- The founder's public posts: cadence versus product changelog cadence.

## Queries

```text
"<COMPANY>" ("press release" OR announces OR "proud to" OR "excited to")
"<LEGAL_NAME>" -site:<DOMAIN> (raised OR hired OR launched OR contract)
"<COMPANY>" (sponsored OR "partner content" OR advertorial OR "courtesy of")
"<COMPANY>" (award OR winner OR "fastest growing" OR "best places")
"<FOUNDER>" (podcast OR keynote OR "honored") "<COMPANY>"
```

## What to extract

| Field | Rule |
| --- | --- |
| Independent articles | Outlet, byline, date, what new fact they add. If they add none, say so. |
| Wire reprints | Count as one announcement, not five articles. |
| Sponsored tells | Use the checklist below. |
| Award | Who issued it, whether a method is published, whether the company is the source of the data. |
| Cadence | Announcements in the last 12 months vs. named customers and product releases in that same year. |
| Founder posts | Rough volume. "Several a week, no changelog found" is enough. Do not pretend to a precise impression count. |

### Sponsored or partner-content tells

Check the article, not the headline.

- [ ] No byline, or the byline is the company
- [ ] Labeled sponsored, partner, or brand studio
- [ ] Every photo credit is "courtesy of" the company
- [ ] The only people quoted are company executives
- [ ] A promise a reporter would test, such as "hundreds of jobs," with no second source
- [ ] The same piece is reprinted across several small sites

One tell is a reason to look closer. Three tells and you label the piece `company-claimed`.

## Red-flag signals

| Signal | Typical score |
| --- | --- |
| Heavy announcement pace, and phases 2 and 8 found thin traction | 4. A customer count or a logo list that appears only in a release or a press article is the product row at 3, not this row. |
| The main public "coverage" is sponsored or partner content | 3, or 4 if it is the only coverage |
| Award with no methodology, no cohort, and no data, used as proof of scale | 3, or 4 when it substitutes for customers |
| "Hundreds of jobs" or similar local promise with no hiring evidence in phase 5 | 3 |
| A bylined article that cites a document you then open | green flag for the article only — the document still has to say what they claim |

## How to verify

1. Open the article. Do not cite the search snippet.
2. Run the tell checklist.
3. Extract every number. Each number has to already exist in the evidence log or get its own row with the right confidence.
4. Compare announcement count to customer and filing evidence. Write the comparison in one sentence.
5. For an award, open the publisher's method page. **Not found** on method is the finding.
