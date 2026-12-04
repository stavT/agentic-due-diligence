# Phase 2 — Product reality vs. marketing

This file is the full phase module. Start at [SKILL.md](../SKILL.md). Shared references live in [startup-due-diligence/references](../../startup-due-diligence/references/).

Rules: [AGENTS.md](../../../AGENTS.md). Entity lock from phase 1 is required.

## Goal

Separate what the company sells from what the site says about the world. A product you can name, price, and see in use is different from a manifesto.

## Sources

- The product, pricing, customers, docs, and changelog pages on the locked domain.
- Docs host and status page, if they use a separate domain. Confirm it is theirs before you cite it.
- GitHub or other public forges: organization profile, repositories, commit dates, contributor counts.
- App marketplaces or integration directories. A listing is a listing. Read whether the vendor is the company or a third party.
- Customer proof: case studies, quotes with a name and title, conference talks by a customer (not by the founder).
- Independent reviews of the product by people who are not the company.

## Queries

```text
site:<DOMAIN> customers OR "case study" OR pricing OR docs
site:<DOMAIN> "years" (experience OR building OR research OR deployed)
"<COMPANY>" "case study" OR "customer story"
"<LEGAL_NAME>" changelog OR "release notes" OR status
"<COMPANY>" site:github.com
"<PRODUCT NAME>" review -site:<DOMAIN>
```

## What to extract

| Question | What to write |
| --- | --- |
| What is the product, in one sentence, using their nouns? | Quote, then label `company-claimed`. |
| Named customers | Name, page URL, whether a human with a title is quoted, whether you can find that human at that customer. |
| Logos with no names | Count them and say "unnamed logos." |
| Pricing | Public prices, "contact us," or no pricing page. |
| Docs | API reference and guides, a PDF, or a waitlist. |
| Demo | A working demo, a video of the product, or a video of a founder talking. |
| Public code | Org creation, last commit, number of repos with commits in the last year, contributor count. "No public org found" is a normal result for a private product. Do not treat private code as missing product by itself. |
| Time claims | Any "X years" sentence. Compare X to the formation date from phase 1. |

## Red-flag signals

| Signal | Typical score |
| --- | --- |
| Manifesto, no product page, no docs, no customers, and the company implies it is in market | 4, or 5 if they also claim revenue or deployed customers |
| Named reporting says a different mechanism does the work the company says its product does, and the evidence has no rebuttal | 5 in invest and partner when that mechanism is the product. 4 in hire. | Use the rubric row. Do not treat a single anonymous review as this row. |
| "X years of work" squeezed into a formation that is much younger, or "X years delivered in Y weeks" | 4 when they use it as proof of maturity |
| Customer logos you cannot tie to a named person or a customer-side source | 3 |
| A customer count or a logo list appears only in a company release or a press article | 3, and the claim stays company-claimed. Do not score it 4 or 5 unless the company lowers the figure, named reporting contradicts the mechanism, or the company later cuts the count. |
| Pricing and docs both absent, and careers is mostly sales roles | 3, and feed phase 5 |
| GitHub that is a fork, a renamed tutorial, or untouched for a long time, offered as proof of a team | 3 |
| A real changelog, named customers you can trace, and public docs | green flag, not a red flag |

No public GitHub is **not** a red flag on its own. Write **not found** and move on.

## How to verify

1. Pick the strongest customer or traction sentence on the site.
2. Find the primary proof they offer (case study, contract announcement, dataset).
3. Check one source that is not on their domain: the customer's site, a public talk, a filing, a job ad from the customer that names the tool.
4. If the only source is their domain, the claim stays `company-claimed`.
5. Put "not found" in Gaps for customers, pricing, and docs you could not locate. Do not write "they have no customers" unless you looked and the site itself is empty of names. Prefer "no named customers found on <domain> as of <date>."
