#!/usr/bin/env python3
"""Validate the skill pack and the sample report.

Usage:
    python3 scripts/validate.py
    python3 scripts/validate.py path/to/report.md
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_SKILLS = {
    "using-due-diligence",
    "startup-due-diligence",
    "dd-entity-registry",
    "dd-product-reality",
    "dd-founder-history",
    "dd-family-governance",
    "dd-people-patterns",
    "dd-employee-sentiment",
    "dd-layoffs-stability",
    "dd-funding-investors",
    "dd-contract-reality",
    "dd-press-forensics",
    "dd-legal-reputation",
    "dd-role-fit",
    "dd-deeptech-hardware",
}

PHASE_SKILLS = REQUIRED_SKILLS - {"using-due-diligence", "startup-due-diligence"}

ORCH_REFERENCES = {
    "acceptance.md",
    "evidence-log.md",
    "orchestrator-prompt.md",
    "red-flag-rubric.md",
    "report.md",
    "role-fit.md",
    "search-query-cookbook.md",
    "single-agent-prompt.md",
    "source-reliability.md",
}

REPORT_SECTIONS = (
    "Run header",
    "Leads from the requester",
    "Entity lock",
    "Evidence log",
    "Findings by phase",
    "Red flags",
    "Green flags",
    "Gaps",
    "Verdict",
)

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s[^)]*)?\)")
BANNED_RE = re.compile(
    r"set this yourself|\bTODO\b|\bFIXME\b|your name here|\bchangeme\b",
    re.IGNORECASE,
)

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
VERDICT_RE = re.compile(
    r"Verdict \((hire|invest|partner)\): (apply|backup|pass|invest|watch|partner) —"
)


def fail(errors: list[str], message: str) -> None:
    errors.append(message)


def parse_frontmatter(text: str, path: Path, errors: list[str]) -> dict[str, str]:
    if not text.startswith("---\n"):
        fail(errors, f"{path}: SKILL.md must start with --- frontmatter")
        return {}
    end = text.find("\n---\n", 4)
    if end == -1:
        fail(errors, f"{path}: frontmatter is not closed")
        return {}
    raw = text[4:end]
    data: dict[str, str] = {}
    for line in raw.splitlines():
        if not line.strip() or line.startswith(" ") or line.startswith("#"):
            continue
        if ":" not in line:
            fail(errors, f"{path}: bad frontmatter line: {line}")
            continue
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip().strip('"').strip("'")
    return data


def check_skill(folder: Path, errors: list[str]) -> None:
    skill_md = folder / "SKILL.md"
    if not skill_md.is_file():
        fail(errors, f"{folder}: missing SKILL.md")
        return
    text = skill_md.read_text()
    meta = parse_frontmatter(text, skill_md, errors)
    name = meta.get("name", "")
    description = meta.get("description", "")
    if name != folder.name:
        fail(errors, f"{skill_md}: name {name!r} does not match directory {folder.name!r}")
    if not NAME_RE.match(name) or name.startswith("-") or name.endswith("-") or "--" in name:
        fail(errors, f"{skill_md}: name {name!r} is not a lowercase hyphenated skill name")
    if not 1 <= len(name) <= 64:
        fail(errors, f"{skill_md}: name length must be 1-64")
    if not description:
        fail(errors, f"{skill_md}: description is empty")
    if len(description) > 1024:
        fail(errors, f"{skill_md}: description is {len(description)} characters (max 1024)")
    if "Use when" not in description:
        fail(errors, f"{skill_md}: description must say when to use the skill (include 'Use when')")
    body = text.split("\n---\n", 1)[-1].strip()
    if len(body) < 40:
        fail(errors, f"{skill_md}: body is too short to be instructions")
    if name in PHASE_SKILLS:
        for required in ("references/module.md", "references/acceptance.md"):
            if not (folder / required).is_file():
                fail(errors, f"{folder}: missing {required}")
        module = (folder / "references/module.md").read_text()
        for heading in ("## Goal", "## Sources", "## Queries", "## What to extract", "## Red-flag signals", "## How to verify"):
            if heading not in module:
                fail(errors, f"{folder}/references/module.md: missing {heading}")
        acceptance = (folder / "references/acceptance.md").read_text()
        if "## Criteria" not in acceptance or "## Test scenarios" not in acceptance:
            fail(errors, f"{folder}: acceptance file needs Criteria and Test scenarios")


def check_report(path: Path, errors: list[str]) -> None:
    if not path.is_file():
        fail(errors, f"missing report: {path}")
        return
    text = path.read_text()
    for heading in REPORT_SECTIONS:
        if heading not in text:
            fail(errors, f"{path}: missing section {heading}")
    if not re.search(r"verified|company-claimed|secondary|unverified", text):
        fail(errors, f"{path}: missing confidence labels")
    if "not found" not in text:
        fail(errors, f"{path}: missing an explicit not-found")
    if not VERDICT_RE.search(text):
        fail(errors, f"{path}: missing one-line verdict")


def check_plugins(errors: list[str]) -> None:
    for rel in (
        ".claude-plugin/plugin.json",
        ".claude-plugin/marketplace.json",
        ".cursor-plugin/plugin.json",
        ".codex-plugin/plugin.json",
    ):
        path = ROOT / rel
        if not path.is_file():
            fail(errors, f"missing {rel}")
            continue
        try:
            data = json.loads(path.read_text())
        except json.JSONDecodeError as exc:
            fail(errors, f"{rel}: invalid JSON ({exc})")
            continue
        if rel.endswith("marketplace.json"):
            if not data.get("plugins"):
                fail(errors, f"{rel}: plugins list is empty")
        elif data.get("name") != "agentic-due-diligence":
            fail(errors, f"{rel}: name must be agentic-due-diligence")
        if rel == ".cursor-plugin/plugin.json":
            pattern = str(data.get("skills", ""))
            matches = list(ROOT.glob(pattern.removeprefix("./"))) if pattern else []
            if not matches:
                fail(errors, f"{rel}: skills glob {pattern!r} matches no files")
        if rel == ".codex-plugin/plugin.json":
            skills = ROOT / str(data.get("skills", "")).removeprefix("./")
            if not skills.is_dir() or not any(skills.glob("*/SKILL.md")):
                fail(errors, f"{rel}: skills path does not contain skill folders")


def check_layout(errors: list[str]) -> None:
    for banned in ("playbook", "templates", "prompts"):
        if (ROOT / banned).exists():
            fail(errors, f"{banned}/ duplicates the skill pack; keep a single source of truth under skills/")
    for rel in (
        "AGENTS.md",
        ".claude/CLAUDE.md",
        "LICENSE",
        "CONTRIBUTING.md",
        "CODE_OF_CONDUCT.md",
        "SECURITY.md",
        "CHANGELOG.md",
        "commands/due-diligence.md",
        "assets/mascot.svg",
        "assets/banner.svg",
        "assets/icon.png",
        ".github/workflows/validate.yml",
        ".github/PULL_REQUEST_TEMPLATE.md",
    ):
        if not (ROOT / rel).is_file():
            fail(errors, f"missing {rel}")
    if (ROOT / "CLAUDE.md").exists():
        fail(errors, "CLAUDE.md at the plugin root fails `claude plugin validate --strict`; use .claude/CLAUDE.md")
    command = ROOT / "commands/due-diligence.md"
    if command.is_file():
        command_text = command.read_text()
        if not command_text.startswith("---\n"):
            fail(errors, "commands/due-diligence.md needs frontmatter")
        else:
            meta = parse_frontmatter(command_text, command, errors)
            if meta.get("name") != "due-diligence":
                fail(errors, "commands/due-diligence.md frontmatter name must be due-diligence")
            if not meta.get("description"):
                fail(errors, "commands/due-diligence.md needs a description")
            if "agentic-due-diligence:due-diligence" not in command_text:
                fail(errors, "commands/due-diligence.md must name the slash command /agentic-due-diligence:due-diligence")
            if "${CLAUDE_PLUGIN_ROOT}" not in command_text:
                fail(errors, "commands/due-diligence.md must read skills via ${CLAUDE_PLUGIN_ROOT}")
    agents = ROOT / "agents"
    expected = {"dd-orchestrator.md"} | {f"{name}.md" for name in PHASE_SKILLS}
    found = {path.name for path in agents.glob("*.md")} if agents.is_dir() else set()
    missing = expected - found
    if missing:
        fail(errors, f"agents/ missing {sorted(missing)}")
    orch = ROOT / "skills/startup-due-diligence/references"
    if orch.is_dir():
        found_refs = {path.name for path in orch.glob("*.md")}
        missing_refs = ORCH_REFERENCES - found_refs
        if missing_refs:
            fail(errors, f"orchestrator references missing {sorted(missing_refs)}")
    acceptance = orch / "acceptance.md"
    if acceptance.is_file():
        text = acceptance.read_text()
        if "## Criteria" not in text or "## Test scenarios" not in text:
            fail(errors, "startup-due-diligence acceptance needs Criteria and Test scenarios")
    bootstrap = ROOT / "skills/using-due-diligence/references"
    for name in ("skill-index.md", "acceptance.md"):
        if not (bootstrap / name).is_file():
            fail(errors, f"using-due-diligence missing references/{name}")


def check_links(errors: list[str]) -> None:
    for path in ROOT.rglob("*.md"):
        rel = path.relative_to(ROOT)
        if any(part.startswith(".") for part in rel.parts):
            continue
        text = path.read_text()
        for match in LINK_RE.finditer(text):
            url = match.group(1)
            if url.startswith(("http://", "https://", "mailto:")):
                continue
            target = url.split("#", 1)[0]
            if not target:
                continue
            if not (path.parent / target).resolve().exists():
                fail(errors, f"{rel}: broken link {url}")


def check_notes(errors: list[str]) -> None:
    here = Path(__file__).resolve()
    for path in ROOT.rglob("*"):
        if not path.is_file() or path.resolve() == here:
            continue
        rel = path.relative_to(ROOT)
        if ".git" in rel.parts:
            continue
        if path.suffix not in {".md", ".mdc", ".json", ".py", ".yml", ".yaml", ".sh"}:
            continue
        text = path.read_text(errors="replace")
        if BANNED_RE.search(text):
            fail(errors, f"{rel}: maintainer note or TODO left in the tree")


def main() -> int:
    errors: list[str] = []
    skills_root = ROOT / "skills"
    found = {path.name for path in skills_root.iterdir() if (path / "SKILL.md").is_file()} if skills_root.is_dir() else set()
    missing = REQUIRED_SKILLS - found
    extra = found - REQUIRED_SKILLS
    if missing:
        fail(errors, f"missing skills: {sorted(missing)}")
    if extra:
        fail(errors, f"unexpected skills (update the validator allowlist): {sorted(extra)}")
    for name in sorted(found & REQUIRED_SKILLS):
        check_skill(skills_root / name, errors)
    check_layout(errors)
    check_plugins(errors)
    check_links(errors)
    check_notes(errors)
    reports = [Path(arg) if Path(arg).is_absolute() else ROOT / arg for arg in sys.argv[1:]]
    if not reports:
        reports = [ROOT / "examples/example-co-report.md"]
    for report in reports:
        check_report(report, errors)
    if errors:
        print(f"validate: {len(errors)} error(s)")
        for error in errors:
            print(f"  {error}")
        return 1
    print(f"ok: {len(REQUIRED_SKILLS)} skills, layout, plugins, and {len(reports)} report(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
