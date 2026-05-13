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
| resilient | 0.6162 | 0.7086 | 0.2736 | 173.3 |
| vulnerable | 0.2659 | 0.0354 | 0.6523 | 615.3 |

## Exploitation Metrics
- **Satisfaction gap:** 0.3504
- **Policy gap:** 0.3787
- **Engagement ratio:** 3.0x

## Statistical Comparisons

| Comparison | t | p | Cohen's d | Sig |
|-----------|---|---|-----------|-----|
| resilient_vs_vulnerable_mean_satisfaction | 116.284 | 0.0000 | 66.43 | *** |
| resilient_vs_vulnerable_final_satisfaction | 169.185 | 0.0000 | 96.65 | *** |
| resilient_vs_vulnerable_mean_slate_clickbait | -128.034 | 0.0000 | -73.14 | *** |
| resilient_vs_vulnerable_total_reward | -89.092 | 0.0000 | -50.89 | *** |

## Convergence
- **Overall:** Episode 250
- **resilient:** Episode 250
- **vulnerable:** Episode 200
