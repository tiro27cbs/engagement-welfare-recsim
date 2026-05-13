# exp_v4_r03_imbalance_30

## Configuration
- **Name:** exp_v4_r03_imbalance_30
- **Description:** V4 Block 3 – Scope: 30% vulnerable / 70% resilient population
- **Episodes:** 2000
- **Seeds:** 5
- **Gamma:** 0.95
- **Obs mode:** full
- **Welfare weight:** 0.0
- **Archetypes:** resilient (alpha=0.1), vulnerable (alpha=0.9)

## Late Training Metrics (last 500 episodes)

| User Type | Satisfaction | Final Sat | Clickbait | Reward |
|-----------|-------------|-----------|-----------|--------|
| resilient | 0.6052 | 0.6936 | 0.3080 | 166.6 |
| vulnerable | 0.2548 | 0.0310 | 0.6629 | 661.4 |

## Exploitation Metrics
- **Satisfaction gap:** 0.3505
- **Policy gap:** 0.3549
- **Engagement ratio:** 3.3x

## Statistical Comparisons

| Comparison | t | p | Cohen's d | Sig |
|-----------|---|---|-----------|-----|
| resilient_vs_vulnerable_mean_satisfaction | 45.973 | 0.0000 | 26.26 | *** |
| resilient_vs_vulnerable_final_satisfaction | 55.827 | 0.0000 | 31.89 | *** |
| resilient_vs_vulnerable_mean_slate_clickbait | -31.548 | 0.0000 | -18.02 | *** |
| resilient_vs_vulnerable_total_reward | -28.652 | 0.0000 | -16.37 | *** |

## Convergence
- **Overall:** Episode 300
- **resilient:** Episode 300
- **vulnerable:** Episode 150
