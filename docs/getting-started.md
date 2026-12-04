---
title: Getting started with startup due diligence agent skills
description: Install the open-source agent skill for startup due diligence and run your first company scan with ranked red flags and hire, invest or partner verdicts.
---

# Getting started with startup due diligence agent skills

Install the open source pack, then run one prompt against a company URL. The agent does not contact the company.

## 1. Install

Requires Node.js 22.20 or later.

```bash
npx skills add stavT/agentic-due-diligence -y
```

Add `-a cursor` (or `claude-code`, `codex`, `gemini-cli`, `github-copilot`, `grok`) to target one host. Add `-g` to install for every project. Per-agent plugin steps are in the [README install section](../README.md#install-for-claude-code-cursor-codex-and-other-agents).

## 2. Run a company scan

```text
run startup due diligence on <company URL>
```

Optional mode: `mode hire`, `mode invest`, or `mode partner`. Hire mode can include a role title.

Claude Code plugin command:

```text
/agentic-due-diligence:due-diligence <company URL> hire
```

## 3. Read the report

Expect an evidence log, findings by phase, ranked red flags, gaps, and a one-line verdict. Confidence labels are `verified`, `company-claimed`, `secondary`, or `unverified`. The output contract is the [report skeleton](../skills/startup-due-diligence/references/report.md).

## 4. Reproduce the demo

Point the agent at [`examples/nimbus-robotics`](../examples/nimbus-robotics) and compare against the [Nimbus Robotics due diligence report](../examples/nimbus-robotics-report.md).

## Next

- Full rules without skills: [AGENTS.md](../AGENTS.md)
- AI map of the repo: [llms.txt](../llms.txt)
- FAQ: [README FAQ](../README.md#faq)
