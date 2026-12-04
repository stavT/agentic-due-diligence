# Evidence log

One row per claim. A paragraph that mixes three facts needs three rows. Findings in the report cite the id. They do not add new facts.

## Columns

| Column | Rule |
| --- | --- |
| id | `E-01`, `E-02`, in the order you add them. Do not renumber after you have cited them. |
| claim | One sentence. No adjectives you cannot point at ("impressive," "strong," "sketchy"). |
| source URL | The page you opened. If the tool has no stable URL, write `no stable URL`, the query, and the date. |
| confidence | Exactly one of `verified`, `company-claimed`, `secondary`, `unverified`. Definitions are in [AGENTS.md](../../../AGENTS.md). |
| verified? | `yes` only when confidence is `verified`. Otherwise `no`. |

## Labels on purpose

| Situation | Label | verified? |
| --- | --- | --- |
| Registry page shows the formation date | verified | yes |
| The company site states a customer count you cannot match to names | company-claimed | no |
| A news article with a byline states a round amount, and you have not opened a filing | secondary | no |
| A requester says "they missed payroll" and you found nothing public | unverified | no |
| You searched and the record is empty | Do not log a fake claim. Put **not found** in Gaps. | |

## Conflicts

Log both sides. Do not merge them into a softer claim.

| id | claim | source URL | confidence | verified? |
| --- | --- | --- | --- | --- |
| E-12 | Example Co. press release says a $40 million Series A closed in January 2026. | https://example.com/example-co/press/series-a | company-claimed | no |
| E-13 | A Form D notice for Example Co., Inc. reports $4.2 million. | https://example.com/example-co/form-d | verified | yes |

Those two rows are format examples for this template. They are not a real filing. Delete them when you start a real log.

## Quote the field

Prefer "formation date on the registry page is 14 March 2024" over "the company is young." The first sentence can be checked again. The second cannot.

## Do not log

- Conclusions ("therefore the round is fake"). That sentence belongs in Red flags, with both ids cited.
- Advice ("you should pass"). That belongs in the verdict.
- Private personal data. See the operating rules in AGENTS.md.
