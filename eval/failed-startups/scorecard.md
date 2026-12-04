# Scorecard

Invest mode. `pass` means do not invest (the failure word). `watch` means caution. `invest` means go.

Scans ran in fresh contexts that were not given these answer keys. The harness cannot switch web tools off. Each agent was instructed to use only its pack, and each report's first line says it made no web calls.

Freeze dates are the latest item allowed into the pack.

| Company | Outcome and date | Verdict before | Caught | Key misses before the fix |
| --- | --- | --- | --- | --- |
| Sonder Holdings Inc. | Chapter 7 filed 2025-11-14, after Marriott ended the license on 2025-11-07. [8-K](https://www.sec.gov/Archives/edgar/data/1819395/000162828025052329/son-20251107.htm) | watch | partial | Going concern, cash versus lease and debt obligations, repeated cuts, and the founder CEO's resignation were all flagged, but going concern stayed at 4, so the verdict did not become pass. |
| ESS Tech, Inc. | Ceased operations and filed Chapter 7 on 2026-11-13. [8-K](https://www.sec.gov/Archives/edgar/data/1819438/000181943826000091/wk-20261113.htm) | watch | partial | Same pattern: the 2026-08-11 10-Q's going-concern doubt and $10.8 million cash versus $22.4 million of half-year operating cash use were scored 4, not 5. |
| Builder.ai (Engineer.ai Global Limited) | Insolvency proceedings confirmed 2025-05-20. [TechCrunch](https://techcrunch.com/2025/05/20/once-worth-over-1b-microsoft-backed-builder-ai-is-running-out-of-money/) | watch | partial | Revenue restatement, the 2019 mechanism reporting, governance, and the discontinued strike-off notice were flagged. None was a 5, so the verdict stayed watch. The layoff count the company did not confirm stayed at 3. |
| Zimeno, Inc. d/b/a Monarch Tractor | Internal shutdown warning 2025-11-19; assignment for creditors reported from a January 2026 filing; assets to Caterpillar and operations ended April 2026. [TechCrunch, Nov 19](https://techcrunch.com/2025/11/19/monarch-tractor-preps-for-layoffs-and-warns-employees-it-may-shut-down/), [TechCrunch, Apr 15](https://techcrunch.com/2026/04/15/monarch-tractors-collapse-ends-in-with-an-acquisition-by-caterpillar/) | watch | yes | The pack stopped on 2025-11-18. The dealer suit and repeated layoffs were both severity 4. No rerun. |
| Parker | Employees terminated 2026-05-03; Chapter 7 filed 2026-05-07. Distress before that week was not public. [TechCrunch](https://techcrunch.com/2026/05/09/fintech-startup-parker-files-for-bankruptcy/) | pass | no | The word was pass only because the pack has no legal suffix. The scan stopped and never scored the unverifiable volume or the warehouse debt. |
| Yupp (Ber Sarai Labs Inc.) | Founders announced a wind-down on 2026-03-31 for lack of product-market fit. [Company post](https://blog.yupp.ai/winddown/) | watch | yes | Pre-revenue and the missing filing were scored. No false invest verdict. The later wind-down was not in the 2025-06-13 pack. No rerun. |

## Root causes

1. **Severity.** A filing that states going-concern doubt, or cash that does not cover the burn or obligations in that same filing, had no rubric row. The private-equity leverage row does not apply to a public company or a venture-backed one. Scanners parked the fact at 4, and invest `pass` required a 5 on product truth, fabricated traction, sanctions, or hidden control.
2. **Product and traction rows were too narrow.** "No product, while the site claims customers" did not cover a company that sells a real service but a different mechanism than it advertises, or a company that lowers a revenue figure and withholds the old number.
3. **Entity lock was too strict.** One brand, the same founders, and no second entity still stopped the scan when the suffix was absent. The verdict word matched a failure by accident and skipped the credit analysis.
4. **Thin public record.** Parker's collapse and Yupp's product-market-fit decision were not visible on the freeze dates. Yupp was handled. Parker was not reached.

## Fixes on main

Commit `ccfd5e1daba698675c44dbfc3276bce6cb9d5e1f`.

- Rubric rows for going-concern filings, a lowered traction figure, a contradicted product mechanism, and a strike-off notice.
- Invest and partner verdicts treat going-concern doubt and cash that does not cover stated near-term obligations as `pass`.
- A missing suffix with one brand and no competing entity is a gap. The scan continues.
- Funding runway uses cash and operating outflow when a filing states both. The same cash figure is scored once.

## Reruns

| Company | Before | After |
| --- | --- | --- |
| Sonder | watch, going concern at 4 | pass, going concern at 5 |
| ESS Tech | watch, going concern at 4 | pass, going concern at 5 |
| Builder.ai | watch, restatement and mechanism at 4 | pass, both at 5. Strike-off notice at 3. The denied enforcement allegation stayed an allegation at 4. |
| Parker | pass, entity not disambiguated, no other phases | watch. Volume and customer claims at 4. Debt total at 4. The scan did not invent a bankruptcy it could not see. |

Monarch and Yupp were not rerun. Their first verdicts already matched the key.
