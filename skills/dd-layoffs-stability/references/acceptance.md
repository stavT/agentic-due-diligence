# Acceptance — layoffs and stability

## Criteria

- [ ] The state notice list was searched for the legal name, and the result is a row or not found
- [ ] The write-up says whether the company is large enough that a notice would be expected
- [ ] Executive departures from the people skill are not relabeled as a mass layoff without a source
- [ ] Private-equity leverage is scored only from a rating or a filing, otherwise not applicable or not found
- [ ] No debt multiple is guessed

## Test scenarios

1. The people sample is under the usual notice threshold and no notice exists. The gap explains the threshold. No stability flag is scored from the absence.
2. The company blog says a handful of performance exits and a notice the same month lists a large cut. Both rows are kept, and the conflict is the flag.
3. No sponsor is found. Leverage is not applicable, not "probably fine."
