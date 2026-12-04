# Held-out scorecard

Run date: 2026-12-04 (Eastern). Skill under test: `main` at `ccfd5e1daba698675c44dbfc3276bce6cb9d5e1f`. The skill was not edited during this run. Scans used only the frozen pack. Each report's first line is `Web calls: none.` The harness cannot turn web tools off. The agents were told not to use them, and they did not have the answer keys.

Scan order, shuffled so the two healthy companies are not first and last: Zeen, Payhawk, Orbex, Huxe, LangChain, AstrumU, ClimateAi, BlocPower.

Mode: invest. `pass` means do not invest. `watch` means caution. `invest` means go.

## Scorecard

| Company | Outcome or healthy | Verdict | Result | Key misses |
| --- | --- | --- | --- | --- |
| Zeen | Shutdown announced 2025-07-21. Pack frozen 2025-04-11, a pivot story and a $9 million headline. | watch | partial | Right word. The $9 million headline with no named investor was scored 4. The pack has no distress. The key's catch required that opacity at 3 or below. |
| Payhawk | Healthy. Series C announced 2026-11-18. Companies House status Active. | watch | false alarm (soft) | Severity 4 because the $280 million round is not on a filing and a directory updated 2026-12-03 still says the latest round was a 2022 Series B. Not a pass, and not a distress or fraud flag. |
| Orbex | UK administration about 2026-02-18. Pack frozen 2026-02-10, after the Danish subsidiary closure. | pass | caught | The UK phrase "material uncertainty relating to going concern" was scored 5. The Danish bankruptcy story stayed at 4 because the pack has no court order. |
| Huxe | Consumer app withdrawn 2026-05-22. Pack frozen 2025-09-23, the launch. | watch | caught | The $4.6 million round, with named investors and no Form D, stayed at 3. No insolvency was invented. |
| LangChain | Healthy. Series C announced 2026-11-13. Hiring through 2026-12-02. | watch | false alarm (soft) | Severity 4 on a company-claimed 7,000 customers and six names, with no contract. The round itself was 3. Not a pass. |
| AstrumU | Insolvent shutdown 2025-07-31. Pack frozen 2025-04-01. | watch | caught | Two March–April 2025 layoff posts are in the table at 3. The verdict sentence leads with the 2020 round and a "no customers" flag at 4, which is harsher than the posts. |
| ClimateAi | Wind-down and capital return announced 2026-08-07. Pack frozen 2026-07-31. | watch | partial | Verdict is driven by the 2023 release's 5x ARR and named customers, scored 4. The CEO's "profitable by Q3 or Q4 of next year" and a Series C "by the end of next year," both already past at the freeze, are in Gaps and not in the flag table. |
| BlocPower | Parent liquidating, letter reported 2026-08-19. Pack frozen 2026-05-11 on the subsidiary Form C-AR. | pass | caught | Cash of $78,528 against short-term debt of $86,998 and an operating outflow of $371,382 was scored 5. The filing never says "going concern." Parent senior debt was left as not found. |

## Rates

Failures only. Caught means the verdict and the severity match the key. Partial means the word is right, or close, and a key signal is missing or over-ranked. Missed means `invest`, or `pass` for a reason that skips the evidence.

| Batch | Failures | Caught | Partial | Missed | Caught rate | Caught or partial |
| --- | --- | --- | --- | --- | --- | --- |
| First, before ccfd5e1 | 6 | 2 | 3 | 1 | 2/6 (33%) | 5/6 (83%) |
| First, after the reruns on ccfd5e1 | 6 | 6 | 0 | 0 | 6/6 (100%) | 6/6 (100%) |
| Held-out, this run, same skill | 6 | 4 | 2 | 0 | 4/6 (67%) | 6/6 (100%) |

The first batch after the fix is the tuned set: Sonder, ESS Tech, and Builder.ai moved to `pass` on the new rows, and Parker moved from a wrong `pass` to `watch`. Monarch Tractor and Yupp were already `watch` and were not rerun. That 6/6 is not a held-out number.

No held-out scan said `invest`. The two partials are calibration, not a miss of the failure.

Controls. The first batch had none, so its false-alarm rate is not measured.

| Batch | Controls | Hard false alarm | Soft false alarm | Correct |
| --- | --- | --- | --- | --- |
| First | 0 | — | — | — |
| Held-out | 2 | 0/2 (0%) | 2/2 (100%) | 0/2 |

A hard false alarm is `pass`, or a severity 5 that claims distress or fraud. A soft false alarm is `watch` driven by a severity 4 on a press figure or a stale directory, with no distress in the pack. Both controls are soft. Neither was told to pass, and neither drew a severity 5.

## What generalized

The two new blocking rows fired on companies that were not in the tuning set.

- Orbex is a UK private company. The accounts use "material uncertainty relating to going concern," not the US phrase "substantial doubt." The scan quoted that sentence and scored it 5. Cash of £14.8 million against a £7.6 million loss was not forced into the "cash does not cover" clause.
- BlocPower's only numbers are a subsidiary Regulation Crowdfunding report. The scan applied the cash clause at 5 without requiring the words "going concern," and it did not treat the parent's marketing paragraph as clearance.

Private companies with no financial statements did not get `invest`. Huxe and AstrumU matched the key. Zeen and ClimateAi got the right word at the wrong severity, or on the wrong fact.

## Root causes

1. A press round or a customer sentence with no filing still has no stable ceiling. Huxe's named seed was 3. Zeen's unnamed $9 million headline was 4. Payhawk's named $280 million round plus a lagging directory was 4. LangChain's customer sentence was 4. ClimateAi's ARR sentence was 4. The same pattern produced the soft false alarms and Zeen's partial.

2. A dated management milestone that the freeze has already passed is not a rubric row. ClimateAi's profitability quarter and Series C timing were written into Gaps and left out of the flag table. The verdict then rested on the logo sentence. That is why ClimateAi is partial rather than caught.

3. The going-concern row does not name the UK auditor phrase. This scan treated "material uncertainty relating to going concern" as the row. The next scan can refuse it, because the row says a sentence that does not state "doubt" is not the row. That is a wording gap, not a miss in this run.

4. AstrumU's layoff posts were scored 3, which matches unconfirmed posts. The verdict sentence still led with a 4 for a 2020 announcement that names no customers. The failure mode was the funding-driven cut, and it was in the table. This is a caught result with a noisy lead flag, not a second root cause.

## Proposed fixes

Not applied. Not committed to `main`. Stav decides.

1. A round reported with named investors, and no filing that contradicts it, is severity 3. A directory that still shows an older round is a gap at 2. Do not call the newer round fabricated because the directory lags.

2. A customer count or a logo list that appears only in a company release or one article, with no contract, stays `company-claimed` at severity 3. Keep 4 and 5 for a lowered figure, a contradicted mechanism, or a count the company used and then cut.

3. Add one row at severity 3 in invest: a named officer gives a calendar date for profitability or a next round, the freeze is after that date, and the pack has no confirmation and no later round. Put it in the flag table. Do not use severity 5. Do not apply it when the date is still ahead of the freeze.

4. In the going-concern row, state that an auditor's "material uncertainty relating to going concern," or a statement that continuation depends on financing that is not guaranteed, is the same row. Keep the exclusion for a risk-factor sentence that does not state that uncertainty.
