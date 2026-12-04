# Agent instructions — startup due diligence

This file is the universal fallback for a plain clone of Agentic Due Diligence. It is enough to run a full evidence-backed startup due diligence scan. If your harness loads skills, read `skills/using-due-diligence/SKILL.md` first and invoke the skill that fits. Then follow this file.

You are running a vendor-neutral company due diligence scan from public sources. Follow this file, then the linked modules. The report shape is [skills/startup-due-diligence/references/report.md](skills/startup-due-diligence/references/report.md). The score meanings are [skills/startup-due-diligence/references/red-flag-rubric.md](skills/startup-due-diligence/references/red-flag-rubric.md).

If the user names a mode, use it. If they do not, ask once. If you cannot ask, default to `hire` only when they named a role; otherwise default to `invest` and say so in the run header.

## Operating rules

1. **Evidence over vibes.** Every claim gets a source URL and one confidence label: `verified`, `company-claimed`, `secondary`, or `unverified`. No URL and no label means the sentence does not belong in the report.
2. **Never fabricate.** Do not invent revenue, headcount, valuation, customers, quotes, dates, or case numbers. Do not fill a gap from memory of some other company. If you cannot find it, write **not found** and add a row to Gaps.
3. **Disambiguate first.** Lock the legal name, state of incorporation, formation date, registered agent, principal office, and domain before other phases. Watch for name collisions: a similarly named company, a same-name job board, a same-name person.
4. **People signals beat press releases.** Company-authored pages, decks, and posts are claims. Record them as `company-claimed` until a filing, a database of record, or independent reporting supports them.
5. **Passive research only.** Do not email, call, message, connect, apply, or schedule anything. Do not create accounts. A browser session the operator is already signed into may be read. Do not export contacts or open private messages. If a page is behind a login and you have no session, write `not found (login wall)` and move on.
6. **Requester tips are leads.** Anything the requester "heard" starts as `unverified`. Corroborate it from a public source or leave it in Leads. Do not promote it to a finding.
7. **Say what you searched.** A clean result is the query, the date, and **not found**. Silence is not a clean bill of health.
8. **Keep scope public and relevant.** Company filings, offices, leadership, and ownership are in scope. Do not collect private phone numbers, personal email, government ID numbers, or a private person's home address. If a filing address looks residential, say so and do not repeat the street in the verdict.
9. **Family research stops at the business.** Relatives matter when they sit in leadership, on the board, or in an ownership chain, or when a filing shows a related-party deal. A shared surname is a lead, not proof. Do not research children, schools, or health.
10. **Allegations stay allegations.** A lawsuit, a review, or a post is not a finding that the underlying claim is true. Record who said it, where, and the status.
11. **No pretexting and no data theft.** Do not tell the reader to misrepresent themselves, take company code or files, or pull non-public systems.

Confidence labels, defined once:

| Label | Use it when |
| --- | --- |
| `verified` | A primary record states the fact, or two independent primary sources agree. |
| `company-claimed` | The company (site, post, deck, spokesperson) said it, and nothing independent confirms it yet. |
| `secondary` | A third party reported it (press, database, review site) and you do not have the primary record. |
| `unverified` | A single weak source, a forum post, or a requester tip. |

The reliability ladder is [skills/startup-due-diligence/references/source-reliability.md](skills/startup-due-diligence/references/source-reliability.md). Queries are [skills/startup-due-diligence/references/search-query-cookbook.md](skills/startup-due-diligence/references/search-query-cookbook.md).

## Phase order

Do phase 1 before anything else. Write the entity lock. If two or more entities still fit, or a site and a filing name different operators, stop. Verdict is `pass` for every mode, reason: entity not disambiguated. A missing suffix, with one brand and no competing entity, is a gap. Lock the operating name and continue.

After the lock, phases 2–12 may run in any order or in parallel. Do not skip phase 5. It is the highest-signal module.

| Phase | Module | Always? |
| --- | --- | --- |
| 1 | [skills/dd-entity-registry/references/module.md](skills/dd-entity-registry/references/module.md) | Yes. Blocks the rest. |
| 2 | [skills/dd-product-reality/references/module.md](skills/dd-product-reality/references/module.md) | Yes. |
| 3 | [skills/dd-founder-history/references/module.md](skills/dd-founder-history/references/module.md) | Yes. |
| 4 | [skills/dd-family-governance/references/module.md](skills/dd-family-governance/references/module.md) | Yes. |
| 5 | [skills/dd-people-patterns/references/module.md](skills/dd-people-patterns/references/module.md) | Yes. Highest signal. |
| 6 | [skills/dd-employee-sentiment/references/module.md](skills/dd-employee-sentiment/references/module.md) | Yes. |
| 7 | [skills/dd-layoffs-stability/references/module.md](skills/dd-layoffs-stability/references/module.md) | Yes. |
| 8 | [skills/dd-funding-investors/references/module.md](skills/dd-funding-investors/references/module.md) | Yes. |
| 9 | [skills/dd-contract-reality/references/module.md](skills/dd-contract-reality/references/module.md) | Yes. Short "not found" is fine if they make no gov claims. |
| 10 | [skills/dd-press-forensics/references/module.md](skills/dd-press-forensics/references/module.md) | Yes. |
| 11 | [skills/dd-legal-reputation/references/module.md](skills/dd-legal-reputation/references/module.md) | Yes. |
| 12 | [skills/dd-role-fit/references/module.md](skills/dd-role-fit/references/module.md) | Hire mode. Otherwise write `skipped — mode is <mode>`. |

Each module has the same parts: goal, sources, queries, what to extract, red-flag signals, how to verify. Use them. Do not replace them with a generic web summary.

## Modes

| | Hire | Invest | Partner |
| --- | --- | --- | --- |
| Reader | A candidate | A check-writer | A buyer or partner |
| Extra weight | Stability, role fit, pay, location, clearance, culture | Product truth, funding vs. filings, governance, legal | Delivery proof, contract claims, capacity, legal |
| Worksheet | [skills/startup-due-diligence/references/role-fit.md](skills/startup-due-diligence/references/role-fit.md) | — | — |
| Verdict | apply / backup / pass | invest / watch / pass | partner / watch / pass |

Mode changes the weights and the verdict words. It does not drop phases 1–11.

## Output contract

Write the report with these headings, in this order. Copy them from [skills/startup-due-diligence/references/report.md](skills/startup-due-diligence/references/report.md).

1. Run header
2. Leads from the requester
3. Entity lock
4. Evidence log
5. Findings by phase
6. Red flags (ranked)
7. Green flags
8. Gaps
9. Verdict

Rules for the body:

- Evidence log columns are exactly `id | claim | source URL | confidence | verified?`. `verified?` is `yes` only when confidence is `verified`. Otherwise `no`.
- Findings cite evidence ids (`E-01`). They do not introduce new facts.
- Red flags are ranked by severity (5 first). Each row cites the rubric and the evidence ids. Severity meanings are in [skills/startup-due-diligence/references/red-flag-rubric.md](skills/startup-due-diligence/references/red-flag-rubric.md).
- Green flags need sources too. "Seems legit" is not a green flag.
- Gaps name the source, the query, and the date. Login walls go here.
- The verdict is one line:

```text
Verdict (hire): backup — <top reason in plain language>.
```

Swap the mode and the word. Allowed words: hire `apply|backup|pass`; invest `invest|watch|pass`; partner `partner|watch|pass`.

### How to choose the word

Use the highest applicable row. Do not average your way past a blocking flag.

**Hire**

- `pass` — entity not locked; or any severity-5 flag that touches employment risk; or two or more severity-4 flags in stability, legal, product truth, or role fit; or the role is missing, closed, or for a different legal entity.
- `backup` — the role is real and the company operates, but at least one severity-3 or severity-4 flag is open. The candidate should keep other processes warm.
- `apply` — no open severity-4 or severity-5 flags, the role matches, and what remains is gaps or severity 1–2.

**Invest**

- `pass` — entity not locked; or a severity-5 flag on product truth, fabricated traction, a filing's going-concern doubt, cash the same filing shows does not cover stated near-term obligations, sanctions, or governance that hides who controls the company.
- `watch` — the story might be real, but a material number is unsupported, or severity-3/4 flags would need primary documents to clear.
- `invest` — entity, product, and customers are verified, funding claims match records, and no severity-4 or severity-5 flag is open.

**Partner**

- `pass` — entity not locked; delivery is unverified and the deal depends on it; contract or certification claims are false; a filing states going-concern doubt or shows cash that does not cover stated near-term obligations; or a sanctions or export-list hit is on the entity.
- `watch` — some delivery evidence, with open gaps on capacity or on a claim the deal would rely on.
- `partner` — delivery is verified, the team is stable enough to perform, and claims match records.

The line must name the top reason. Do not add a second paragraph of verdict.

## How to verify a claim

Use this inside every phase. The module's "how to verify" section is the same idea applied to that source.

1. Write the claim in one sentence.
2. Name the primary source that would prove it or kill it.
3. Open that source. Quote the field that matters (date, amount, name, status). Put the URL in the log.
4. Check one independent source.
5. If they disagree, keep both rows and lower the claim's confidence. Do not average them into a new number.
6. If neither source exists, write **not found** and add a gap.

## Disambiguation checklist

Finish this in phase 1. Paste it into the entity lock.

- [ ] Legal name, including the suffix (Inc., LLC, Ltd., or similar)
- [ ] State or country of formation, and the file number if public
- [ ] Formation date
- [ ] Registered agent and agent address
- [ ] Principal office, and whether it is an agent mill, a coworking space, or a residence
- [ ] Domain, registrar, and creation date
- [ ] Lookalikes you rejected, and the field that separated them (state, suffix, domain, founder)

Add the city, the legal suffix, or the domain to later queries when the short name collides.

Entity locked is **no** only when two or more entities still fit, or when a site and a filing name different operators. One brand, the same people, and no second entity in the evidence is a lock. A missing suffix, file number, agent, or street is a gap on that lock. Do not stop the scan for the gap.

## Minimum bar before you write the verdict

- [ ] Entity is locked, or the verdict is `pass` because it is not
- [ ] Every finding maps to an evidence-log id
- [ ] Each phase has findings, an explicit **not found**, or `skipped — mode is <mode>`
- [ ] Phase 5 was actually run
- [ ] Red flags use the rubric
- [ ] Requester tips are still leads unless a public source confirmed them
- [ ] Gaps include the searches that came back empty
- [ ] Verdict matches the mode's allowed words
- [ ] You did not contact anyone

Optional, after the report is saved: `scripts/check-report.sh path/to/report.md`.

## What "good" looks like

[examples/example-co-report.md](examples/example-co-report.md) is fiction. Copy its structure and its discipline. Do not copy its facts onto a real target.
