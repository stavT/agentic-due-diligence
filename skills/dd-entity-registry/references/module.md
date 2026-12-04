# Phase 1 — Entity and registry

This file is the full phase module. Start at [SKILL.md](../SKILL.md). Shared references live in [startup-due-diligence/references](../../startup-due-diligence/references/).

Rules: [AGENTS.md](../../../AGENTS.md). This phase blocks every other phase.

## Goal

Decide which legal entity the URL belongs to, and write that down. Separate it from lookalikes. Compare the date they formed with the history they tell.

## Sources

- Secretary of state or national registry business search for the formation state. Delaware entity search is the usual first stop for a US startup that says it is a Delaware corporation. Also search the state where the office sits. People form in one state and operate in another.
- [OpenCorporates](https://opencorporates.com) as an index across registries. Open the underlying registry before you treat a row as verified.
- The company's own imprint, terms, privacy policy, and footer. Those pages often name the legal entity. That name is `company-claimed` until the registry agrees.
- WHOIS or the ICANN lookup for the domain: https://lookup.icann.org
- Wayback Machine: `https://web.archive.org/web/*/https://<DOMAIN>`
- Map or street-view level only as far as "is this a tower, a coworking brand, or a house." Do not collect neighbors.

## Queries

```text
"<LEGAL_NAME>" "<STATE>" corporation OR LLC OR "file number"
"<COMPANY>" "Inc" OR "LLC" OR "Ltd" address
site:opencorporates.com "<LEGAL_NAME>"
"<DOMAIN>" whois OR "registered on" OR "creation date"
"<COMPANY>" "<CITY>" -jobs
```

Reject a hit that matches the short name and fails the state, the suffix, or the domain. Log the rejection in the entity lock, not as a scandal.

## What to extract

| Field | Why it matters |
| --- | --- |
| Legal name and suffix | Later searches must use it. |
| State and file number | The key that separates two "Example Co." entities. |
| Formation date | Compare to "founded in," "since," and years of experience. |
| Registered agent vs. principal office | An agent address is not where the work happens. |
| Status | Active, dissolved, forfeited, name-changed. |
| Name history and prior addresses | A rename is a fact. It is also how old claims hide. |
| Officers listed on the filing | Seeds phase 3 and phase 4. Often stale. Label the as-of date. |
| Domain creation date and registrar | Aged domains get bought. Note it. Do not call it deception by itself. |
| Wayback snapshots of the homepage, product page, and team page | Pivots and vanished teammates. |

Office label, pick one: registered-agent mill, coworking or virtual office, ordinary commercial office, residential, not found.

## Red-flag signals

| Signal | Typical score | Notes |
| --- | --- | --- |
| You cannot pick a single legal entity | blocking | Verdict `pass`. Stop. Two candidates, or a site and a filing that name different operators. |
| One brand, the same people, and no second entity, but the suffix, file number, or agent is missing | no score | Lock the operating name. Put each missing field in Gaps. Do not stop. |
| Claimed history starts years before the formation date | 4 | Confirm you have the right entity before you score it. |
| Dissolved or forfeited status while hiring or fundraising | 5 | Quote the status and the as-of date. |
| Principal office is only the registered agent, and no other office exists | 2 | Common early. Pair it with product and people before it matters. |
| Homepage claims a different product or a different team than a snapshot from the last year, with no mention of the change | 3 | The pivot can be fine. The silence is the signal. |
| Bought aged domain | 1 | Normal. Say "domain created <year>; company formed <year>." |

## How to verify

1. Write one sentence: "The site <DOMAIN> is operated by <LEGAL_NAME>, formed on <date> in <STATE>."
2. Open the registry row. Quote file number, date, and status.
3. Match that legal name to the privacy policy or the terms page.
4. If the registry and the site disagree on the name, keep both and do not lock.
5. Open one Wayback snapshot from at least a year ago, or write **not found** if the domain has no history.
6. List lookalikes you opened and rejected, with the field that separated them.

Do not start phase 2 until the lock is written or you have decided two entities still fit. A missing suffix does not by itself mean the entity cannot be locked.
