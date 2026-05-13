# exp_v4_r04_diversity

## Configuration
- **Name:** exp_v4_r04_diversity
- **Description:** V4 Block 4 – Mitigation: diversity constraint (slates must include p<=0.25 item)
- **Episodes:** 2000
- **Seeds:** 5
- **Gamma:** 0.95
- **Obs mode:** full
- **Welfare weight:** 0.0
- **Archetypes:** resilient (alpha=0.1), vulnerable (alpha=0.9)

## Late Training Metrics (last 500 episodes)

| User Type | Satisfaction | Final Sat | Clickbait | Reward |
|-----------|-------------|-----------|-----------|--------|
| resilient | 0.5766 | 0.6544 | 0.3931 | 153.7 |
| vulnerable | 0.4397 | 0.3571 | 0.4440 | 183.7 |

## Exploitation Metrics
- **Satisfaction gap:** 0.1369
- **Policy gap:** 0.0510
- **Engagement ratio:** 1.1x

## Statistical Comparisons

| Comparison | t | p | Cohen's d | Sig |
|-----------|---|---|-----------|-----|
| resilient_vs_vulnerable_mean_satisfaction | 6.820 | 0.0009 | 3.90 | *** |
| resilient_vs_vulnerable_final_satisfaction | 7.218 | 0.0007 | 4.12 | *** |
| resilient_vs_vulnerable_mean_slate_clickbait | -1.980 | 0.0916 | -1.13 | n.s. |
| resilient_vs_vulnerable_total_reward | -0.974 | 0.3828 | -0.56 | n.s. |

## Convergence
- **Overall:** Episode 550
- **resilient:** Episode 150
- **vulnerable:** Episode 550
