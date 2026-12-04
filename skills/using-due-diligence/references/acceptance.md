# Acceptance — using this pack

## Criteria

- [ ] Before research, the agent read this pack's skill index and named the skills it will load
- [ ] A full scan loads startup-due-diligence, not a phase skill alone
- [ ] A single question loads only the phase skill that fits, plus the entity skill when the name is not locked
- [ ] The agent does not answer from memory of a different company

## Test scenarios

1. The user asks only whether a contract claim is real. The agent loads dd-contract-reality (and dd-entity-registry if the entity is not locked) and does not run a 12-phase report unless asked.
2. The user asks for a full hire scan. The agent loads startup-due-diligence and the phase skills, including dd-people-patterns and dd-role-fit.
3. The user asks a question with no company. The agent asks for the URL or the legal name instead of picking a famous example.
