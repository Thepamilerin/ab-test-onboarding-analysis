# Onboarding friction experiment

**Recommendation:** keep the gate at level 30; don't move it to level 40.

[Live dashboard](https://thepamilerin.github.io/ab-test-onboarding-analysis)

**Data:** the public Cookie Cats A/B test (90,189 users), reframed as an onboarding friction question.

| Retention | Gate 30 | Gate 40 | Difference | p-value |
|---|---|---|---|---|
| Day 1 | 44.82% | 44.23% | 0.59pp | 0.074 |
| Day 7 | 19.02% | 18.20% | 0.82pp | 0.002 |

**Method:** sample ratio check, two-proportion z-tests, Beta-Binomial Bayesian model (99.9% probability that gate 30 is better on day 7), exploratory cuts by rounds played.

**Reproduce:** download `cookie_cats.csv` and run `python analysis.py cookie_cats.csv`.

**Limitations:** there is a sample ratio mismatch (p = 0.009), so the assignment mechanism should be audited and the test rerun. Cuts by rounds played are measured after assignment, so they are not causal segment effects. The fintech or app onboarding framing is illustrative, as the source data comes from a mobile game.
