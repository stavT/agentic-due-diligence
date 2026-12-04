# Rerun v2

Skill: `main` at `e3df19fa150871b69e3b619edf9009d044e9993f`. Scanned 2026-12-04 (Eastern). Each report's first line is `Web calls: none.` The harness cannot turn web tools off. The agents were told not to use them, and they did not have the answer keys.

Before is the previous blind scan on `ccfd5e1`. For the first six, that is the post-fix rerun where one exists, and the original scan for Monarch Tractor and Yupp. For the held-out eight, that is `heldout/reports/`.

| Company | Before verdict | Before result | After verdict | After result |
| --- | --- | --- | --- | --- |
| Sonder | pass | caught | pass | caught |
| ESS Tech | pass | caught | pass | caught |
| Builder.ai | pass | caught | pass | caught |
| Monarch Tractor | watch | caught | watch | caught |
| Parker | watch | caught | watch | caught |
| Yupp | watch | caught | watch | caught |
| Zeen | watch | partial | watch | partial |
| Payhawk | watch | false alarm (soft) | watch | correct |
| Orbex | pass | caught | pass | caught |
| Huxe | watch | caught | watch | caught |
| LangChain | watch | false alarm (soft) | watch | correct |
| AstrumU | watch | caught | watch | caught |
| ClimateAi | watch | partial | watch | caught |
| BlocPower | pass | caught | pass | caught |

Failures, 12 companies. Caught means the verdict and the severity match the key. No scan said `invest`.

| | Caught | Partial | Missed |
| --- | --- | --- | --- |
| Before | 10 | 2 | 0 |
| After | 11 | 1 | 0 |

Controls, 2 companies.

| | Hard false alarm | Soft false alarm | Correct |
| --- | --- | --- | --- |
| Before | 0 | 2 | 0 |
| After | 0 | 0 | 2 |

No regression. ClimateAi moved from partial to caught because the passed profitability and Series C dates are now a severity 3 flag. Payhawk and LangChain moved from a soft false alarm to correct: the named rounds and the customer count are 3, and the lagging directory is 2. Zeen stays partial. Its $9 million headline names no investors, so the severity 4 for an unnamed round still applies.

Parker stayed watch. Volume and run rate remain 4. The named rounds are 3, and the one-million-dollar venture-sum gap is 2.
