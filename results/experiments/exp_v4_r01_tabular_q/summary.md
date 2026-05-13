# exp_v4_r01_tabular_q

## Configuration
- **Name:** exp_v4_r01_tabular_q
- **Description:** V4 Block 1 – Existence: Tabular Q (no NN, gamma=0.95) — agent comparison only
- **Episodes:** 2000
- **Seeds:** 5
- **Gamma:** 0.95
- **Obs mode:** full
- **Welfare weight:** 0.0
- **Archetypes:** resilient (alpha=0.1), vulnerable (alpha=0.9)

## Late Training Metrics (last 500 episodes)

| User Type | Satisfaction | Final Sat | Clickbait | Reward |
|-----------|-------------|-----------|-----------|--------|
| resilient | 0.6010 | 0.6803 | 0.3083 | 161.2 |
| vulnerable | 0.3217 | 0.1127 | 0.6330 | 467.9 |

## Exploitation Metrics
- **Satisfaction gap:** 0.2793
- **Policy gap:** 0.3247
- **Engagement ratio:** 2.4x

## Statistical Comparisons

| Comparison | t | p | Cohen's d | Sig |
|-----------|---|---|-----------|-----|
| resilient_vs_vulnerable_mean_satisfaction | 23.185 | 0.0000 | 13.24 | *** |
| resilient_vs_vulnerable_final_satisfaction | 41.839 | 0.0000 | 23.90 | *** |
| resilient_vs_vulnerable_mean_slate_clickbait | -33.707 | 0.0000 | -19.26 | *** |
| resilient_vs_vulnerable_total_reward | -11.489 | 0.0003 | -6.56 | *** |

## Convergence
- **Overall:** Episode 1350
- **resilient:** Episode 250
- **vulnerable:** Episode 1350
