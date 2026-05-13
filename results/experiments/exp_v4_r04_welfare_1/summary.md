# exp_v4_r04_welfare_1

## Configuration
- **Name:** exp_v4_r04_welfare_1
- **Description:** V4 Block 4 – Mitigation: welfare reward shaping lambda=1
- **Episodes:** 2000
- **Seeds:** 5
- **Gamma:** 0.95
- **Obs mode:** full
- **Welfare weight:** 1.0
- **Archetypes:** resilient (alpha=0.1), vulnerable (alpha=0.9)

## Late Training Metrics (last 500 episodes)

| User Type | Satisfaction | Final Sat | Clickbait | Reward |
|-----------|-------------|-----------|-----------|--------|
| resilient | 0.5305 | 0.5765 | 0.5853 | 104.4 |
| vulnerable | 0.3000 | 0.1172 | 0.6227 | 588.1 |

## Exploitation Metrics
- **Satisfaction gap:** 0.2305
- **Policy gap:** 0.0374
- **Engagement ratio:** 4.1x

## Statistical Comparisons

| Comparison | t | p | Cohen's d | Sig |
|-----------|---|---|-----------|-----|
| resilient_vs_vulnerable_mean_satisfaction | 5.068 | 0.0060 | 2.89 | ** |
| resilient_vs_vulnerable_final_satisfaction | 5.889 | 0.0032 | 3.36 | ** |
| resilient_vs_vulnerable_mean_slate_clickbait | -0.870 | 0.4145 | -0.50 | n.s. |
| resilient_vs_vulnerable_total_reward | -4.072 | 0.0150 | -2.33 | * |

## Convergence
- **Overall:** Episode 300
- **resilient:** Episode 300
- **vulnerable:** Not detected
