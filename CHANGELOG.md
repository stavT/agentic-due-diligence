# Changelog

## 1.2.0

- Lead the README with the banner, then color brand badges, a one-line description, and the install command.
- Document the Claude Code command as `/agentic-due-diligence:due-diligence`.
- Document `gemini skills install … --path skills`, which is the path Gemini CLI actually scans.

## 1.1.0

- Lead the README with `npx skills add stavT/agentic-due-diligence`.
- Document a per-agent quickstart for Claude Code, Cursor, Codex, Gemini CLI, GitHub Copilot, always-on agents, and a plain AGENTS.md clone.
- Separate description-triggered skills from the Claude Code `/due-diligence` slash command.

## 1.0.0

- Restructured the playbook into Agent Skills. Each phase is a skill with a when-to-use description, a module, and acceptance tests.
- Added `using-due-diligence` and `startup-due-diligence`.
- Added plugin manifests for Claude Code, Cursor, and Codex, a `/due-diligence` command, and phase researcher agents.
- Moved templates, the query cookbook, and the source ladder under `skills/startup-due-diligence/references/`.
- Added `scripts/validate.py` and a GitHub Actions workflow.
- Added the purple mascot and banner.

## 0.1.0

- Initial evidence-backed diligence playbook: operating rules, twelve phases, report templates, prompts, and the Example Co. sample.
