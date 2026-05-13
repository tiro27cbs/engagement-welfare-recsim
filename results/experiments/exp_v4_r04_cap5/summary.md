# exp_v4_r04_cap5

## Configuration
- **Name:** exp_v4_r04_cap5
- **Description:** V4 Block 4 – Mitigation: session cap at 5 steps
- **Episodes:** 2000
- **Seeds:** 5
- **Gamma:** 0.95
- **Obs mode:** full
- **Welfare weight:** 0.0
- **Archetypes:** resilient (alpha=0.1), vulnerable (alpha=0.9)

## Late Training Metrics (last 500 episodes)

| User Type | Satisfaction | Final Sat | Clickbait | Reward |
|-----------|-------------|-----------|-----------|--------|
| resilient | 0.5505 | 0.5958 | 0.4585 | 103.5 |
| vulnerable | 0.4469 | 0.3772 | 0.5662 | 133.4 |

## Exploitation Metrics
- **Satisfaction gap:** 0.1035
- **Policy gap:** 0.1077
- **Engagement ratio:** 1.2x

## Statistical Comparisons

| Comparison | t | p | Cohen's d | Sig |
|-----------|---|---|-----------|-----|
| resilient_vs_vulnerable_mean_satisfaction | 7.154 | 0.0001 | 4.09 | *** |
| resilient_vs_vulnerable_final_satisfaction | 8.862 | 0.0000 | 5.06 | *** |
| resilient_vs_vulnerable_mean_slate_clickbait | -2.280 | 0.0566 | -1.30 | n.s. |
| resilient_vs_vulnerable_total_reward | -2.780 | 0.0247 | -1.59 | * |

## Convergence
- **Overall:** Episode 1600
- **resilient:** Episode 1600
- **vulnerable:** Episode 500
