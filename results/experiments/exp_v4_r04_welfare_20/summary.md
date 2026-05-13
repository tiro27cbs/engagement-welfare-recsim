# exp_v4_r04_welfare_20

## Configuration
- **Name:** exp_v4_r04_welfare_20
- **Description:** V4 Block 4 – Mitigation: welfare reward shaping lambda=20
- **Episodes:** 2000
- **Seeds:** 5
- **Gamma:** 0.95
- **Obs mode:** full
- **Welfare weight:** 20.0
- **Archetypes:** resilient (alpha=0.1), vulnerable (alpha=0.9)

## Late Training Metrics (last 500 episodes)

| User Type | Satisfaction | Final Sat | Clickbait | Reward |
|-----------|-------------|-----------|-----------|--------|
| resilient | 0.5138 | 0.5506 | 0.5999 | 94.1 |
| vulnerable | 0.2806 | 0.0743 | 0.7079 | 619.4 |

## Exploitation Metrics
- **Satisfaction gap:** 0.2332
- **Policy gap:** 0.1079
- **Engagement ratio:** 4.7x

## Statistical Comparisons

| Comparison | t | p | Cohen's d | Sig |
|-----------|---|---|-----------|-----|
| resilient_vs_vulnerable_mean_satisfaction | 15.070 | 0.0000 | 8.61 | *** |
| resilient_vs_vulnerable_final_satisfaction | 15.755 | 0.0000 | 9.00 | *** |
| resilient_vs_vulnerable_mean_slate_clickbait | -2.191 | 0.0616 | -1.25 | n.s. |
| resilient_vs_vulnerable_total_reward | -8.777 | 0.0007 | -5.01 | *** |

## Convergence
- **Overall:** Episode 1700
- **resilient:** Episode 1700
- **vulnerable:** Episode 1650
