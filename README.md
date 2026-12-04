# Agentic Due Diligence: an AI agent skill for startup due diligence

<p align="center">Point any coding agent at this repo. Get one evidence-backed scan, with a source on every claim.</p>

## Install

Requires Node.js 22.20 or later. From the project you want the skills in:

```bash
npx skills add stavT/agentic-due-diligence
```

That is the [skills CLI](https://github.com/vercel-labs/skills). It discovers `skills/<name>/SKILL.md` and installs every skill it finds. The agent then triggers a skill from its `description`, with no slash command.

```bash
# one skill, no prompts
npx skills add stavT/agentic-due-diligence --skill startup-due-diligence -y

# available in every project
npx skills add stavT/agentic-due-diligence --skill startup-due-diligence -g -y

# one agent
npx skills add stavT/agentic-due-diligence --skill startup-due-diligence -a claude-code -y
```

Say `run startup due diligence on <company URL>`. For a full scan the skill to name is `startup-due-diligence`.

The `/due-diligence` slash command is not part of this install. It comes from the Claude Code plugin, in the section below.

<p align="center">
  <img src="assets/mascot.svg" alt="A purple rounded star mascot with two oval eyes" width="180">
</p>

<p align="center">
  <a href="LICENSE"><img alt="License MIT" src="https://img.shields.io/badge/license-MIT-8B5CF6?style=flat-square&logo=opensourceinitiative&logoColor=white"></a>
  <a href="skills/"><img alt="14 skills" src="https://img.shields.io/badge/skills-14-7C5CFC?style=flat-square"></a>
  <a href="#claude-code"><img alt="Works with Claude Code" src="https://img.shields.io/badge/Claude%20Code-supported-8B5CF6?style=flat-square&logo=claude&logoColor=white"></a>
  <a href="#cursor"><img alt="Works with Cursor" src="https://img.shields.io/badge/Cursor-supported-7C5CFC?style=flat-square&logo=cursor&logoColor=white"></a>
  <a href="#codex"><img alt="Works with Codex" src="https://img.shields.io/badge/Codex-supported-8B5CF6?style=flat-square"></a>
  <a href="#gemini-cli"><img alt="Works with Gemini CLI" src="https://img.shields.io/badge/Gemini%20CLI-supported-7C5CFC?style=flat-square&logo=googlegemini&logoColor=white"></a>
  <a href="#github-copilot"><img alt="Works with GitHub Copilot" src="https://img.shields.io/badge/GitHub%20Copilot-supported-8B5CF6?style=flat-square&logo=githubcopilot&logoColor=white"></a>
  <a href="#always-on"><img alt="Grok Bot and always-on agents" src="https://img.shields.io/badge/Grok%20Bot%20%2F%20always--on-supported-7C5CFC?style=flat-square"></a>
  <a href="AGENTS.md"><img alt="AGENTS.md fallback" src="https://img.shields.io/badge/AGENTS.md-fallback-8B5CF6?style=flat-square&logo=markdown&logoColor=white"></a>
</p>

<p align="center">
  <img src="assets/banner.svg" alt="Agentic Due Diligence banner on a dark background" width="880">
</p>

The agent reads public sources. It does not contact the company. Company pages count as claims. Empty searches are written as **not found**. No real companies are stored in this repo. The sample is Example Co.

| Mode | Question | Verdict |
| --- | --- | --- |
| `hire` | Should a candidate take this employer seriously? | apply / backup / pass |
| `invest` | Do the claims match the records? | invest / watch / pass |
| `partner` | Can you rely on this vendor to deliver? | partner / watch / pass |

Hire mode can add the role in the same sentence: `run startup due diligence on <url>, mode hire, role <title>`.

## Quickstart by agent

<a id="claude-code"></a>
<details>
<summary>Claude Code</summary>

Two different installs. The plugin adds the slash command. The skills CLI only adds skills, which trigger from their descriptions.

Plugin, from a Claude Code session ([install docs](https://code.claude.com/docs/en/plugins/install)):

```text
/plugin marketplace add stavT/agentic-due-diligence
/plugin install agentic-due-diligence@agentic-due-diligence
```

Then:

```text
/due-diligence <company URL> hire
```

`hire` may be `invest` or `partner`. The command file is [commands/due-diligence.md](commands/due-diligence.md). The marketplace name and the plugin name are both `agentic-due-diligence` ([.claude-plugin/marketplace.json](.claude-plugin/marketplace.json), [.claude-plugin/plugin.json](.claude-plugin/plugin.json)).

Skills only, no slash command:

```bash
npx skills add stavT/agentic-due-diligence --skill startup-due-diligence -a claude-code -y
```

Then say `run startup due diligence on <url>`.

</details>

<a id="cursor"></a>
<details>
<summary>Cursor</summary>

```bash
npx skills add stavT/agentic-due-diligence --skill startup-due-diligence -a cursor -y
```

Project installs land in `.agents/skills/`. A global install (`-g`) lands in `~/.cursor/skills/`. Cursor triggers the skill from its description. Say `run startup due diligence on <url>`.

A plain clone of this repo also loads [.cursor/rules/due-diligence.mdc](.cursor/rules/due-diligence.mdc) and [AGENTS.md](AGENTS.md). Open the repo and ask for the scan. There is no Cursor slash command for this pack.

</details>

<a id="codex"></a>
<details>
<summary>Codex</summary>

Plugin, from the Codex CLI ([plugin commands](https://learn.chatgpt.com/docs/developer-commands.md)):

```bash
codex plugin marketplace add stavT/agentic-due-diligence
codex plugin add agentic-due-diligence@agentic-due-diligence
```

Or install the skill, which triggers from its description:

```bash
npx skills add stavT/agentic-due-diligence --skill startup-due-diligence -a codex -y
```

Project path: `.agents/skills/`. Global path: `~/.agents/skills/`. Say `run startup due diligence on <url>`. A clone can also be pointed at [AGENTS.md](AGENTS.md). This plugin does not add `/due-diligence`.

</details>

<a id="gemini-cli"></a>
<details>
<summary>Gemini CLI</summary>

From the Gemini CLI docs ([Agent Skills](https://geminicli.com/docs/cli/skills/)):

```bash
gemini skills install https://github.com/stavT/agentic-due-diligence.git --consent
```

In the Gemini session:

```text
/skills reload
```

Then say `run startup due diligence on <url>`. Gemini reads the skill `description` and asks before it activates the skill. The same files install with `npx skills add … -a gemini-cli` into `.agents/skills/` (project) or `~/.gemini/skills/` (global).

</details>

<a id="github-copilot"></a>
<details>
<summary>GitHub Copilot</summary>

Requires GitHub CLI 2.90 or later ([`gh skill install`](https://cli.github.com/manual/gh_skill_install)):

```bash
gh skill install stavT/agentic-due-diligence startup-due-diligence --agent github-copilot --scope user
```

Change `--agent` to `claude-code`, `cursor`, `codex`, or `gemini-cli` when you want a different host. `--scope user` installs for every project. The default scope is the current project. Copilot triggers the skill from its description. Say `run startup due diligence on <url>`.

</details>

<a id="always-on"></a>
<details>
<summary>Grok Bot, Dots, and other always-on agents</summary>

Paste this. Replace the URL and the mode.

```text
Read AGENTS.md in https://github.com/stavT/agentic-due-diligence and run a full diligence scan on <company URL>, mode: hire
```

Or ask the agent to save that as a reusable skill. These agents can run the scan on a schedule and watch a company for new hires, departures, layoffs, and funding. If the operator is already signed into a browser, the agent may read LinkedIn, review sites, and forums through that session. It still must not message anyone. See [SECURITY.md](SECURITY.md). This page does not document product menus for those agents.

</details>

<a id="any-agent"></a>
<details>
<summary>Any other agent</summary>

```bash
git clone https://github.com/stavT/agentic-due-diligence.git
```

Point the agent at [AGENTS.md](AGENTS.md). That file is enough for a full scan. Say `run startup due diligence on <url>`.

The skills CLI also supports OpenCode, Gemini CLI, Copilot, and the rest of its agent list (`npx skills add … -a opencode`). See [supported agents](https://github.com/vercel-labs/skills/blob/main/docs/agents.md).

</details>

Longer prompts, if you are briefing a sub-agent by hand: [single agent](skills/startup-due-diligence/references/single-agent-prompt.md), [orchestrator](skills/startup-due-diligence/references/orchestrator-prompt.md).

## Troubleshooting

| Problem | What to do |
| --- | --- |
| `npx skills` refuses to run | Install Node.js 22.20 or later. `node -v` must print `v22.20` or a newer 22, or any 24+. |
| `No skills found` | The repo must contain `skills/<name>/SKILL.md` with `name` and `description` in the frontmatter. This repo does. |
| Private repository | `npx skills add` uses your existing git credentials, then `gh` if that fails. If you cannot clone `stavT/agentic-due-diligence`, pass a local checkout: `npx skills add ./agentic-due-diligence --skill startup-due-diligence -y`. |
| Skill does not trigger | Start a new session. In Gemini CLI run `/skills reload`. Confirm the files with `npx skills list` or `gh skill list`. The description is what the agent matches. |
| Expected `/due-diligence` and it is missing | The slash command is only installed by the Claude Code plugin (`/plugin install agentic-due-diligence@agentic-due-diligence`). `npx skills` and `gh skill` do not install it. |
| Login-walled page | With no signed-in browser, the report says `not found (login wall)`. Do not create an account to get past it. |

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
