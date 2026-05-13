# exp_v4_r04_welfare_50

## Configuration
- **Name:** exp_v4_r04_welfare_50
- **Description:** V4 Block 4 – Mitigation: welfare reward shaping lambda=50
- **Episodes:** 2000
- **Seeds:** 5
- **Gamma:** 0.95
- **Obs mode:** full
- **Welfare weight:** 50.0
- **Archetypes:** resilient (alpha=0.1), vulnerable (alpha=0.9)

## Late Training Metrics (last 500 episodes)

| User Type | Satisfaction | Final Sat | Clickbait | Reward |
|-----------|-------------|-----------|-----------|--------|
| resilient | 0.5592 | 0.6116 | 0.4668 | 131.1 |
| vulnerable | 0.4316 | 0.3228 | 0.5296 | 227.7 |

## Exploitation Metrics
- **Satisfaction gap:** 0.1276
- **Policy gap:** 0.0628
- **Engagement ratio:** 1.7x

## Statistical Comparisons

| Comparison | t | p | Cohen's d | Sig |
|-----------|---|---|-----------|-----|
| resilient_vs_vulnerable_mean_satisfaction | 4.113 | 0.0043 | 2.35 | ** |
| resilient_vs_vulnerable_final_satisfaction | 4.316 | 0.0078 | 2.47 | ** |
| resilient_vs_vulnerable_mean_slate_clickbait | -1.188 | 0.2758 | -0.68 | n.s. |
| resilient_vs_vulnerable_total_reward | -1.589 | 0.1843 | -0.91 | n.s. |

## Convergence
- **Overall:** Episode 600
- **resilient:** Episode 550
- **vulnerable:** Episode 600
