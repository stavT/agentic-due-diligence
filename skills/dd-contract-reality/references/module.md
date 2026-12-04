# Phase 9 — Government and contract reality

This file is the full phase module. Start at [SKILL.md](../SKILL.md). Shared references live in [startup-due-diligence/references](../../startup-due-diligence/references/).

Rules: [AGENTS.md](../../../AGENTS.md). Use this phase whenever the company mentions government, defense, federal, state, or city customers. If they make no such claim, search once, write **not found**, and move on.

## Goal

Compare contract language on the website to award systems. Decode the phrases that sound like contracts and are not.

## Sources

- SAM.gov entity registration: UEI, CAGE code, registration status, expiration, purpose of registration. https://sam.gov
- USAspending (https://www.usaspending.gov) and FPDS (https://www.fpds.gov) for awards. Prime and subawards when the search offers both.
- SBIR.gov award search: https://www.sbir.gov
- Agency contract announcements and DoD release archives. A photo with a general is not an award.
- GSA schedule lookups. A schedule is a price list you may buy from. It is not a funded order.
- City and county procurement portals, and PDFs of proposals. These often say more than the marketing site.

## Queries

```text
"<LEGAL_NAME>" UEI OR CAGE site:sam.gov
"<LEGAL_NAME>" site:usaspending.gov
"<LEGAL_NAME>" site:fpds.gov
"<LEGAL_NAME>" site:sbir.gov
"<COMPANY>" (FedRAMP OR "Authority to Operate" OR ATO OR CMMC OR "contract vehicle")
"<COMPANY>" (awardable OR "GSA schedule" OR "sole source" OR subcontract)
filetype:pdf "<COMPANY>" (proposal OR RFP OR RFQ OR "statement of work")
"<COMPANY>" ("years of experience" OR "past performance") (federal OR agency OR municipal OR county)
```

## What to extract

| Field | Rule |
| --- | --- |
| SAM registration | Status, UEI, CAGE, expiration, date checked. Active registration is not an award. |
| Awards | Agency, amount, date, prime or sub, NAICS if shown, URL. |
| SBIR / STTR | Phase, agency, year, amount. |
| Claimed vehicles | Quote the sentence (FedRAMP, ATO, CMMC, "awardable," "partner"). |
| Proposal PDFs | Who wrote it, the experience years it claims, the date on the cover. |

### Decode inflated claims

| They say | What it often is | How to write it |
| --- | --- | --- |
| "Awardable" or listed in a marketplace | A directory entry | Not a contract. Score it if they call it revenue or past performance. |
| FedRAMP or ATO "through" a cloud host | The host's authorization, inherited | Not the company's own authorization, unless they hold a separate package you opened. |
| Partner of a large reseller or integrator | A catalog or teaming line | Not delivery, unless an award names them. |
| Years of experience that start before the formation date | Founder résumés relabeled as company past performance | Phase 1 date wins. Score with the rubric. |
| "In discussions with" an agency | A claim | `company-claimed`. Search awards before you repeat it. |

## Red-flag signals

| Signal | Typical score |
| --- | --- |
| Contract, authorization, or past-performance claim that the award systems contradict | 5 if the decision depends on it, else 4 |
| Experience years that predate incorporation, used in a proposal | 4, or 5 on a bid the reader would join or fund |
| Active SAM registration and no awards, while the site says they are trusted by agencies | 4 |
| SBIR phase I presented as a production program | 3 |
| No gov claims and no awards | no score — one line, not found |

## How to verify

1. Search SAM for the legal name. Record UEI and status or **not found**.
2. Search USAspending and FPDS for the legal name and the UEI.
3. Put each marketing claim next to the award row that would prove it.
4. If the proof is missing, the finding is "claim X, no award found on <date>," not "they have never worked with the government." A subcontract under another prime can be hard to see. Say that in Gaps when it applies.
5. For a proposal PDF, compare the cover date and the experience section to the formation date.
