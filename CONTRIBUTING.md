# Contributing

The pack is a set of skills with one source of truth. A phase's queries, red flags, and verify steps live in that skill's `references/module.md`. Do not copy them into a second folder.

## Before you open a pull request

```bash
python3 scripts/validate.py
```

The same check runs in GitHub Actions.

## Add or change a skill

1. Create `skills/<name>/SKILL.md`.
2. Frontmatter is `name` and `description`. `name` matches the directory: lowercase letters, numbers, hyphens, no leading or trailing hyphen.
3. The description says what the skill does and **when** to use it. Include the words `Use when`. Keep it under 1024 characters.
4. Put long checklists, queries, and acceptance tests in `references/`, not in the body of `SKILL.md`.
5. Phase skills need `references/module.md` (goal, sources, queries, what to extract, red flags, how to verify) and `references/acceptance.md` (criteria and test scenarios).
6. Add the skill name to `REQUIRED_SKILLS` in `scripts/validate.py`, to `skills/using-due-diligence/references/skill-index.md`, and to the table in `README.md`.
7. If a sub-agent should exist, add `agents/<name>.md` with frontmatter `name` and `description`.

## What not to add

- Real company names, real people, or a case you ran. Use `<COMPANY>`, `<FOUNDER>`, and Example Co.
- A second copy of a module under `playbook/`, `templates/`, or `prompts/`. The validator rejects those directories.
- Instructions to contact people, create accounts for outreach, or collect private personal data. See [SECURITY.md](SECURITY.md).

## Reports

A finished report must include: Run header, Entity lock, Evidence log, Findings by phase, Red flags, Green flags, Gaps, and Verdict. The sample is `examples/example-co-report.md`. It is fiction.

## GitHub About

The owner sets these manually. Suggested description:

> Evidence-backed startup due diligence skills for Claude Code, Cursor, Codex, and any agent that reads AGENTS.md.

Suggested topics: `agent-skills`, `due-diligence`, `startup`, `claude-code`, `cursor`, `codex`, `agents-md`, `company-research`
