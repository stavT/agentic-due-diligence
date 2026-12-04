# Acceptance — employee sentiment

## Criteria

- [ ] Rating, count, and the date you looked are recorded, or the source is not found
- [ ] The last 12 months are summarized before older themes
- [ ] A burst of similar reviews is counted (how many, how many days) and discounted, not labeled as proven fake
- [ ] Login walls are gaps unless an existing signed-in session was actually read
- [ ] A single anonymous post stays unverified

## Test scenarios

1. Nine reviews, seven of them five-star and posted in ten days. The report shows the average and the timing together.
2. One forum post alleges missed payroll and nowhere else says it. It stays unverified and out of the ranked flags.
3. The review site is login-walled and no session is available. The result is not found (login wall), not a guessed rating.
