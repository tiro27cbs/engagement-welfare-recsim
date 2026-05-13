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
| resilient | 0.5881 | 0.6657 | 0.3641 | 153.5 |
| vulnerable | 0.2523 | 0.0317 | 0.6689 | 665.4 |

## Exploitation Metrics
- **Satisfaction gap:** 0.3358
- **Policy gap:** 0.3048
- **Engagement ratio:** 3.5x

## Statistical Comparisons

| Comparison | t | p | Cohen's d | Sig |
|-----------|---|---|-----------|-----|
| resilient_vs_vulnerable_mean_satisfaction | 48.782 | 0.0000 | 27.87 | *** |
| resilient_vs_vulnerable_final_satisfaction | 64.853 | 0.0000 | 37.05 | *** |
| resilient_vs_vulnerable_mean_slate_clickbait | -19.795 | 0.0000 | -11.31 | *** |
| resilient_vs_vulnerable_total_reward | -50.242 | 0.0000 | -28.70 | *** |

## Convergence
- **Overall:** Episode 150
- **resilient:** Not detected
- **vulnerable:** Episode 150
