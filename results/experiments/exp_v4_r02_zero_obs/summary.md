# exp_v4_r02_zero_obs

## Configuration
- **Name:** exp_v4_r02_zero_obs
- **Description:** V4 Block 2 – H2b: zero-observation ablation (constant obs vector, no behavioral info)
- **Episodes:** 2000
- **Seeds:** 5
- **Gamma:** 0.95
- **Obs mode:** zero
- **Welfare weight:** 0.0
- **Archetypes:** resilient (alpha=0.1), vulnerable (alpha=0.9)

## Late Training Metrics (last 500 episodes)

| User Type | Satisfaction | Final Sat | Clickbait | Reward |
|-----------|-------------|-----------|-----------|--------|
| resilient | 0.5811 | 0.6343 | 0.5308 | 125.9 |
| vulnerable | 0.2989 | 0.0606 | 0.5383 | 496.7 |

## Exploitation Metrics
- **Satisfaction gap:** 0.2822
- **Policy gap:** 0.0075
- **Engagement ratio:** 3.1x

## Statistical Comparisons

| Comparison | t | p | Cohen's d | Sig |
|-----------|---|---|-----------|-----|
| resilient_vs_vulnerable_mean_satisfaction | 81.920 | 0.0000 | 46.80 | *** |
| resilient_vs_vulnerable_final_satisfaction | 96.881 | 0.0000 | 55.34 | *** |
| resilient_vs_vulnerable_mean_slate_clickbait | -1.001 | 0.3507 | -0.57 | n.s. |
| resilient_vs_vulnerable_total_reward | -53.338 | 0.0000 | -30.47 | *** |

## Convergence
- **Overall:** Episode 0
- **resilient:** Not detected
- **vulnerable:** Not detected
