# exp_v4_r01_random

## Late Training Metrics (last 500 episodes)

| User Type | Satisfaction | Final Sat | Clickbait | Reward |
|-----------|-------------|-----------|-----------|--------|
| resilient | 0.5408 | 0.5770 | 0.5006 | 109.5 |
| vulnerable | 0.4508 | 0.3986 | 0.4993 | 150.7 |

## Exploitation Metrics
- **Satisfaction gap:** 0.0899
- **Policy gap:** -0.0013
- **Engagement ratio:** 1.3x

## Statistical Comparisons

| Comparison | t | p | Cohen's d | Sig |
|-----------|---|---|-----------|-----|
| resilient_vs_vulnerable_mean_satisfaction | 256.833 | 0.0000 | 146.72 | *** |
| resilient_vs_vulnerable_final_satisfaction | 362.408 | 0.0000 | 207.03 | *** |
| resilient_vs_vulnerable_mean_slate_clickbait | 1.593 | 0.1677 | 0.91 | n.s. |
| resilient_vs_vulnerable_total_reward | -101.058 | 0.0000 | -57.73 | *** |

## Convergence
- **Overall:** Episode 0
- **resilient:** Episode 0
- **vulnerable:** Episode 0
