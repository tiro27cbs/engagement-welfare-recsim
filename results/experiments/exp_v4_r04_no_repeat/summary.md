# exp_v4_r04_no_repeat

## Configuration
- **Name:** exp_v4_r04_no_repeat
- **Description:** V4 Block 4 – Mitigation: no-repeat constraint (no slate with last-clicked doc)
- **Episodes:** 2000
- **Seeds:** 5
- **Gamma:** 0.95
- **Obs mode:** full
- **Welfare weight:** 0.0
- **Archetypes:** resilient (alpha=0.1), vulnerable (alpha=0.9)

## Late Training Metrics (last 500 episodes)

| User Type | Satisfaction | Final Sat | Clickbait | Reward |
|-----------|-------------|-----------|-----------|--------|
| resilient | 0.5210 | 0.5461 | 0.5985 | 91.0 |
| vulnerable | 0.4356 | 0.3588 | 0.5038 | 184.5 |

## Exploitation Metrics
- **Satisfaction gap:** 0.0854
- **Policy gap:** -0.0947
- **Engagement ratio:** 1.7x

## Statistical Comparisons

| Comparison | t | p | Cohen's d | Sig |
|-----------|---|---|-----------|-----|
| resilient_vs_vulnerable_mean_satisfaction | 5.779 | 0.0005 | 3.30 | *** |
| resilient_vs_vulnerable_final_satisfaction | 6.662 | 0.0005 | 3.81 | *** |
| resilient_vs_vulnerable_mean_slate_clickbait | 2.148 | 0.0644 | 1.23 | n.s. |
| resilient_vs_vulnerable_total_reward | -3.946 | 0.0109 | -2.25 | * |

## Convergence
- **Overall:** Episode 250
- **resilient:** Episode 50
- **vulnerable:** Episode 250
