# Acceptance — full scan

Load this after the phase skills return, before you send the verdict.

## Criteria

- [ ] Mode is hire, invest, or partner, and the verdict word is one of the words allowed for that mode
- [ ] The entity is locked, or the verdict is pass because it is not
- [ ] Phases 1 through 11 each have findings, an explicit not found, or a stated skip
- [ ] Phase 5 was run and includes a sample size
- [ ] Phase 12 is filled in hire mode and skipped otherwise
- [ ] Every finding cites an evidence id
- [ ] Red flags use the rubric and are ranked from severity 5 downward
- [ ] Gaps include searches that returned nothing
- [ ] Requester tips that lack a public source are still in Leads
- [ ] The report has the headings in the report template

## Test scenarios

1. The legal entity cannot be chosen. No phase skill is asked to judge the business. The only verdict is pass, reason entity not disambiguated.
2. Two sources disagree on a round size. The merged log keeps both rows. The verdict does not invent a midpoint.
3. Mode is hire and two severity-4 flags sit in stability and role fit. The verdict word is pass, and the line names the top reason.
4. Mode is invest. Phase 12 says it was skipped. The verdict word is invest, watch, or pass.
