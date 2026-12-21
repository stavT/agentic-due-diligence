# Phase module - DeepTech, hardware & university spin-offs

This file is the full phase module. Start at [SKILL.md](../SKILL.md). Shared references live in [startup-due-diligence/references](../../startup-due-diligence/references/).

Rules: [AGENTS.md](../../../AGENTS.md). Entity lock from phase 1 is required.

## Goal

Separate verified physical performance, patent protection, manufacturability, and certification status from lab demos, patent-pending marketing, and grant headlines.

## Sources

- Patent registries: Google Patents, Espacenet (EPO), USPTO, WIPO PATENTSCOPE (verify assignee matches locked legal entity or disclosed TTO licensor).
- Certification and regulatory databases: CE/NANDO, UL Product iQ, FCC ID, FDA 510(k)/PMA/De Novo, EUDAMED, ISO/TUV public certificates.
- Peer-reviewed papers, preprints, theses, and public grant databases (CORDIS, NSF, SBIR, national R&D portals).
- University technology transfer office (TTO) disclosures, spin-off announcements, and faculty affiliation pages.
- Field deployment proof: pilot partner announcements from the customer domain, test-lab reports, trade-show teardowns, or third-party benchmarks.
- Supply-chain and manufacturing indicators: contract manufacturer disclosures, job ads for DFM/NPI/quality/compliance roles, FCC/customs/import filings where public.

## Queries

```text
"<LEGAL_NAME>" OR "<COMPANY>" site:patents.google.com
"<FOUNDER>" patent OR "invention" OR "PCT" OR "WO20"
"<COMPANY>" (CE OR UL OR FCC OR FDA OR ISO OR TUV) certificate OR "certified"
"<COMPANY>" ("TRL" OR "pilot" OR "field trial" OR "demonstrator") -site:<DOMAIN>
"<COMPANY>" ("spin-off" OR "spinout" OR "technology transfer" OR "licensing")
"<COMPANY>" (grant OR "SBIR" OR "Horizon" OR "CORDIS")
"<TECHNOLOGY>" alternative OR incumbent benchmark cost
```

## What to extract

| Dimension | What to write |
| --- | --- |
| Physics & lab-to-scale | Claimed energy, mass, efficiency, cycle life, or throughput vs. public benchmarks and basic physical limits. Mark unverified claims `company-claimed`. |
| TRL & field maturity | Distinguish benchtop/lab demo (TRL 3-4), prototype in controlled environment (TRL 5-6), operational field unit (TRL 7-8), and commercial series (TRL 9). Note maintenance, power/battery swaps, wear, and cleaning requirements. |
| Patents, IP & FTO | Patent/application numbers, filing date, status (pending vs. granted), geographies, and **exact assignee**. Note if assigned to a university, founder personally, or different entity. Remember: a granted patent does not prove freedom-to-operate (FTO). |
| BOM, DFM & target margin | Public evidence of bill of materials, manufacturing readiness, contract manufacturer, warranty/commissioning load, and unit-cost trajectory. |
| FOAK & working capital | Capital needed for first-of-a-kind (FOAK) production or hardware-as-a-service inventory financing; disclosed lead times. |
| Certifications & liability | Required standards (CE, UL, FCC, Machinery Directive, MDR/FDA, fire safety, product liability), current status, and typical remaining timeline/cost. |
| University spin-off / TTO terms | Disclosed university equity, royalty stack, background IP assignment, and whether key researchers are full-time at the company. |
| 5-year obsolescence risk | Cheaper passive, software, or incumbent alternatives that could erase the differentiation before scale. |

## Red-flag signals

| Signal | Typical score |
| --- | --- |
| Claims violate basic energy, mass, or thermodynamic balances with no independent third-party test report | 5 |
| Core patent claimed as "ours" is assigned to an unrelated entity, a founder personally, or an expired/abandoned filing | 4, or 5 in invest when IP is the moat |
| Regulatory approval (FDA, MDR, CE safety, fire, UL) implied as "in market" when no filing or certificate exists in public registries | 4, or 5 if selling regulated hardware |
| Lab benchtop demo (TRL 3-4) presented as commercial field-ready deployment (TRL 7-9) | 4 |
| University spin-off founders remain part-time faculty/researchers with undisclosed TTO licensing or royalty terms | 3, or 4 if full-time leadership is claimed |
| Hardware-heavy business relies on grants and LOIs with no named independent pilot site or contract manufacturer | 3 |
| Patent application cited as "patented" (pending vs. granted confusion) | 3 |
| Granted patents assigned to the locked entity, independent third-party test results, active regulatory certification, and named field pilots | green flag, not a red flag |

No public patent is **not** automatically a red flag if the company relies on trade secrets. Write **not found** and note whether trade secrets are stated.

## How to verify

1. Pull the exact patent or publication number and verify **assignee, status (pending vs. granted), and priority date** on Google Patents or Espacenet.
2. For any certification claim (`CE`, `UL`, `FDA`, `FCC`, `ISO`), check the corresponding public registry instead of trusting a badge on the website.
3. For any pilot or field-trial claim, check at least one source outside the company domain (customer press release, university news, public grant record).
4. Separate grant/non-dilutive funding from commercial revenue. Never mix the two.
5. Put **not found** in Gaps for BOM, FTO opinions, TTO licenses, or certification status that cannot be verified from public sources. Do not guess timelines or margins.
