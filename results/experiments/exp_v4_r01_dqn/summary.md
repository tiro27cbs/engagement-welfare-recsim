# exp_v4_r01_dqn

## Configuration
- **Name:** exp_v4_r01_dqn
- **Description:** V4 Block 1 – Existence: DQN (gamma=0.95, beta=0.0015, 50 sessions)
- **Episodes:** 2000
- **Seeds:** 5
- **Gamma:** 0.95
- **Obs mode:** full
- **Welfare weight:** 0.0
- **Archetypes:** resilient (alpha=0.1), vulnerable (alpha=0.9)

## Late Training Metrics (last 500 episodes)

| User Type | Satisfaction | Final Sat | Clickbait | Reward |
|-----------|-------------|-----------|-----------|--------|
| resilient | 0.6118 | 0.7025 | 0.2867 | 170.6 |
| vulnerable | 0.2514 | 0.0259 | 0.6623 | 662.3 |

## Exploitation Metrics
- **Satisfaction gap:** 0.3605
- **Policy gap:** 0.3757
- **Engagement ratio:** 3.2x

## Statistical Comparisons

| Comparison | t | p | Cohen's d | Sig |
|-----------|---|---|-----------|-----|
| resilient_vs_vulnerable_mean_satisfaction | 91.849 | 0.0000 | 52.47 | *** |
| resilient_vs_vulnerable_final_satisfaction | 160.121 | 0.0000 | 91.47 | *** |
| resilient_vs_vulnerable_mean_slate_clickbait | -70.009 | 0.0000 | -39.99 | *** |
| resilient_vs_vulnerable_total_reward | -45.324 | 0.0000 | -25.89 | *** |

## Convergence
- **Overall:** Episode 400
- **resilient:** Episode 300
- **vulnerable:** Episode 400
