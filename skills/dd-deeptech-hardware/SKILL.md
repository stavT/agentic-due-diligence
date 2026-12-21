---
name: dd-deeptech-hardware
description: "Verify physical-tech, hardware, robotics, energy, biotech, and university spin-off claims including TRL, physics, patents/FTO, BOM/DFM, certifications, and TTO terms. Use when evaluating a hardware, deep-tech, industrial, climate, or spin-off company."
---

# DeepTech and hardware reality

Use after the entity is locked, whenever the company builds physical devices, IoT, robotics, energy systems, chemistry/biotech, or spins out of a university or research lab.

This skill is a domain phase module for physical-tech diligence. The full module, with sources, queries, extraction fields, red flags, and verify steps, is [references/module.md](references/module.md). Read that file and follow it. Do not replace it with a generic web summary.

## Instructions

1. Use the entity lock. If the lock is missing, stop and say so.
2. Work the module's queries. Record empty searches as **not found** with the query and the date.
3. Add evidence rows: id, claim, source URL, confidence (`verified`, `company-claimed`, `secondary`, or `unverified`), and verified? (`yes` only when the label is `verified`).
4. Return phase notes that cite those ids. Do not write the verdict. The orchestrating skill scores flags.
5. When the notes are drafted, load [references/acceptance.md](references/acceptance.md) and do not finish until the criteria hold.

Shared ladder and queries: [source reliability](../startup-due-diligence/references/source-reliability.md), [query cookbook](../startup-due-diligence/references/search-query-cookbook.md). Rules that always apply: [AGENTS.md](../../AGENTS.md).

## Do not

- Contact, message, connect with, or apply to anyone.
- Create an account.
- Fabricate a URL, a patent number, a certification, a test metric, or a quote.
- Treat a lab demo, grant announcement, or patent application as proof of field readiness or freedom-to-operate.
