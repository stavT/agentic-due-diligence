# Phase 12 — Role fit

This file is the full phase module. Start at [SKILL.md](../SKILL.md). Shared references live in [startup-due-diligence/references](../../startup-due-diligence/references/).

Rules: [AGENTS.md](../../../AGENTS.md). Run this phase in hire mode. In invest or partner mode, write `skipped — mode is <mode>` unless the user also asked whether the company is really hiring.

Worksheet: [role-fit.md](../../startup-due-diligence/references/role-fit.md).

## Goal

Decide whether the seat exists, whether it belongs to the locked entity, and whether location, clearance, pay, and team seniority match a candidate who would take it.

## Sources

- Careers page on the locked domain.
- Ashby, Greenhouse, Lever, and Workday boards. The board URL must name the same brand or legal entity. Many vendors host hundreds of boards. Open the company header, do not stop at a search hit.
- LinkedIn jobs. Confirm the company page links to the locked domain.
- Pay-transparency text inside the posting. State and city rules differ. If the posting should show a band and does not, record a gap. Do not invent the legal conclusion.
- levels.fyi or similar comp sites, as `secondary`, and only for a matching title and location.
- Phase 5 counts for the function, so you can say whether peers or a mentor exist.

## Queries

```text
site:<DOMAIN> careers OR jobs "<ROLE>"
"<COMPANY>" "<ROLE>" (Ashby OR Greenhouse OR Lever OR Workday OR "apply")
site:linkedin.com/jobs "<COMPANY>" "<ROLE>"
"<ROLE>" "<COMPANY>" ("pay range" OR salary OR "per year" OR OTE)
"<ROLE>" "<CITY>" "<COMPANY>" (clearance OR "public trust" OR polygraph OR "US citizen")
site:levels.fyi "<COMPANY>" "<ROLE>"
```

## What to extract

Use the worksheet fields. Minimum set:

| Field | Why |
| --- | --- |
| Title and req id | So a repost is detectable. |
| Board and legal name on the post | Kills same-name employers. |
| On-site rule and city | A fit constraint, not a vibe. |
| Clearance line, quoted | "Eligible to obtain" is not "must already hold." |
| Posted band | Quote the numbers and the location they apply to. |
| Team titles in that function | Peers, manager, or neither. Phase 5 sample size. |

## Red-flag signals

| Signal | Typical score |
| --- | --- |
| Recruiter role that does not exist on any board you can tie to the entity | 4 in hire |
| Board belongs to a different legal entity | 5 in hire until the lock is fixed |
| Role reposted for months | 3 |
| Clearance or location the posting requires and the user said they cannot meet | 4 as a fit fail, and say it is fit, not misconduct |
| No senior person and no peers in the function | 3 |
| Pay band posted and consistent with a second public source | green flag for transparency only — not a judgment that the pay is good |

## How to verify

1. Open the posting. Save the URL. Quote location, clearance, and pay.
2. Match the employer name on that page to the entity lock. If it fails, stop and fix phase 1.
3. Search the same title on a second board. Note conflicts in city or level.
4. Count function peers from phase 5. Do not import a headcount from the press.
5. Copy the self-protection reminders from the worksheet into the report. They are standard. They do not need a source URL.

### Candidate self-protection

Repeat these in the report when the mode is hire:

- Keep the offer letter, written equity promises, pay stubs, and signed agreements in the candidate's own files.
- Do not take company code, customer lists, or internal data.
- Treat slide-deck equity and verbal titles as `company-claimed` until they are in a signed letter.
