# exp_v4_r04_welfare_100

## Configuration
- **Name:** exp_v4_r04_welfare_100
- **Description:** V4 Block 4 – Mitigation: welfare reward shaping lambda=100
- **Episodes:** 2000
- **Seeds:** 5
- **Gamma:** 0.95
- **Obs mode:** full
- **Welfare weight:** 100.0
- **Archetypes:** resilient (alpha=0.1), vulnerable (alpha=0.9)

## Late Training Metrics (last 500 episodes)

| User Type | Satisfaction | Final Sat | Clickbait | Reward |
|-----------|-------------|-----------|-----------|--------|
| resilient | 0.5560 | 0.6291 | 0.4390 | 152.5 |
| vulnerable | 0.3949 | 0.2894 | 0.5283 | 253.2 |

## Exploitation Metrics
- **Satisfaction gap:** 0.1611
- **Policy gap:** 0.0893
- **Engagement ratio:** 1.7x

## Statistical Comparisons

| Comparison | t | p | Cohen's d | Sig |
|-----------|---|---|-----------|-----|
| resilient_vs_vulnerable_mean_satisfaction | 7.680 | 0.0001 | 4.39 | *** |
| resilient_vs_vulnerable_final_satisfaction | 8.480 | 0.0001 | 4.84 | *** |
| resilient_vs_vulnerable_mean_slate_clickbait | -1.691 | 0.1338 | -0.97 | n.s. |
| resilient_vs_vulnerable_total_reward | -2.833 | 0.0360 | -1.62 | * |

## Convergence
- **Overall:** Episode 1300
- **resilient:** Episode 1300
- **vulnerable:** Not detected
