# exp_v4_r04_cap20

## Configuration
- **Name:** exp_v4_r04_cap20
- **Description:** V4 Block 4 – Mitigation: session cap at 20 steps
- **Episodes:** 2000
- **Seeds:** 5
- **Gamma:** 0.95
- **Obs mode:** full
- **Welfare weight:** 0.0
- **Archetypes:** resilient (alpha=0.1), vulnerable (alpha=0.9)

## Late Training Metrics (last 500 episodes)

| User Type | Satisfaction | Final Sat | Clickbait | Reward |
|-----------|-------------|-----------|-----------|--------|
| resilient | 0.5499 | 0.5968 | 0.4952 | 118.4 |
| vulnerable | 0.4140 | 0.3146 | 0.5532 | 228.8 |

## Exploitation Metrics
- **Satisfaction gap:** 0.1359
- **Policy gap:** 0.0580
- **Engagement ratio:** 1.7x

## Statistical Comparisons

| Comparison | t | p | Cohen's d | Sig |
|-----------|---|---|-----------|-----|
| resilient_vs_vulnerable_mean_satisfaction | 4.526 | 0.0047 | 2.59 | ** |
| resilient_vs_vulnerable_final_satisfaction | 4.681 | 0.0060 | 2.67 | ** |
| resilient_vs_vulnerable_mean_slate_clickbait | -1.002 | 0.3467 | -0.57 | n.s. |
| resilient_vs_vulnerable_total_reward | -2.206 | 0.0875 | -1.26 | n.s. |

## Convergence
- **Overall:** Episode 650
- **resilient:** Episode 650
- **vulnerable:** Episode 500
