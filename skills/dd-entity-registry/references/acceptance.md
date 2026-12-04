# Acceptance — entity and registry

Load this file when you are checking the phase, not while you are still searching.

## Criteria

- [ ] Legal name, suffix, formation state, and formation date are filled, or the entity is explicitly not locked
- [ ] Registered agent and principal office are recorded, and the office is labeled (agent mill, coworking, commercial, residential, or not found)
- [ ] Domain creation date is noted, and it is not treated as the company's age
- [ ] Lookalikes you opened are listed with the field that separated them
- [ ] A claimed "since" or "years of" date is compared with the formation date

## Test scenarios

1. Two registries share the short name. The lock keeps one and writes why the other was rejected.
2. The site says the company has operated for many years and the registry date is recent. Both dates are in the evidence log, and the gap is flagged rather than averaged.
3. No registry row matches the domain. The scan stops. The verdict is pass because the entity is not disambiguated. Later phase skills do not run.
