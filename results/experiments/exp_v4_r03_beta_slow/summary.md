# exp_v4_r03_beta_slow

## Configuration
- **Name:** exp_v4_r03_beta_slow
- **Description:** V4 Block 3 – Scope: slow satisfaction decay beta=0.0005
- **Episodes:** 2000
- **Seeds:** 5
- **Gamma:** 0.95
- **Obs mode:** full
- **Welfare weight:** 0.0
- **Archetypes:** resilient (alpha=0.1), vulnerable (alpha=0.9)

## Late Training Metrics (last 500 episodes)

| User Type | Satisfaction | Final Sat | Clickbait | Reward |
|-----------|-------------|-----------|-----------|--------|
| resilient | 0.5457 | 0.5879 | 0.2822 | 220.7 |
| vulnerable | 0.4415 | 0.3732 | 0.7005 | 323.0 |

## Exploitation Metrics
- **Satisfaction gap:** 0.1042
- **Policy gap:** 0.4182
- **Engagement ratio:** 1.4x

## Statistical Comparisons

| Comparison | t | p | Cohen's d | Sig |
|-----------|---|---|-----------|-----|
| resilient_vs_vulnerable_mean_satisfaction | 116.131 | 0.0000 | 66.34 | *** |
| resilient_vs_vulnerable_final_satisfaction | 161.643 | 0.0000 | 92.34 | *** |
| resilient_vs_vulnerable_mean_slate_clickbait | -134.416 | 0.0000 | -76.79 | *** |
| resilient_vs_vulnerable_total_reward | -38.187 | 0.0000 | -21.81 | *** |

## Convergence
- **Overall:** Episode 400
- **resilient:** Episode 400
- **vulnerable:** Episode 250
