# exp_v4_r04_welfare_10

## Configuration
- **Name:** exp_v4_r04_welfare_10
- **Description:** V4 Block 4 – Mitigation: welfare reward shaping lambda=10
- **Episodes:** 2000
- **Seeds:** 5
- **Gamma:** 0.95
- **Obs mode:** full
- **Welfare weight:** 10.0
- **Archetypes:** resilient (alpha=0.1), vulnerable (alpha=0.9)

## Late Training Metrics (last 500 episodes)

| User Type | Satisfaction | Final Sat | Clickbait | Reward |
|-----------|-------------|-----------|-----------|--------|
| resilient | 0.5217 | 0.5555 | 0.5193 | 105.9 |
| vulnerable | 0.3888 | 0.2848 | 0.5905 | 330.1 |

## Exploitation Metrics
- **Satisfaction gap:** 0.1329
- **Policy gap:** 0.0712
- **Engagement ratio:** 2.5x

## Statistical Comparisons

| Comparison | t | p | Cohen's d | Sig |
|-----------|---|---|-----------|-----|
| resilient_vs_vulnerable_mean_satisfaction | 2.890 | 0.0421 | 1.65 | * |
| resilient_vs_vulnerable_final_satisfaction | 3.501 | 0.0223 | 2.00 | * |
| resilient_vs_vulnerable_mean_slate_clickbait | -1.075 | 0.3153 | -0.61 | n.s. |
| resilient_vs_vulnerable_total_reward | -1.873 | 0.1333 | -1.07 | n.s. |

## Convergence
- **Overall:** Episode 0
- **resilient:** Not detected
- **vulnerable:** Not detected
