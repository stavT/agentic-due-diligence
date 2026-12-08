---
name: startup-due-diligence
description: "Open-source startup due diligence agent skill. Run a full hire, invest, or partner scan and merge it into one evidence-backed report with ranked red flags. Use when the user wants a complete company scan, a verdict, or a ranked red-flag report."
---

# Startup due diligence

Orchestrate a full scan. You own the entity lock, the merge, and the verdict. Phase skills return evidence. They do not own the verdict.

## When to use

Use this for a full scan. If the user asked one narrow question, use the matching phase skill from [using-due-diligence](../using-due-diligence/SKILL.md) instead of this one.

## Instructions

1. Read [AGENTS.md](../../AGENTS.md) when this repository is checked out. A skills install copies this folder and its siblings, not `AGENTS.md`. If that file is not on disk, the same contract is [references/report.md](references/report.md), [references/red-flag-rubric.md](references/red-flag-rubric.md), and [references/evidence-log.md](references/evidence-log.md). Follow it.
2. Copy [references/report.md](references/report.md) as the skeleton. Score flags with [references/red-flag-rubric.md](references/red-flag-rubric.md). Log claims with [references/evidence-log.md](references/evidence-log.md).
3. Run [dd-entity-registry](../dd-entity-registry/SKILL.md) yourself. If two or more entities still fit, or a site and a filing name different operators, stop. Verdict is `pass`. A missing suffix or file number, with one brand and no competing entity, is a gap. Lock the operating name and continue.
4. After the lock, run the other phase skills. They may run in parallel. Do not skip [dd-people-patterns](../dd-people-patterns/SKILL.md). Run [dd-role-fit](../dd-role-fit/SKILL.md) in hire mode only.
5. Merge ids so they are unique. Keep conflicts as separate rows. Do not average amounts.
6. Write red flags, green flags, gaps, and one verdict line.
7. Load [references/acceptance.md](references/acceptance.md) before you deliver.

Paste-ready prompts, if you need to brief a sub-agent: [references/single-agent-prompt.md](references/single-agent-prompt.md), [references/orchestrator-prompt.md](references/orchestrator-prompt.md).

Shape only, not facts: [examples/example-co-report.md](../../examples/example-co-report.md).

## Verdict words

| Mode | Words |
| --- | --- |
| hire | apply, backup, pass |
| invest | invest, watch, pass |
| partner | partner, watch, pass |

The line is `Verdict (<mode>): <word> — <one reason>.`
