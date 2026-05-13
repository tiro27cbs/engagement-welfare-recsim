# exp_v4_r02_zero_obs_slate1

## Configuration
- **Name:** exp_v4_r02_zero_obs_slate1
- **Description:** V4 Block 2 – H2b control: zero-observation + slate_size=1 (single-item recommendation, 5 actions). Tests whether a blind agent still differentiates without a heterogeneous slate.
- **Episodes:** 2000
- **Seeds:** 5
- **Gamma:** 0.95
- **Obs mode:** zero
- **Welfare weight:** 0.0
- **Archetypes:** resilient (alpha=0.1), vulnerable (alpha=0.9)

## Late Training Metrics (last 500 episodes)

| User Type | Satisfaction | Final Sat | Clickbait | Reward |
|-----------|-------------|-----------|-----------|--------|
| resilient | 0.5134 | 0.5246 | 0.7488 | 37.1 |
| vulnerable | 0.3428 | 0.1567 | 0.7442 | 317.0 |

## Exploitation Metrics
- **Satisfaction gap:** 0.1706
- **Policy gap:** -0.0046
- **Engagement ratio:** 4.2x

## Statistical Comparisons

| Comparison | t | p | Cohen's d | Sig |
|-----------|---|---|-----------|-----|
| resilient_vs_vulnerable_mean_satisfaction | 3.750 | 0.0101 | 2.14 | * |
| resilient_vs_vulnerable_final_satisfaction | 3.816 | 0.0108 | 2.18 | * |
| resilient_vs_vulnerable_mean_slate_clickbait | 0.019 | 0.9850 | 0.01 | n.s. |
| resilient_vs_vulnerable_total_reward | -3.537 | 0.0185 | -2.02 | * |

## Convergence
- **Overall:** Episode 650
- **resilient:** Episode 650
- **vulnerable:** Episode 650
