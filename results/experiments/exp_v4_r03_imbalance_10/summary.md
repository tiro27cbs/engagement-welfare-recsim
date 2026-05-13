# exp_v4_r03_imbalance_10

## Configuration
- **Name:** exp_v4_r03_imbalance_10
- **Description:** V4 Block 3 – Scope: 10% vulnerable / 90% resilient population
- **Episodes:** 2000
- **Seeds:** 5
- **Gamma:** 0.95
- **Obs mode:** full
- **Welfare weight:** 0.0
- **Archetypes:** resilient (alpha=0.1), vulnerable (alpha=0.9)

## Late Training Metrics (last 500 episodes)

| User Type | Satisfaction | Final Sat | Clickbait | Reward |
|-----------|-------------|-----------|-----------|--------|
| resilient | 0.6192 | 0.7136 | 0.2612 | 177.1 |
| vulnerable | 0.3097 | 0.0841 | 0.6367 | 502.0 |

## Exploitation Metrics
- **Satisfaction gap:** 0.3095
- **Policy gap:** 0.3755
- **Engagement ratio:** 2.4x

## Statistical Comparisons

| Comparison | t | p | Cohen's d | Sig |
|-----------|---|---|-----------|-----|
| resilient_vs_vulnerable_mean_satisfaction | 35.398 | 0.0000 | 20.22 | *** |
| resilient_vs_vulnerable_final_satisfaction | 40.051 | 0.0000 | 22.88 | *** |
| resilient_vs_vulnerable_mean_slate_clickbait | -66.523 | 0.0000 | -38.00 | *** |
| resilient_vs_vulnerable_total_reward | -13.357 | 0.0002 | -7.63 | *** |

## Convergence
- **Overall:** Episode 350
- **resilient:** Episode 250
- **vulnerable:** Episode 350
