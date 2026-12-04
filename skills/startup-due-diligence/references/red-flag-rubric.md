# Red-flag rubric

Score the pattern, not the adjective. A flag needs evidence ids. If the evidence is thin, lower the score or put the item in Gaps. Do not score a vibe.

Range is 1–5. Rank the report's flags from 5 down to 1. Drop score-1 notes into findings unless the reader needs them in the list.

## Scale

| Score | Name | Meaning |
| --- | --- | --- |
| 1 | Note | Common or small. Does not move the verdict alone. |
| 2 | Watch | Real, limited. Fine inside a pile of stronger evidence. |
| 3 | Material | Can change the decision if it stays unresolved. |
| 4 | Serious | A strong reason to slow down or walk away. |
| 5 | Blocking | Do not rely on this entity for the mode you were asked about. |

## Mode weight

Start from the base score. Then apply one step, at most.

| Mode | Raise one step when the flag hits | Leave the base when |
| --- | --- | --- |
| Hire | Stability, role fit, pay, location, clearance, culture, exec churn | The issue is a valuation story the candidate never hears |
| Invest | Product truth, round size, governance, control, legal | The issue is a single job post |
| Partner | Delivery proof, certifications the contract needs, capacity, legal | The issue is employer-brand tone |

Do not raise a 4 into a 5 unless the blocking definition below actually fits. Do not lower a 5 because the website is polished.

## Worked patterns

Use the row that matches. If two rows match, take the higher score and say why.

| Pattern | Base | Why this score |
| --- | --- | --- |
| No product, no customers, and no revenue, while the company is open about being pre-revenue | 3 | Early is not fraud. The gap is still material. |
| No product, customers, or revenue, while the site claims them | 5 | The story and the evidence point opposite ways. |
| A filing states substantial doubt about continuing as a going concern, or states cash that does not cover the burn or the obligations the same filing states for the coming year | 5 in invest and partner. 4 in hire. | Quote the cash figure and the obligation or the burn. A risk-factor sentence that does not state doubt is not this row. |
| The company lowers a reported revenue, volume, or customer figure and does not state the old figure or how the two reconcile | 5 in invest when the higher figure was used to raise money or to claim scale. 4 otherwise. | The company contradicted its own traction. |
| Named reporting says the work is done by a different mechanism than the one the company sells, and nothing in the evidence rebuts it | 5 in invest and partner when that mechanism is the product. 4 in hire. | Shape only: the site says automation, the reporting says people do the work. A complaint's allegation stays on the legal rows until a judgment or a reported investigation states the mechanism. |
| A registry strike-off or dissolution notice, including one later discontinued | 3 | The register moved to remove the company. An entered insolvency or winding-up order is 5. |
| Unverifiable traction numbers (growth, revenue, "dozens of agencies") with no named source | 4 | You cannot underwrite a number you cannot trace. Becomes 5 if a filing or contract record contradicts it. |
| Team of all sales and business development, no visible engineers, for a company that says it builds a product | 4 | Nothing in public shows who builds the thing. |
| Opaque funding (no Form D, no investor named, aggregator blank) | 3 | 4 in invest mode if the round size is doing work in the pitch. 2 in hire mode if stability is otherwise evidenced. |
| Inflated certification, authorization, or award the decision would rely on | 5 | Inherited hosting authorization presented as the company's own authorization; a marketplace listing called a contract; an award with no methodology presented as proof of scale. |
| Inflated award or badge that nothing else depends on | 3 | Vanity. Becomes 4 when it is most of the public "proof." |
| "Experience" dated before the incorporation date | 4 | Founder history relabeled as company history. 5 if a bid or a contract claim depends on those years. |
| High executive churn (several leaders gone inside a year, or the function that matters has no remaining lead) | 4 | The org chart in the pitch is not the org chart at work. |
| Family-run governance: relatives in leadership or on a thin board, company-claimed or confirmed | 3 | A family tie is not misconduct. |
| Family-run governance plus related-party transactions, or a board that does not include an independent operator | 4 | Control and oversight sit in one circle. |
| Leaders with a public legal, visa, or regulatory problem that is still active | 4 | 5 when it is a fraud judgment, a bar on contracting, or a sanctions or export-list hit. |
| A same-name court record you could not separate | 3 | You do not have a clean identity. Do not score it as their lawsuit. |
| Recurring layoffs or repeated restructurings | 4 | One small cut with a primary notice is a 3 if the rest of the company is stable. |
| Heavy PR and thin traction | 4 | Release volume is not a customer list. |
| Sponsored or partner article as a main public source | 3 | One disguised ad. 4 when it is the only coverage. |
| Careers page with no real roles, or roles that belong to a different legal entity | 4 in hire, else 2 | Hire mode cannot proceed without a real seat. |
| Grind or co-living culture (required housing, "we are a family," hours as a badge), from reviews or the company's own posts | 3 in hire, else 2 | Culture risk for a candidate. Corroborate before calling it a 4. |
| High leverage under private-equity ownership (downgrade, distressed multiple, or interest the cash flow does not cover), from a rating or a filing | 4 | Skip the flag if they are not PE-owned. Write "not applicable," do not guess a multiple. |
| Job reposted for months | 3 | Churn or a req that is not real. |
| Title inflation (most of the company is a "Founding X" or a VP) | 2 | 3 when it hides the fact that there is no senior operator in the function. |
| Bought an aged domain | 1 | Normal. Note it. Do not treat domain age as years in business. |
| Review-score burst (many short, similar, top scores in a few days) | 3 | Discount that cluster. Do not call it proven astroturfing without a stronger source. |
| Founder job-hopping (several roles under about a year, immediately before this company) | 2 | 3 when the current company already shows exec exits. |

## Scoring a flag in the report

Use this shape:

```text
| 4 | Press round size does not match the only Form D | E-12, E-13 | Serious. Invest weight would also be 4. Not a 5: a later round could be unfiled. |
```

Columns: severity, flag, evidence ids, one sentence on the rubric row you used.

## Do not score these as red flags by themselves

- Being small
- Being young
- A registered agent in the formation state
- A coworking address, once you have labeled it
- A single negative review older than two years
- A rejected same-name collision (put the rejection in the entity lock instead)
