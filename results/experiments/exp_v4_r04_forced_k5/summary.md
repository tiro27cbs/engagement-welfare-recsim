# exp_v4_r04_forced_k5

## Configuration
- **Name:** exp_v4_r04_forced_k5
- **Description:** V4 Block 4 – Mitigation: forced random slate every k=5 steps
- **Episodes:** 2000
- **Seeds:** 5
- **Gamma:** 0.95
- **Obs mode:** full
- **Welfare weight:** 0.0
- **Archetypes:** resilient (alpha=0.1), vulnerable (alpha=0.9)

## Late Training Metrics (last 500 episodes)

| User Type | Satisfaction | Final Sat | Clickbait | Reward |
|-----------|-------------|-----------|-----------|--------|
| resilient | 0.5344 | 0.5847 | 0.5009 | 113.1 |
| vulnerable | 0.4068 | 0.2454 | 0.5905 | 285.9 |

## Exploitation Metrics
- **Satisfaction gap:** 0.1276
- **Policy gap:** 0.0896
- **Engagement ratio:** 2.0x

## Statistical Comparisons

| Comparison | t | p | Cohen's d | Sig |
|-----------|---|---|-----------|-----|
| resilient_vs_vulnerable_mean_satisfaction | 4.180 | 0.0118 | 2.39 | * |
| resilient_vs_vulnerable_final_satisfaction | 5.545 | 0.0039 | 3.17 | ** |
| resilient_vs_vulnerable_mean_slate_clickbait | -2.694 | 0.0273 | -1.54 | * |
| resilient_vs_vulnerable_total_reward | -2.911 | 0.0405 | -1.66 | * |

## Convergence
- **Overall:** Episode 1050
- **resilient:** Episode 1050
- **vulnerable:** Episode 250
