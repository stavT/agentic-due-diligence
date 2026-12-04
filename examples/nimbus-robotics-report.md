# Diligence report: Nimbus Robotics

Closed-corpus scan. Sources are the files in `examples/nimbus-robotics` only. No web search was run. People, companies, and documents in that packet are fictional and were treated as the record.

## Run header

| Field | Value |
| --- | --- |
| Target URL | nimbusrobotics.example (homepage capture dated 2026-11-30) |
| Mode | invest |
| Role | n/a |
| Date checked | 2026-12-03 |
| Entity locked | yes |
| Analyst | agent |

Invest-mode scan. The requester did not name a mode or a role, so the mode is the default, invest. The question is whether the capital, product, and control story in the packet can be underwritten.

## Leads from the requester

| Lead | Given by | Corroboration | Result |
| --- | --- | --- | --- |
| None provided. | | | |

## Entity lock

| Field | Value | Source | Confidence |
| --- | --- | --- | --- |
| Legal name | Nimbus Robotics Inc. | examples/nimbus-robotics/registry.md | verified |
| Formation state and file number | Sample State. File number not in the excerpt. | examples/nimbus-robotics/registry.md | verified for the state; file number not found |
| Formation date | 2024-03-11 | examples/nimbus-robotics/registry.md | verified |
| Registered agent | Described only as "a filing service." Name and address are not in the excerpt. | examples/nimbus-robotics/registry.md | verified for that description |
| Principal office | Not stated. The excerpt says a prior entity was at the same address. Street, city, and office type (agent mill, coworking, or residence) are not in the excerpt. | examples/nimbus-robotics/registry.md | verified for the same-address note only |
| Domain and creation date | nimbusrobotics.example, homepage captured 2026-11-30. Registrar and creation date are not in the packet. | examples/nimbus-robotics/website.md | company-claimed |
| Lookalikes rejected | No other Nimbus entity is in the packet. Skyline Drone Co LLC is a different legal name at the same address, dissolved 2023-12, and is recorded as a predecessor, not a name collision. | examples/nimbus-robotics/registry.md | verified |

Checklist:

- [x] Legal name, including the suffix: Nimbus Robotics Inc.
- [x] State of formation: Sample State. File number: not found
- [x] Formation date: 2024-03-11
- [ ] Registered agent name and agent address: excerpt says "a filing service" only
- [ ] Principal office street and type: not in the excerpt
- [x] Domain seen: nimbusrobotics.example. Registrar and creation date: not found
- [x] Lookalikes: no second Nimbus in the packet. Skyline Drone Co LLC separated by legal name and a 2023-12 dissolution

The registry legal name and the site brand match, and the packet contains one of each. The lock is that pair. Missing file number and street do not point at a second company inside this corpus.

## Evidence log

| id | claim | source URL | confidence | verified? |
| --- | --- | --- | --- | --- |
| E-01 | The Sample State registry excerpt lists Nimbus Robotics Inc. as incorporated on 2024-03-11, with the registered agent described as a filing service. | examples/nimbus-robotics/registry.md | verified | yes |
| E-02 | The same excerpt says a prior entity at the same address is Skyline Drone Co LLC, dissolved 2023-12, with Dana Reyes listed as manager. | examples/nimbus-robotics/registry.md | verified | yes |
| E-03 | The homepage capture dated 2026-11-30 on nimbusrobotics.example says "Nimbus builds autonomous warehouse drones trusted by Fortune 500 logistics leaders." | examples/nimbus-robotics/website.md | company-claimed | no |
| E-04 | The same homepage capture says "Deployed in 40+ facilities." | examples/nimbus-robotics/website.md | company-claimed | no |
| E-05 | The same homepage capture says "SOC 2 compliant." | examples/nimbus-robotics/website.md | company-claimed | no |
| E-06 | The same homepage capture says "Backed by top-tier investors." | examples/nimbus-robotics/website.md | company-claimed | no |
| E-07 | The team page lists CEO Dana Reyes, CTO (position open), VP Sales Marco Lind, and Head of Growth Priya Oduya. | examples/nimbus-robotics/website.md | company-claimed | no |
| E-08 | Careers lists 6 open roles, all Sales/BD, and no engineering roles. | examples/nimbus-robotics/website.md | company-claimed | no |
| E-09 | The trust-page capture says the "SOC 2 compliant" link goes to the cloud host's SOC 2 report, not a Nimbus audit. | examples/nimbus-robotics/security.md | company-claimed | no |
| E-10 | A Form D note dated 2025-08 reports $3.1M sold of $12M offered, and says investors are not disclosed. | examples/nimbus-robotics/funding.md | verified | yes |
| E-11 | A TechWire sponsored post dated 2025-09 says "Nimbus raises $12M to scale." | examples/nimbus-robotics/press.md | company-claimed | no |
| E-12 | A Local Business Journal item dated 2026-02 describes a Nimbus pilot with a regional grocer: one site, 90 days. | examples/nimbus-robotics/press.md | secondary | no |
| E-13 | The press packet states there are no customer quotes and no named Fortune 500 customer. | examples/nimbus-robotics/press.md | secondary | no |
| E-14 | An anonymous review line dated 2026-04, attributed to a former engineer, says "Demos are teleoperated, not autonomous." | examples/nimbus-robotics/reviews.md | unverified | no |
| E-15 | An anonymous review line dated 2026-07 says "Average engineer stays ~7 months." | examples/nimbus-robotics/reviews.md | unverified | no |
| E-16 | An anonymous review line dated 2026-05 says "Great sales culture!" | examples/nimbus-robotics/reviews.md | unverified | no |
| E-17 | The headcount table lists total, engineering, and sales as 14, 8, and 3 in 2025-06; 19, 6, and 8 in 2025-12; 13, 3, and 8 in 2026-06; and 11, 2, and 8 in 2026-11. | examples/nimbus-robotics/linkedin-headcount.csv | secondary | no |

## Findings by phase

### Phase 1 — Entity and registry

The registry excerpt and the homepage are the same brand: Nimbus Robotics Inc., formed in Sample State on 2024-03-11 (E-01, E-03). The registered agent is described as a filing service, which is recorded and not scored. The excerpt does not give a file number, an agent address, or a street. It does say Skyline Drone Co LLC sat at the same address and was dissolved in 2023-12, with Dana Reyes listed as manager (E-02). That is a prior legal entity, separated by name. No other Nimbus company is in the packet.

### Phase 2 — Product reality

The homepage, in the company's words, sells autonomous warehouse drones trusted by Fortune 500 logistics leaders, deployed in 40+ facilities, SOC 2 compliant, and backed by top-tier investors (E-03, E-04, E-05, E-06). The trust-page capture says the SOC 2 link is the cloud host's report (E-09). The only third-party deployment in the packet is a Local Business Journal pilot: one site, 90 days, a regional grocer with no name and no quote (E-12, E-13). Pricing, docs, a demo, and public code are not in the packet. An anonymous line says demos are teleoperated (E-14). That line is an allegation about a post, not proof of how the product works.

### Phase 3 — Founders and leadership

The team page names Dana Reyes as CEO, leaves the CTO seat open, and names Marco Lind (VP Sales) and Priya Oduya (Head of Growth) (E-07). The registry lists Dana Reyes as manager of Skyline Drone Co LLC, dissolved 2023-12, before this incorporation on 2024-03-11 (E-01, E-02). The packet does not say why Skyline was dissolved. No prior-role timeline, credential record, court record, or regulatory record for Reyes, Lind, or Oduya is in the packet.

### Phase 4 — Family, nepotism, and governance

No relative, board roster, holding company, or related-party dollar amount is in the packet. The Form D note says investors are not disclosed, so no related-person names were available (E-10). The Skyline note is a prior company and a repeated personal name (E-02). It is not a family finding.

### Phase 5 — People patterns

The people sample is the headcount table, four month-rows, not a set of opened profiles (E-17). Latest row, 2026-11: 11 people, engineering 2, sales 8. Prior rows: 2025-06, 14 people, engineering 8, sales 3; 2025-12, 19 people, engineering 6, sales 8; 2026-06, 13 people, engineering 3, sales 8. From 2025-12 on, the sales column is 8 and is larger than the engineering column. Engineering in the table moves from 8 (2025-06) to 2 (2026-11). The unlabeled remainder in 2026-11 is 1 person (11 minus 2 minus 8). The team page shows four leadership seats and an open CTO (E-07). Careers shows 6 open roles, all sales or business development (E-08). Median tenure was not computed: the table has no person-level start dates. The "~7 months" sentence is one anonymous line (E-15), not a median of 15 or more profiles.

### Phase 6 — Employee sentiment

The review file is three anonymous lines. Sample size is 3. Dates are 2026-04, 2026-05, and 2026-07 (E-14, E-15, E-16). There is no star score and no same-week cluster of identical top scores. The teleoperation line and the tenure line stay unverified. The file header calls the lines anonymous and unverified. No review-site URL is in the packet.

### Phase 7 — Layoffs and stability

No WARN notice, layoff tracker, credit rating, or private-equity sponsor is in the packet. The headcount table shows the total at 19 in 2025-12 and 11 in 2026-11, and engineering at 8 in 2025-06 and 2 in 2026-11 (E-17). Those cells are not a layoff notice. A missing notice does not prove that nobody left. The latest total, 11, is under the size where a WARN notice is typical. Private-equity leverage is not applicable: the Form D names no sponsor (E-10).

### Phase 8 — Funding and investors

The Form D note dated 2025-08 says $3.1M sold of $12M offered, investors not disclosed (E-10). The TechWire sponsored post dated 2025-09 says "Nimbus raises $12M to scale" (E-11). The two amounts are both kept. $12M is the offering amount on the Form D. $3.1M is the amount sold. Nothing in the funding note shows a later priced round. No investor is named, so "top-tier investors" (E-06) has no portfolio page behind it. No valuation is in the packet. Runway: not estimated — cash was not found, and no burn figure was assumed.

### Phase 9 — Government and contracts

The homepage capture states no government, defense, or public-sector contract claim. The packet has no SAM registration, UEI, CAGE, or award row. **not found.**

### Phase 10 — Press and PR

The packet has two press items. The round headline is a sponsored TechWire post (E-11). The Local Business Journal item is the one-site, 90-day pilot and includes no customer quote (E-12, E-13). No award page is in the packet. The sponsored post is the only coverage of the raise.

### Phase 11 — Legal and reputation

No docket, lien, trademark, sanctions listing, export-list listing, or breach notice for Nimbus Robotics Inc. is in the packet. **not found.** E-14 is a product allegation, not a case caption, and it is not attached as a lawsuit.

### Phase 12 — Role fit

skipped — mode is invest

## Red flags (ranked)

| Severity | Flag | Evidence | Rubric note |
| --- | --- | --- | --- |
| 5 | Homepage says "SOC 2 compliant." The trust page points at the cloud host's SOC 2 report. | E-05, E-09 | Inflated certification: a host authorization presented as the company's own. Invest mode would rely on that claim. Blocking on product truth. |
| 4 | Sponsored post says Nimbus raised $12M. The Form D says $3.1M sold of $12M offered. | E-10, E-11 | Press amount and Form D amount disagree. Not a 5: $12M is the offering amount on the same notice, and a later close is absent from the packet rather than disproved. |
| 4 | Homepage says Fortune 500 trust and deployment in 40+ facilities. The only third-party item is a one-site, 90-day grocer pilot, with no named Fortune 500 customer. | E-03, E-04, E-12, E-13 | Unverifiable traction. Not raised to 5: no filing contradicts the facility count, and the journal does report a pilot. |
| 4 | As of 2026-11 the table shows 2 engineering and 8 sales out of 11, the CTO seat is listed open, and all 6 open roles are sales or BD. | E-07, E-08, E-17 | Higher of two rows: builders are a minority (that row is 3) and the build function has no remaining lead (that row is 4). No departure date was in the packet. |
| 3 | The only coverage of the raise is a sponsored TechWire post. | E-11 | Sponsored article as the source for the round. The journal covers a pilot, not the financing. |

The anonymous teleoperation line (E-14) and the "~7 months" line (E-15) are not scored. Each is one unverified sentence.

## Green flags

| Flag | Evidence | Why it counts |
| --- | --- | --- |
| Sample State registry lists Nimbus Robotics Inc. with incorporation date 2024-03-11. | E-01 | A formation record exists for the legal name on the site. |
| The Form D note states amount sold ($3.1M) and amount offered ($12M) for a 2025-08 notice. | E-10 | The sold amount is on a filing. The headline mismatch is scored above and is not smoothed out here. |
| Local Business Journal describes a 90-day pilot at one grocer site. | E-12 | A third party reported a deployment. It is one site, and the grocer is unnamed. |

## Gaps

| What you wanted | Where you looked | Query or path | Date | Result |
| --- | --- | --- | --- | --- |
| File number | Registry excerpt | Nimbus Robotics Inc. file number | 2026-12-03 | not found |
| Registered agent name and address | Registry excerpt | registered agent | 2026-12-03 | not found beyond "a filing service" |
| Principal office street and office type | Registry excerpt | principal office | 2026-12-03 | not found |
| Domain registrar and creation date | Packet | nimbusrobotics.example WHOIS | 2026-12-03 | not found |
| Other Nimbus entities | Packet | "Nimbus Robotics" | 2026-12-03 | not found |
| Named Fortune 500 customers, pricing, docs, demo, public code | website.md, press.md, and the rest of the packet | customers, pricing, docs, GitHub | 2026-12-03 | not found |
| Grocer name or a customer-side quote | press.md | regional grocer pilot | 2026-12-03 | not found |
| Why Skyline Drone Co LLC was dissolved | registry.md | Skyline dissolution | 2026-12-03 | not found |
| Prior roles, credentials, court, or regulatory records for Dana Reyes, Marco Lind, Priya Oduya | Packet | each name | 2026-12-03 | not found |
| Relatives, board, holding company, related-party amounts | Packet | governance and related party | 2026-12-03 | not found |
| Investor names, Form D related persons, valuation, cash | funding.md | investors, valuation, cash | 2026-12-03 | not found. Runway not estimated |
| Priced round after the 2025-08 Form D | funding.md | priced round after 2025-08 | 2026-12-03 | not found. The funding note says none was found |
| Person-level profiles, start dates, median tenure, exec end dates, next employers | linkedin-headcount.csv and website.md | profiles and tenure | 2026-12-03 | not found. E-15 was not used as a median |
| Job post dates or a repeated req | website.md careers | role dates | 2026-12-03 | not found |
| WARN notice, layoff tracker, credit rating, PE sponsor | Packet | WARN, layoff, sponsor | 2026-12-03 | not found |
| SAM, UEI, awards, or a government claim | Packet | Nimbus Robotics Inc. contract | 2026-12-03 | not found |
| Dockets, liens, trademarks, sanctions, export lists, breach notices | Packet | Nimbus Robotics Inc. legal | 2026-12-03 | not found |
| Review-site scores or full threads | reviews.md | review URL | 2026-12-03 | not found. The file is three lines and has no URL |

## Verdict

```text
Verdict (invest): pass — the site says the company is SOC 2 compliant, and the trust page points at the cloud host's report rather than a Nimbus audit.
```
