# Agentic-Due-Dilligence-

Agent-ready, vendor-neutral due diligence. Point any LLM agent at this repo with one prompt and it runs the same evidence-backed company scan: Claude Code, Cursor, Codex, or a custom agent.

The agent reads public sources only. It does not contact the company, apply, or message employees. Every claim in the report gets a source URL and a confidence label, or it is written as **not found**.

No real companies live in this repo. Targets are filled in at run time. The sample uses **Example Co.**

## 30-second quickstart

Paste this. Replace the company URL and pick one mode.

```text
Read AGENTS.md in https://github.com/stavT/Agentic-Due-Dilligence- and run a full diligence scan on <company URL>, mode: hire|invest|partner
```

Hire mode also needs the role, on the same line: `role: <title>`.

What you get back: a report in the shape of [templates/report.md](templates/report.md), an evidence log, ranked red flags, green flags, gaps, and a one-line verdict.

| Mode | Question | Verdict words |
| --- | --- | --- |
| `hire` | Should a candidate take this employer seriously? | apply / backup / pass |
| `invest` | Is this a real business with claims that match records? | invest / watch / pass |
| `partner` | Can you rely on this vendor to deliver? | partner / watch / pass |

Longer paste-ready prompts: [prompts/single-agent.md](prompts/single-agent.md) and [prompts/orchestrator.md](prompts/orchestrator.md).

## File map

| Path | What it is |
| --- | --- |
| [AGENTS.md](AGENTS.md) | Master instructions. Operating rules, phase order, output contract. |
| [CLAUDE.md](CLAUDE.md) | Pointer for Claude Code. |
| [.cursor/rules/due-diligence.mdc](.cursor/rules/due-diligence.mdc) | Pointer for Cursor. |
| [playbook/](playbook/) | One module per phase, plus the query cookbook and source ladder. |
| [playbook/01-entity-and-registry.md](playbook/01-entity-and-registry.md) | Legal entity, name collisions, domain age, Wayback. |
| [playbook/02-product-reality.md](playbook/02-product-reality.md) | Customers, pricing, docs, GitHub, manifesto vs. product. |
| [playbook/03-founders-and-leadership.md](playbook/03-founders-and-leadership.md) | Careers, credentials, courts, regulators. |
| [playbook/04-family-nepotism-governance.md](playbook/04-family-nepotism-governance.md) | Relatives, holding companies, board quality. |
| [playbook/05-people-patterns.md](playbook/05-people-patterns.md) | Highest-signal module. Headcount, churn, title inflation. |
| [playbook/06-employee-sentiment.md](playbook/06-employee-sentiment.md) | Reviews and forums. Recent beats old. |
| [playbook/07-layoffs-and-stability.md](playbook/07-layoffs-and-stability.md) | WARN, layoff trackers, PE leverage. |
| [playbook/08-funding-and-investors.md](playbook/08-funding-and-investors.md) | Form D, press amounts, runway as an estimate. |
| [playbook/09-government-and-contracts.md](playbook/09-government-and-contracts.md) | SAM, awards, SBIR, inflated gov claims. |
| [playbook/10-press-and-pr.md](playbook/10-press-and-pr.md) | Sponsored content, award mills, PR velocity. |
| [playbook/11-legal-and-reputational.md](playbook/11-legal-and-reputational.md) | Suits, liens, trademarks, sanctions, breaches. |
| [playbook/12-role-fit.md](playbook/12-role-fit.md) | Hire mode. Role, location, clearance, pay, peers. |
| [playbook/search-query-cookbook.md](playbook/search-query-cookbook.md) | Dorks. Copy, substitute placeholders, record zeros. |
| [playbook/source-reliability.md](playbook/source-reliability.md) | Which sources outrank which. |
| [templates/report.md](templates/report.md) | Output skeleton. |
| [templates/red-flag-rubric.md](templates/red-flag-rubric.md) | Severity 1–5 and mode weights. |
| [templates/evidence-log.md](templates/evidence-log.md) | claim, source URL, confidence, verified? |
| [templates/role-fit.md](templates/role-fit.md) | Hire-mode worksheet. |
| [prompts/single-agent.md](prompts/single-agent.md) | One agent, start to finish. |
| [prompts/orchestrator.md](prompts/orchestrator.md) | Phase 1, then parallel sub-agents, then merge. |
| [examples/example-co-report.md](examples/example-co-report.md) | Fictional finished report. |
| [scripts/check-report.sh](scripts/check-report.sh) | Optional check that a finished report has the required sections. |

## How a run is shaped

1. Lock the legal entity before judging it.
2. Work the phase modules. People patterns (phase 5) are the highest-signal pass.
3. Fill the evidence log as you go. Company websites are claims, not facts.
4. Score red flags with the rubric. List gaps, including searches that returned nothing.
5. End with one verdict line.

Do not commit real target names, résumés, or case notes into this repo. Keep those outside the tree. Local folders `runs/` and `cases/` are gitignored for that reason.

## Check a finished report

```bash
scripts/check-report.sh path/to/report.md
```

The Example Co. sample passes this check. It is fiction. Its URLs were not retrieved.
