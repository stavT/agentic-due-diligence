# Phase 8 — Funding and investors

This file is the full phase module. Start at [SKILL.md](../SKILL.md). Shared references live in [startup-due-diligence/references](../../startup-due-diligence/references/).

Rules: [AGENTS.md](../../../AGENTS.md). Amounts come from documents. A repeated number in the press is still one claim.

## Goal

Match what the company says it raised to what filings and investors say. Judge investor quality only from those investors' public record. Any runway figure is an estimate with the formula shown, or it is **not estimated**.

## Sources

- SEC EDGAR full-text search: https://www.sec.gov/edgar/search/ — Form D, and any later exempt-offering filings.
- Form D fields that matter: issuer name, date of first sale, total amount sold, total offering amount, related persons, exemptions claimed.
- Press releases and investor posts. `company-claimed` unless the investor's own site states the round.
- Crunchbase and PitchBook as indexes. Visible fields only. A paywall is a gap. Do not paste numbers from memory of what those products "usually show."
- State securities notices where the public search is free.
- Hiring pace from phase 5 as a weak cross-check, never as a dollar amount.

## Queries

```text
"<LEGAL_NAME>" "Form D" OR "Notice of Exempt Offering"
site:sec.gov "<LEGAL_NAME>"
"<COMPANY>" ("raised" OR "funding" OR "series" OR seed) ($ OR million)
"<INVESTOR>" "<COMPANY>" (lead OR investment OR portfolio)
"<COMPANY>" (valuation OR "post-money" OR "pre-money")
```

Search the legal name on EDGAR. Brand-name searches miss issuers.

## What to extract

| Field | Rule |
| --- | --- |
| Each round | Date, amount, instrument if stated, named investors, source, confidence. |
| Form D vs. press | Put the two numbers in two rows when they differ. |
| Related persons on Form D | Names. Hand them to phase 4. |
| Investor track record | Other public portfolio outcomes you actually opened. "Good investor" is not a finding. |
| Undisclosed round | A lead only: hiring or a new director without a filing. Do not invent the amount. |
| Valuation | Only if a filing or a named article states it. Otherwise **not found**. |
| Runway | See below. |

### Runway estimate

If a filing states cash and cash used in operations, estimate months as cash divided by that outflow over the period the filing states. Show the arithmetic and label it an estimate from the filing. Otherwise write this block, or write `Runway: not estimated — inputs not found.`

```text
Runway (estimate, not a fact):
- Cash: <source or "not found">
- Monthly burn assumption: <headcount sample> x <fully loaded monthly cost you state>
- Months: cash / burn
- What would change it: revenue, new round, cuts
```

Pick a cost assumption and show it ("this run used $20,000 fully loaded per person per month"). That number is yours. Label the whole line an estimate. Never call it verified.

## Red-flag signals

| Signal | Typical score |
| --- | --- |
| Press amount and Form D amount disagree | 4, or 5 if the larger number is doing work in an invest decision and no later filing explains it |
| A reported round names its investors, and no filing contradicts the amount | 3. A missing Form D is a gap. Do not raise it to 4 because the number is large or is used in a pitch. |
| A directory, aggregator, or jobs profile shows an older round after a later round is in a press report or a filing | 2. Write it as a gap. Do not treat the later round as fabricated, and do not use the directory as a contradicting filing. |
| No filing, no investor name, and a specific round size in the pitch | 4 in invest, 3 otherwise |
| A named officer gives a calendar date for profitability or for a next round, the evidence freeze is after that date, and there is no confirmation and no later round | 3. Do not use this row when the date is still ahead of the freeze. Do not raise it to 4 or 5. |
| Valuation with no source | 3, and do not repeat the number in the verdict |
| Investor page does not list the company, while the company lists the investor | 3 |
| Related persons on Form D overlap the board in a way phase 4 should score | hand off to phase 4 — do not double-count |
| Filing, investor post, and amount all agree | green flag |
| The filing states substantial doubt, a material uncertainty relating to going concern, that continuation depends on financing that is not guaranteed, or cash that does not cover the burn or obligations in that filing | score once, from the rubric | Quote it in findings. Do not also score it as leverage. |

Undisclosed does not mean illegal. Many companies file late or not in a way your search found. Say "no Form D found on <date>" rather than "they hid the round."

## How to verify

1. Search EDGAR for the legal name. Open the Form D index and the XML or HTML notice.
2. Quote amount sold, date, and related persons.
3. Open the press release that states a number. If it is not the same number, keep both.
4. Open the lead investor's portfolio page. Presence is `secondary` support. Absence is a gap, not proof the deal is fake.
5. If you estimate runway, show every input. If an input is missing, do not estimate.
