# Phase 11 — Legal and reputation

This file is the full phase module. Start at [SKILL.md](../SKILL.md). Shared references live in [startup-due-diligence/references](../../startup-due-diligence/references/).

Rules: [AGENTS.md](../../../AGENTS.md). Name the court, the list, or the docket. Do not convict anyone in a paragraph.

## Goal

Find lawsuits, liens, judgments, trademark fights, export-control or sanctions listings, and public breach reports that belong to the locked entity or to a leader you already disambiguated in phase 3.

## Sources

- CourtListener and PACER for federal cases. State court search portals where the company operates and where it is formed.
- County lien and judgment indexes, when they are public.
- USPTO trademark status (TSDR and the trademark search). A registration is not a dispute. Look for office actions and oppositions only if you are claiming a fight.
- Consolidated screening lists and export entity lists maintained by the relevant government. Search the legal name and any former name from phase 1. Record the list name and the date you checked.
- State attorney-general breach notices and public breach reports. A password-dump rumor with no notice is `unverified`.

Same-name companies will dominate this search. Require the legal suffix, the state, or the address before you attach a case.

## Queries

```text
"<LEGAL_NAME>" (lawsuit OR sued OR plaintiff OR defendant OR "class action")
"<LEGAL_NAME>" (lien OR judgment OR "default judgment" OR garnishment)
"<LEGAL_NAME>" (trademark OR infringement) site:uspto.gov
"<FOUNDER>" lawsuit OR sued
"<LEGAL_NAME>" ("data breach" OR "notice of breach" OR "security incident")
"<LEGAL_NAME>" ("entity list" OR "specially designated" OR debarred OR "excluded parties")
```

## What to extract

| Item | Fields |
| --- | --- |
| Case | Caption, court, number if public, year, role (plaintiff or defendant), status, one-sentence subject. |
| Employment cases | Note them. Do not reprint allegations as facts. |
| Lien or judgment | Amount, creditor, date, status (open or released). |
| Trademark | Mark, serial or registration number, status, opponent if any. |
| Sanctions or export listing | List name, date checked, exact name match or **no listing found**. |
| Breach | Notice date, who notified, what was exposed if the notice says, or **not found**. |

## Red-flag signals

| Signal | Typical score |
| --- | --- |
| A registry strike-off or dissolution notice, including one later discontinued | 3 | An entered insolvency or winding-up order is 5. |
| Exact-name hit on a sanctions, export, or debarment list | 5 |
| Open judgment for fraud, wage theft, or a contracting ban | 5 |
| Employment suits as a pattern (several, recent), not a single filing | 4 |
| A single employment filing with no outcome | 2 or 3 — allegation only |
| Trademark opposition that threatens the product name | 3 |
| Public breach notice with a slow or contradictory company account | 4 |
| No listing found on a screening list | no score — write the list name and the date; a green note, not a medal |

Rejected same-name cases go in the entity lock or in Gaps. They are not flags.

## How to verify

1. Search the legal name, then the brand, then former names.
2. Open the docket or the notice. Quote status and date.
3. If the caption's address or state does not match the lock, reject it in writing.
4. For screening lists, record the negative search. "Not on list X as of <date>."
5. Do not add allegations from a complaint into Findings without the words "the complaint alleges."
