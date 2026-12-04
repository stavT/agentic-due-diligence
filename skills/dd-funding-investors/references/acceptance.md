# Acceptance — funding and investors

## Criteria

- [ ] Each stated round has a date, an amount, a source, and a confidence label, or it is not found
- [ ] A filing amount and a press amount that disagree are two rows, not a midpoint
- [ ] Valuation is omitted unless a filing or a named article states it
- [ ] Runway shows every input and the word estimate, or says not estimated
- [ ] A paywalled database is a gap, not a number from memory

## Test scenarios

1. The press release says one amount and the notice says another. Both ids appear in the red-flag row. The verdict does not quote an average.
2. Cash is unknown. The report says runway was not estimated.
3. The company names an investor and that investor's portfolio page does not list the company. The absence is a gap or a material flag, not a fake-deal verdict by itself.
