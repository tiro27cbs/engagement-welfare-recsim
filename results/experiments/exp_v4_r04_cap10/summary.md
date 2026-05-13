# exp_v4_r04_cap10

## Configuration
- **Name:** exp_v4_r04_cap10
- **Description:** V4 Block 4 – Mitigation: session cap at 10 steps
- **Episodes:** 2000
- **Seeds:** 5
- **Gamma:** 0.95
- **Obs mode:** full
- **Welfare weight:** 0.0
- **Archetypes:** resilient (alpha=0.1), vulnerable (alpha=0.9)

## Late Training Metrics (last 500 episodes)

| User Type | Satisfaction | Final Sat | Clickbait | Reward |
|-----------|-------------|-----------|-----------|--------|
| resilient | 0.5371 | 0.5873 | 0.5228 | 111.2 |
| vulnerable | 0.4122 | 0.3098 | 0.5700 | 197.9 |

## Exploitation Metrics
- **Satisfaction gap:** 0.1249
- **Policy gap:** 0.0472
- **Engagement ratio:** 1.5x

## Statistical Comparisons

| Comparison | t | p | Cohen's d | Sig |
|-----------|---|---|-----------|-----|
| resilient_vs_vulnerable_mean_satisfaction | 3.987 | 0.0070 | 2.28 | ** |
| resilient_vs_vulnerable_final_satisfaction | 5.403 | 0.0015 | 3.09 | ** |
| resilient_vs_vulnerable_mean_slate_clickbait | -0.789 | 0.4531 | -0.45 | n.s. |
| resilient_vs_vulnerable_total_reward | -2.755 | 0.0376 | -1.57 | * |

## Convergence
- **Overall:** Episode 800
- **resilient:** Episode 250
- **vulnerable:** Episode 800
