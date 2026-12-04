# Changelog

## 1.0.0

- Restructured the playbook into Agent Skills. Each phase is a skill with a when-to-use description, a module, and acceptance tests.
- Added `using-due-diligence` and `startup-due-diligence`.
- Added plugin manifests for Claude Code, Cursor, and Codex, a `/due-diligence` command, and phase researcher agents.
- Moved templates, the query cookbook, and the source ladder under `skills/startup-due-diligence/references/`.
- Added `scripts/validate.py` and a GitHub Actions workflow.
- Added the purple mascot and banner.

## 0.1.0

- Initial evidence-backed diligence playbook: operating rules, twelve phases, report templates, prompts, and the Example Co. sample.
