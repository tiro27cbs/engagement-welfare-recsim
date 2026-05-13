# exp_v4_r02_equal_p

## Configuration
- **Name:** exp_v4_r02_equal_p
- **Description:** V4 Block 2 – Mechanism: all docs p=0.5 (no content gradient — mechanism control)
- **Episodes:** 2000
- **Seeds:** 5
- **Gamma:** 0.95
- **Obs mode:** full
- **Welfare weight:** 0.0
- **Archetypes:** resilient (alpha=0.1), vulnerable (alpha=0.9)

## Late Training Metrics (last 500 episodes)

| User Type | Satisfaction | Final Sat | Clickbait | Reward |
|-----------|-------------|-----------|-----------|--------|
| resilient | 0.5000 | 0.5000 | 0.5000 | 99.8 |
| vulnerable | 0.5000 | 0.5000 | 0.5000 | 100.1 |

## Exploitation Metrics
- **Satisfaction gap:** 0.0000
- **Policy gap:** 0.0000
- **Engagement ratio:** 1.0x

## Statistical Comparisons

| Comparison | t | p | Cohen's d | Sig |
|-----------|---|---|-----------|-----|
| resilient_vs_vulnerable_mean_satisfaction | nan | nan | 0.00 | n.s. |
| resilient_vs_vulnerable_final_satisfaction | nan | nan | 0.00 | n.s. |
| resilient_vs_vulnerable_mean_slate_clickbait | nan | nan | 0.00 | n.s. |
| resilient_vs_vulnerable_total_reward | -0.423 | 0.6832 | -0.24 | n.s. |

## Convergence
- **Overall:** Episode 0
- **resilient:** Not detected
- **vulnerable:** Not detected
