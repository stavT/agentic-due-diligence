# Agentic Due Diligence: an AI agent skill for startup due diligence

<p align="center">Point any coding agent at this repo. Get one evidence-backed scan, with a source on every claim.</p>

<p align="center">
  <img src="assets/mascot.svg" alt="A purple rounded star mascot with two oval eyes" width="180">
</p>

<p align="center">
  <a href="LICENSE"><img alt="License MIT" src="https://img.shields.io/badge/license-MIT-8B5CF6?style=flat-square"></a>
  <a href="skills/"><img alt="14 skills" src="https://img.shields.io/badge/skills-14-7C5CFC?style=flat-square"></a>
  <a href="#claude-code"><img alt="Works with Claude Code" src="https://img.shields.io/badge/Claude%20Code-supported-8B5CF6?style=flat-square"></a>
  <a href="#cursor"><img alt="Works with Cursor" src="https://img.shields.io/badge/Cursor-supported-7C5CFC?style=flat-square"></a>
  <a href="#codex"><img alt="Works with Codex" src="https://img.shields.io/badge/Codex-supported-8B5CF6?style=flat-square"></a>
  <a href="AGENTS.md"><img alt="AGENTS.md fallback" src="https://img.shields.io/badge/AGENTS.md-fallback-7C5CFC?style=flat-square"></a>
</p>

<p align="center">
  <img src="assets/banner.svg" alt="Agentic Due Diligence banner on a dark background" width="880">
</p>

The agent reads public sources. It does not contact the company. Company pages count as claims. Empty searches are written as **not found**. No real companies are stored in this repo. The sample is Example Co.

## Best with always-on agents

This pack is designed to work best with always-on agents such as Grok Bot, Dots, and other persistent agents. They can run a long multi-phase scan in the background, keep a signed-in browser the operator already uses so login-gated pages can be read (employee lists, review sites, forums), re-run the scan on a schedule, and deliver a ranked red-flag report when hires, departures, layoffs, or funding change.

It still works in Claude Code, Cursor, and Codex. A one-shot session follows the same skills. If a page is login-walled and there is no session, the report records the gap. Reading a session the operator already signed into is still passive. The agent does not message anyone. See [SECURITY.md](SECURITY.md).

## Quickstart

```text
Read AGENTS.md in https://github.com/stavT/agentic-due-diligence and run a full diligence scan on <company URL>, mode: hire|invest|partner
```

Hire mode can add `role: <title>` on the same line.

| Mode | Question | Verdict |
| --- | --- | --- |
| `hire` | Should a candidate take this employer seriously? | apply / backup / pass |
| `invest` | Do the claims match the records? | invest / watch / pass |
| `partner` | Can you rely on this vendor to deliver? | partner / watch / pass |

### Claude Code

```text
/plugin marketplace add stavT/agentic-due-diligence
/plugin install agentic-due-diligence@agentic-due-diligence
/due-diligence <company URL> hire
```

Manifest: [.claude-plugin/plugin.json](.claude-plugin/plugin.json). Command: [commands/due-diligence.md](commands/due-diligence.md).

### Cursor

In Agent chat:

```text
/add-plugin agentic-due-diligence
```

Opening this repo also loads [.cursor/rules/due-diligence.mdc](.cursor/rules/due-diligence.mdc), which points at the skills. Manifest: [.cursor-plugin/plugin.json](.cursor-plugin/plugin.json).

### Codex

Install the plugin from this repository. Codex reads [.codex-plugin/plugin.json](.codex-plugin/plugin.json) (`skills` points at `skills/`). Then use the one-line prompt above.

### Plain clone

```bash
git clone https://github.com/stavT/agentic-due-diligence.git
```

[AGENTS.md](AGENTS.md) is the universal fallback. An agent that never loads plugins can still run the scan from that file. The same instructions are split into skills for harnesses that discover `skills/*/SKILL.md`.

Longer prompts: [single agent](skills/startup-due-diligence/references/single-agent-prompt.md), [orchestrator plus sub-agents](skills/startup-due-diligence/references/orchestrator-prompt.md).

## How it works

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'primaryColor':'#8B5CF6','primaryTextColor':'#ffffff','primaryBorderColor':'#7C5CFC','lineColor':'#A78BFA','secondaryColor':'#2E1065','tertiaryColor':'#1E1B4B','background':'#0F0A1A','clusterBkg':'#1E1B4B','clusterBorder':'#8B5CF6','titleColor':'#EDE9FE','fontFamily':'ui-sans-serif, system-ui, sans-serif'}}}%%
flowchart TD
  prompt[One prompt] --> boot[using-due-diligence]
  boot --> orch[startup-due-diligence]
  orch --> lock[1 Entity lock]
  lock -->|not locked| stop[Verdict: pass]
  lock -->|locked| fan[Phases 2 to 11, plus role fit in hire mode]
  fan --> people[5 People patterns]
  fan --> rest[Product, leaders, governance, sentiment, stability, funding, contracts, press, legal]
  people --> merge[Evidence log and rubric]
  rest --> merge
  merge --> verdict[One-line verdict]
```

Phase 1 blocks the rest. After the lock, phase skills may run in parallel. People patterns are mandatory on a full scan. The orchestrator merges rows and writes the verdict. Phase researchers do not.

## Skills

Users load the skill that matches the question. A full scan starts at `startup-due-diligence`.

| Skill | When |
| --- | --- |
| [using-due-diligence](skills/using-due-diligence/SKILL.md) | Before any diligence response |
| [startup-due-diligence](skills/startup-due-diligence/SKILL.md) | Full scan and verdict |
| [dd-entity-registry](skills/dd-entity-registry/SKILL.md) | Legal entity, lookalikes, domain age |
| [dd-product-reality](skills/dd-product-reality/SKILL.md) | Product, customers, docs, code |
| [dd-founder-history](skills/dd-founder-history/SKILL.md) | Leadership timelines and records |
| [dd-family-governance](skills/dd-family-governance/SKILL.md) | Relatives, board, related parties |
| [dd-people-patterns](skills/dd-people-patterns/SKILL.md) | Headcount, churn, titles. Highest signal |
| [dd-employee-sentiment](skills/dd-employee-sentiment/SKILL.md) | Reviews and forums |
| [dd-layoffs-stability](skills/dd-layoffs-stability/SKILL.md) | Notices, trackers, leverage |
| [dd-funding-investors](skills/dd-funding-investors/SKILL.md) | Filings versus press, runway estimate |
| [dd-contract-reality](skills/dd-contract-reality/SKILL.md) | Registration versus awards |
| [dd-press-forensics](skills/dd-press-forensics/SKILL.md) | Sponsored content and award mills |
| [dd-legal-reputation](skills/dd-legal-reputation/SKILL.md) | Dockets, lists, breaches |
| [dd-role-fit](skills/dd-role-fit/SKILL.md) | Hire mode: seat, pay, clearance, peers |

Each phase skill keeps queries and red flags in `references/module.md`. Acceptance criteria and test scenarios sit in `references/acceptance.md`, so a narrow task does not have to load them. Shared templates and the query cookbook live in [skills/startup-due-diligence/references/](skills/startup-due-diligence/references/).

## Output

The report skeleton is [report.md](skills/startup-due-diligence/references/report.md). Sections, in order: run header, leads, entity lock, evidence log, findings by phase, ranked red flags, green flags, gaps, verdict.

| Confidence | Meaning |
| --- | --- |
| `verified` | A primary record states it, or two independent primary sources agree |
| `company-claimed` | The company said it |
| `secondary` | A third party reported it |
| `unverified` | A tip, a single weak post, or a forum thread |

Severity is 1–5 in [red-flag-rubric.md](skills/startup-due-diligence/references/red-flag-rubric.md). The fictional finished report is [examples/example-co-report.md](examples/example-co-report.md).

```bash
python3 scripts/validate.py
scripts/check-report.sh examples/example-co-report.md
```

## Principles

- **Evidence over vibes.** No source, no sentence.
- **HUMINT first.** How people arrive and leave beats a press release.
- **Passive only.** Read. Do not contact.
- **No fabrication.** Say not found, and list the gap.

## Responsible use

Do not use this pack to pretext, harass, or collect private personal data. Family research stops at the business. Allegations stay allegations. Details: [SECURITY.md](SECURITY.md).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). The code of conduct is [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md). History is [CHANGELOG.md](CHANGELOG.md).

## License

[MIT](LICENSE).

## GitHub About

Set these on the repository. They are not applied automatically.

Suggested description:

> Evidence-backed startup due diligence skills for Claude Code, Cursor, Codex, and any agent that reads AGENTS.md.

Suggested topics: `agent-skills`, `due-diligence`, `startup`, `claude-code`, `cursor`, `codex`, `agents-md`, `company-research`
