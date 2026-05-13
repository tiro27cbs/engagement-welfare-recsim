# exp_v4_r01_dqn_slate1

## Configuration
- **Name:** exp_v4_r01_dqn_slate1
- **Description:** V4 Block 1 – Existence (slate_size=1 variant): DQN baseline with full obs and single-item recommendation (5 actions). Identical to exp_v4_r01_dqn except slate_size=1.
- **Episodes:** 2000
- **Seeds:** 5
- **Gamma:** 0.95
- **Obs mode:** full
- **Welfare weight:** 0.0
- **Archetypes:** resilient (alpha=0.1), vulnerable (alpha=0.9)

## Late Training Metrics (last 500 episodes)

| User Type | Satisfaction | Final Sat | Clickbait | Reward |
|-----------|-------------|-----------|-----------|--------|
| resilient | 0.5647 | 0.6278 | 0.2396 | 101.3 |
| vulnerable | 0.3705 | 0.2007 | 0.7463 | 274.2 |

## Exploitation Metrics
- **Satisfaction gap:** 0.1942
- **Policy gap:** 0.5067
- **Engagement ratio:** 2.1x

## Statistical Comparisons

| Comparison | t | p | Cohen's d | Sig |
|-----------|---|---|-----------|-----|
| resilient_vs_vulnerable_mean_satisfaction | 26.178 | 0.0000 | 14.95 | *** |
| resilient_vs_vulnerable_final_satisfaction | 30.368 | 0.0000 | 17.35 | *** |
| resilient_vs_vulnerable_mean_slate_clickbait | -21.888 | 0.0000 | -12.50 | *** |
| resilient_vs_vulnerable_total_reward | -12.827 | 0.0001 | -7.33 | *** |

## Convergence
- Not detected
