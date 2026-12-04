---
name: using-due-diligence
description: "Check this pack's skills before any company research response. Use when a task mentions diligence, a startup, an employer, an investment, a vendor, a founder, or a company URL."
---

# Using due diligence skills

<SUBAGENT-STOP>
If you were dispatched as a phase researcher with a single module to run, ignore this skill and follow the module you were given.
</SUBAGENT-STOP>

If a due-diligence skill might apply, read it before you research. Do not open with a vibe summary and look for a skill afterward.

## The rule

1. Read [references/skill-index.md](references/skill-index.md).
2. Say which skill you are using, then follow that skill's `SKILL.md`.
3. A full scan uses [startup-due-diligence](../startup-due-diligence/SKILL.md). A narrow question uses the one phase skill that matches, after the entity is locked.
4. User instructions and [AGENTS.md](../../../AGENTS.md) win when they conflict with a skill. Do not skip the evidence rules in AGENTS.md.

## Priority

- "Scan this company" → `startup-due-diligence`
- "Is this the right legal entity?" → `dd-entity-registry`
- "Should I take the job?" → `startup-due-diligence` in hire mode, which includes `dd-role-fit`
- "Is this contract claim real?" → `dd-entity-registry` if needed, then `dd-contract-reality`

## Red flags

| Thought | What to do instead |
| --- | --- |
| "I already know this kind of company" | Read the skill. Research this target. |
| "A quick search is enough" | The skill says what to search and what to log. |
| "I will skip the people phase" | On a full scan, people patterns are mandatory. |
| "The website looks polished" | Company pages are claims. Log them as claims. |

When you are unsure the pack was applied, load [references/acceptance.md](references/acceptance.md).
