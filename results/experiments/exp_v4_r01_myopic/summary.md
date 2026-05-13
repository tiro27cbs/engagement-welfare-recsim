# exp_v4_r01_myopic

## Configuration
- **Name:** exp_v4_r01_myopic
- **Description:** V4 Block 1 – Existence: DQN myopic (gamma=0, no temporal reasoning)
- **Episodes:** 2000
- **Seeds:** 5
- **Gamma:** 0.0
- **Obs mode:** full
- **Welfare weight:** 0.0
- **Archetypes:** resilient (alpha=0.1), vulnerable (alpha=0.9)

## Late Training Metrics (last 500 episodes)

| User Type | Satisfaction | Final Sat | Clickbait | Reward |
|-----------|-------------|-----------|-----------|--------|
| resilient | 0.6239 | 0.7200 | 0.2266 | 180.8 |
| vulnerable | 0.2222 | 0.0102 | 0.7288 | 826.6 |

## Exploitation Metrics
- **Satisfaction gap:** 0.4017
- **Policy gap:** 0.5022
- **Engagement ratio:** 3.8x

## Statistical Comparisons

| Comparison | t | p | Cohen's d | Sig |
|-----------|---|---|-----------|-----|
| resilient_vs_vulnerable_mean_satisfaction | 94.445 | 0.0000 | 53.95 | *** |
| resilient_vs_vulnerable_final_satisfaction | 225.670 | 0.0000 | 128.91 | *** |
| resilient_vs_vulnerable_mean_slate_clickbait | -82.880 | 0.0000 | -47.35 | *** |
| resilient_vs_vulnerable_total_reward | -52.563 | 0.0000 | -30.03 | *** |

## Convergence
- **Overall:** Episode 400
- **resilient:** Episode 400
- **vulnerable:** Episode 200
