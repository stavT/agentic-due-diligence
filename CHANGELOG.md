# Changelog

## 1.3.5

- Added a GitHub Pages landing site under `docs/` (HTML, sitemap, robots, site `llms.txt`) and a Pages deploy workflow.
- Linked the site from the README, added a startup due diligence checklist, and used the phrase "vet a startup before joining".

## 1.3.4

- Placed "startup due diligence agent skill" in the README lead, added reverse due diligence for job seekers, and aligned `llms.txt`/docs descriptions with the shortened repo description.
- Named agent skill, Claude Code skill, and startup red flags in headings and FAQ without a competitor table.

## 1.3.3

- Strengthened discoverability after an OpenSEO-threshold audit: positioning blockquote, what-this-is sections, FAQ phrased to match search queries, `docs/` guides with titles and descriptions, and a denser `llms.txt`.
- Left the banner, badges, satire layout, and single How it works section unchanged.

## 1.3.2

- Improved README and docs discoverability: keyword-rich intro and headings, FAQ, descriptive alt and link text, and an `llms.txt` map for AI assistants.
- Kept the single How it works section and the existing banner, badges, and satire layout.

## 1.3.1

- Replaced the portrait on the Theranos satire card with the "Why would I deceive you?" GIF and removed the photo credit.
- Cropped the satire scan to the prompt, the red-flag table, and the verdict, and stacked it under the GIF so the table stays readable.

## 1.3.0

- Added real Cursor screenshots of a scan on the fictional Nimbus Robotics, its evidence pack and full report under `examples/`, a phase-flow diagram, and a labeled Theranos satire card.
- Labeled the Theranos satire card.

## 1.2.0

- Lead the README with the banner, brand-colored badges, a one-line description, and one install command for the whole pack.
- Document the Claude Code command as `/agentic-due-diligence:due-diligence`.
- Document `gemini skills install … --path skills`, which installs every skill in this pack.
- Fix skill links that pointed one directory above the files they named.
- Move project instructions to `.claude/CLAUDE.md` so `claude plugin validate --strict` passes.
- Teach the validator to require the leads section, resolving links, and no leftover TODOs.
- Add a PNG listing icon rendered from the mascot.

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
