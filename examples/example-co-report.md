# Diligence report: Example Co.

**Fiction.** Example Co. is not a real company. Every URL under `example.com` is a placeholder and was not retrieved. This file shows the shape and the evidence discipline from [AGENTS.md](../AGENTS.md). Do not copy the facts onto a real target.

## Run header

| Field | Value |
| --- | --- |
| Target URL | https://example.com/example-co |
| Mode | hire |
| Role | Senior engineer |
| Date checked | 2026-12-04 |
| Entity locked | yes |
| Analyst | sample agent |

Hire-mode scan of Example Co. for a senior engineer seat. People patterns, the funding contradiction, and the government-experience claim drive the verdict.

## Leads from the requester

| Lead | Given by | Corroboration | Result |
| --- | --- | --- | --- |
| "They missed payroll in October 2026." | Requester | News, WARN, and review search on 2026-12-04 | not found. Stays `unverified`. Not scored. |

## Entity lock

| Field | Value | Source | Confidence |
| --- | --- | --- | --- |
| Legal name | Example Co., Inc. | Registry row and the site privacy page | verified |
| Formation state and file number | Sample State, file 0000001 | Registry row | verified |
| Formation date | 14 March 2024 | Registry row | verified |
| Registered agent | Sample Agent Services, 1 Example Plaza, Sample City, ST 00000 | Registry row | verified |
| Principal office | 100 Sample Street, Suite 200, Sample City, ST 00000. Ordinary commercial suite, not the agent address. | Registry row | verified |
| Domain and creation date | example.com, created 2012 | WHOIS placeholder | verified |
| Lookalikes rejected | Example Co. Staffing LLC, other state, different suffix, no use of this domain. | Other state's registry | verified rejection |

The privacy page names Example Co., Inc. The registry date and the privacy-page name match. Lock stands.

An aged domain (2012) with a 2024 formation is a note, not a flag. Buying an aged domain is normal.

## Evidence log

| id | claim | source URL | confidence | verified? |
| --- | --- | --- | --- | --- |
| E-01 | Example Co., Inc. formed in Sample State on 14 March 2024, file 0000001, status active. | https://example.com/example-co/registry | verified | yes |
| E-02 | Privacy page states the operator is Example Co., Inc. | https://example.com/example-co/privacy | company-claimed | no |
| E-03 | Domain example.com shows a 2012 creation date. | https://example.com/example-co/whois | verified | yes |
| E-04 | Homepage says "building since 2017" and "trusted by federal agencies." | https://example.com/example-co | company-claimed | no |
| E-05 | No named customers, no case study with a person's name, and no pricing page on the domain as of 2026-12-04. | https://example.com/example-co | company-claimed | no |
| E-06 | Docs page is a waitlist. No API reference found. | https://example.com/example-co/docs | company-claimed | no |
| E-07 | Public code host shows two repositories, one contributor, last commit about 11 months before this run. | https://example.com/example-co/code | secondary | no |
| E-08 | Blog post says "six years of research, shipped in a 12-week sprint." | https://example.com/example-co/blog/sprint | company-claimed | no |
| E-09 | Founder A is CEO. Public résumé shows three roles of about 8, 11, and 7 months before Example Co. | https://example.com/example-co/people/founder-a | company-claimed | no |
| E-10 | Sample Labs, the prior company on Founder A's résumé, resolves to a parked page. | https://example.com/sample-labs | secondary | no |
| E-11 | A civil docket with the same first and last name as Founder A uses a different middle initial and a different state. Not merged. | https://example.com/example-co/docket-rejected | verified | yes |
| E-12 | Founder B is COO. The résumé dates line up with a prior registry officer listing. No court hit after disambiguation. | https://example.com/example-co/people/founder-b | verified | yes |
| E-13 | About page calls Founder A and Director A siblings. No filing states the relationship. | https://example.com/example-co/about | company-claimed | no |
| E-14 | Board lists three people. One prior operating role found (Founder B). Director A has no operating history found. | https://example.com/example-co/about | company-claimed | no |
| E-15 | Public profile sample is 22 people: 2 engineer titles, 8 account-executive or business-development titles, remaining titles are "Founding" customer or staff roles. | https://example.com/example-co/people | secondary | no |
| E-16 | Four of those profiles list Prior Sample Inc. as the immediate prior employer. | https://example.com/example-co/people | secondary | no |
| E-17 | VP Engineering and Head of Delivery titles show end dates inside the six months before this run. | https://example.com/example-co/people | secondary | no |
| E-18 | A January 2026 spotlight post features an engineer who has no current employee profile in the sample. | https://example.com/example-co/blog/spotlight | company-claimed | no |
| E-19 | Account-executive posting uses the same body as a copy first seen about five months earlier. | https://example.com/example-co/careers | company-claimed | no |
| E-20 | Review site shows 4.6 from 9 reviews; 7 are five-star posts inside a 10-day window. | https://example.com/example-co/reviews | secondary | no |
| E-21 | Two earlier reviews, both two-star, mention long hours and a shared house for new hires. Full text of one is behind a login. | https://example.com/example-co/reviews | secondary | no |
| E-22 | Press release on the company domain announces a $40 million Series A. | https://example.com/example-co/press/series-a | company-claimed | no |
| E-23 | A Form D notice for Example Co., Inc. reports $4.2 million sold. Related person: Founder A. | https://example.com/example-co/form-d | verified | yes |
| E-24 | SAM registration for Example Co., Inc. is active. UEI SAMP1E000001. CAGE 0SAMP. | https://example.com/example-co/sam | verified | yes |
| E-25 | Award search under that legal name and UEI returned no prime awards. | https://example.com/example-co/awards | verified | yes |
| E-26 | Docs say the app is hosted on a cloud service that holds an authorization. The homepage says "FedRAMP authorized" without that qualifier. | https://example.com/example-co/docs | company-claimed | no |
| E-27 | A city-proposal PDF from the company claims "10 years of municipal delivery." Cover date is 2026. | https://example.com/example-co/proposal.pdf | company-claimed | no |
| E-28 | Trade-blog page has no byline, photo credits "courtesy of Example Co.," and quotes only Founder A. It promises "hundreds of local jobs." | https://example.com/example-co/sponsored-piece | company-claimed | no |
| E-29 | "Sample City Rising Vendor 2025" page publishes no methodology and no cohort. | https://example.com/example-co/award | secondary | no |
| E-30 | Screening-list search for Example Co., Inc. and former names: no listing found on 2026-12-04. | https://example.com/example-co/screening | verified | yes |
| E-31 | Trademark application for the brand is live in the company's name. No opposition found. | https://example.com/example-co/trademark | verified | yes |
| E-32 | Senior engineer posting is on the company careers page, on-site in Sample City, pay band 140,000–170,000, clearance line is "ability to obtain" a public-trust check. | https://example.com/example-co/careers/senior-engineer | company-claimed | no |
| E-33 | No Form D, press release, or award row explains the gap between $4.2 million and $40 million. | https://example.com/example-co/form-d | verified | yes |

`E-05` is a negative observation of the company site, so the confidence is `company-claimed` for "their site does not show these pages," and the verified column stays no because a hidden customer page could exist. The gap row repeats the search.

## Findings by phase

### Phase 1 — Entity and registry

The site and the Sample State row describe the same company (E-01, E-02). Staffing LLC was a name collision and is excluded. Formation is 14 March 2024. The homepage's "building since 2017" (E-04) is earlier than formation. Domain age (E-03) is noted and not scored.

### Phase 2 — Product reality

The site is a manifesto plus a waitlist (E-04, E-06). No named customer was found (E-05). The code host is stale and single-contributor (E-07), which does not prove there is no product, and it also does not prove there is one. "Six years of research, shipped in a 12-week sprint" (E-08) conflicts with a March 2024 formation (E-01).

### Phase 3 — Founders and leadership

Founder A's recent roles are all under a year (E-09). Sample Labs is a parked page (E-10), so "how it ended" is **not found** beyond that. A same-name lawsuit was rejected on middle initial and state (E-11). Founder B's timeline matches a registry (E-12). No credential record was found for the degree on Founder A's page. That is a gap, not a fake-degree finding.

### Phase 4 — Family, nepotism, and governance

The about page states a sibling relationship (E-13). Nothing independent confirms it, so this is `company-claimed`, score material, not a hidden-control finding. The board is three people and only one operating résumé was found (E-14). No related-party dollar amount was found.

### Phase 5 — People patterns

Sample size is 22 public profiles, not a census (E-15). Engineers visible: 2. Sales and business-development titles: 8. Four people came straight from Prior Sample Inc. (E-16). Two leadership titles in delivery and engineering ended in the last six months (E-17). The spotlight engineer from January 2026 is gone from the sample (E-18). The account-executive req text is about five months old (E-19). Most remaining titles use "Founding." Median tenure was not computed: start dates were missing on more than half the sample. That limit is in Gaps.

### Phase 6 — Employee sentiment

The 4.6 score sits on nine reviews, seven of them in ten days (E-20). That burst is discounted. It is not proof the posts are fake. Two older reviews describe long hours and a shared house (E-21). Reddit and Blind: **not found**.

### Phase 7 — Layoffs and stability

No WARN row and no layoff-tracker row. The profile sample is 22, under the size where a WARN notice is typical, so the absence is expected and is not a clean bill of health. The two exec end dates (E-17) are leadership churn, not a documented mass layoff. Ownership looks founder-operated from the Form D related person (E-23). Private-equity leverage is not applicable. No sponsor was found.

### Phase 8 — Funding and investors

The press release says $40 million (E-22). The only Form D found says $4.2 million (E-23). Those rows are not averaged. No investor portfolio page was found that names Example Co. Runway was not estimated: cash and a defensible burn input were not found.

### Phase 9 — Government and contracts

SAM registration is real (E-24). No prime award was found (E-25). "Trusted by federal agencies" (E-04) has no award under it. "FedRAMP authorized" on the homepage is broader than the docs, which describe the host's authorization (E-26). The city PDF claims 10 years of municipal delivery (E-27) against a 2024 incorporation (E-01). A subcontract under another company's prime could be invisible here. That limit is in Gaps.

### Phase 10 — Press and PR

The trade-blog piece has no byline, company photo credits, and a single company quote, plus a "hundreds of local jobs" promise (E-28). Labeled `company-claimed`. Three newsroom posts in the placeholder set announce funding, hiring, and the award. None names a customer. The award page has no method (E-29). Phase 5 does not show hundreds of jobs.

### Phase 11 — Legal and reputation

No company docket survived disambiguation. Screening lists: no listing found on the date checked (E-30). Trademark application is live, no dispute found (E-31). No breach notice found.

### Phase 12 — Role fit

The senior engineer post is on the locked domain (E-32). It matches the entity. It is on-site in Sample City. Clearance is "ability to obtain," not "must currently hold." Pay band is posted. levels.fyi: **not found**. Visible engineers: 2, both junior-looking "Founding" titles, and the VP Engineering title has an end date (E-15, E-17). Peers are thin. A mentor title was not found.

Candidate reminders, standard for hire mode: keep the offer letter, any written equity promise, pay stubs, and signed agreements in personal files. Do not take company code or customer data.

## Red flags (ranked)

| Severity | Flag | Evidence | Rubric note |
| --- | --- | --- | --- |
| 4 | Press round of $40 million does not match the only Form D, which reports $4.2 million. | E-22, E-23, E-33 | Unverifiable traction number that conflicts with a filing. Not a 5: a later unfiled round is still possible, and that possibility is a gap. |
| 4 | Proposal claims 10 years of municipal delivery. The company formed in 2024. | E-27, E-01 | Experience predating incorporation. Would be a 5 if the reader were relying on that past performance to win work. |
| 4 | Homepage claims agency trust and a FedRAMP authorization. No awards found. Docs describe the host's authorization, not the company's own. | E-04, E-25, E-26 | Inflated authorization. Hire mode does not depend on FedRAMP, so this stays 4. Partner or invest mode would raise it to 5. |
| 4 | Product company with 2 visible engineer titles and 8 sales or BD titles, sample of 22. | E-15 | Team of sales without a visible build bench. |
| 4 | VP Engineering and Head of Delivery ended within the last six months. | E-17 | High exec churn in the function the role would join. |
| 3 | About page states a sibling on the board. No independent confirmation, and no related-party dollars. | E-13, E-14 | Family-run pattern at the company-claimed level. |
| 3 | Seven of nine reviews landed in ten days, all short and five-star. | E-20 | Burst. Discount the cluster. Not scored as proven astroturfing. |
| 3 | Two older reviews describe long hours and a shared house for new hires. | E-21 | Grind or co-living signal, hire weight, still thin. |
| 3 | Main external article reads as sponsored. It promises hundreds of jobs the people sample does not show. | E-28, E-15 | Sponsored press plus a jobs promise. |
| 3 | Account-executive posting text is about five months old. | E-19 | Reposted req. |
| 3 | Spotlighted engineer is no longer in the people sample. | E-18 | Spotlight, then gone. |
| 2 | "Founding" titles cover most of a 22-person sample. | E-15 | Title inflation. |

Aged domain is omitted here on purpose. It is a score-1 note in phase 1.

## Green flags

| Flag | Evidence | Why it counts |
| --- | --- | --- |
| Legal name, formation date, and active status are on a registry and match the privacy page. | E-01, E-02 | The entity is real. The scan is not about a ghost brand. |
| Same-name lawsuit was kept off Founder A. | E-11 | Disambiguation was done in public, not by assumption. |
| Founder B's timeline matches an officer filing. | E-12 | One leader's history is corroborated. |
| SAM registration is active, with a UEI and CAGE. | E-24 | Paperwork exists. It is not an award, and it is not used as one. |
| Screening lists had no hit on the date checked. | E-30 | A negative search was recorded. |
| Trademark application is in the company's name. | E-31 | A filing exists for the brand. |
| The engineer posting names the locked entity and prints a pay band and a clearance line that can be quoted. | E-32 | The seat is real even though the verdict does not recommend it. |

## Gaps

| What you wanted | Where you looked | Query or path | Date | Result |
| --- | --- | --- | --- | --- |
| Named customers | Company domain | site pages for customers and case studies | 2026-12-04 | not found |
| Degree record for Founder A | Public commencement index | "Founder A" "State Sample University" commencement | 2026-12-04 | not found |
| Independent proof of the sibling claim | Filings and news | "Founder A" sibling director "Example Co." | 2026-12-04 | not found |
| Median tenure | Profile sample | start dates on the 22 profiles | 2026-12-04 | not found — dates missing on more than half |
| Reddit and Blind | Both sites | site searches for "Example Co." | 2026-12-04 | not found |
| Older review full text | Review site | second two-star review | 2026-12-04 | not found (login wall) |
| WARN notice | State labor list | "Example Co., Inc." WARN | 2026-12-04 | not found — sample of 22 is under the usual threshold |
| PitchBook round page | PitchBook | legal name | 2026-12-04 | not found (paywall) |
| Investor portfolio confirmation | Investor sites named in the press release | "Example Co." portfolio | 2026-12-04 | not found |
| Runway inputs | Filings | cash balance | 2026-12-04 | not found — runway not estimated |
| Subawards under another prime | Award systems | legal name and UEI | 2026-12-04 | not found — a hidden subcontract is still possible |
| Breach notice | Notice search | "Example Co." "data breach" | 2026-12-04 | not found |
| levels.fyi band | levels.fyi | "Example Co." engineer | 2026-12-04 | not found |
| Payroll-miss tip | News, WARN, reviews | "Example Co." payroll OR "missed payroll" | 2026-12-04 | not found |

## Verdict

```text
Verdict (hire): pass — the $40 million press claim conflicts with a $4.2 million Form D, the proposal's 10 years of delivery predate a 2024 incorporation, and the engineering bench is two visible titles under recent exec exits.
```
