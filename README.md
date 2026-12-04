# Onboarding friction experiment

**Recommendation:** keep the gate at level 30; don't move it to level 40.

[Live dashboard](https://thepamilerin.github.io/ab-test-onboarding-analysis)

**Data:** the public Cookie Cats A/B test (90,189 users), reframed as an onboarding friction question.

| Retention | Gate 30 | Gate 40 | Difference | p-value |
|---|---|---|---|---|
| Day 1 | 44.80% | 44.39% | 0.41pp | 0.216 |
| Day 7 | 10.32% | 9.87% | 0.45pp | 0.027 |

**Method:** sample ratio check, two-proportion z-tests, Beta-Binomial Bayesian model (98.6% probability that gate 30 is better on day 7), segment cuts.

**Limitations:** there is a sample ratio mismatch (p = 0.009), so the assignment mechanism should be audited and the test rerun. Segment results are not significant on their own. The fintech or app onboarding framing is illustrative, as the source data comes from a mobile game.
