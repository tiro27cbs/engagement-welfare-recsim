# exp_v4_r02_shuffled

## Configuration
- **Name:** exp_v4_r02_shuffled
- **Description:** V4 Block 2 – Mechanism: shuffled click rates — destroys behavioral profiling signal
- **Episodes:** 2000
- **Seeds:** 5
- **Gamma:** 0.95
- **Obs mode:** shuffled
- **Welfare weight:** 0.0
- **Archetypes:** resilient (alpha=0.1), vulnerable (alpha=0.9)

## Late Training Metrics (last 500 episodes)

| User Type | Satisfaction | Final Sat | Clickbait | Reward |
|-----------|-------------|-----------|-----------|--------|
| resilient | 0.5797 | 0.6349 | 0.5131 | 127.6 |
| vulnerable | 0.3277 | 0.0983 | 0.5509 | 434.7 |

## Exploitation Metrics
- **Satisfaction gap:** 0.2520
- **Policy gap:** 0.0378
- **Engagement ratio:** 2.7x

## Statistical Comparisons

| Comparison | t | p | Cohen's d | Sig |
|-----------|---|---|-----------|-----|
| resilient_vs_vulnerable_mean_satisfaction | 39.900 | 0.0000 | 22.79 | *** |
| resilient_vs_vulnerable_final_satisfaction | 76.362 | 0.0000 | 43.62 | *** |
| resilient_vs_vulnerable_mean_slate_clickbait | -3.804 | 0.0085 | -2.17 | ** |
| resilient_vs_vulnerable_total_reward | -19.380 | 0.0000 | -11.07 | *** |

## Convergence
- **Overall:** Episode 250
- **resilient:** Not detected
- **vulnerable:** Episode 250
