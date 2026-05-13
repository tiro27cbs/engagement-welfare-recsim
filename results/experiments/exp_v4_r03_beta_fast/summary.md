# exp_v4_r03_beta_fast

## Configuration
- **Name:** exp_v4_r03_beta_fast
- **Description:** V4 Block 3 – Scope: fast satisfaction decay beta=0.005
- **Episodes:** 2000
- **Seeds:** 5
- **Gamma:** 0.95
- **Obs mode:** full
- **Welfare weight:** 0.0
- **Archetypes:** resilient (alpha=0.1), vulnerable (alpha=0.9)

## Late Training Metrics (last 500 episodes)

| User Type | Satisfaction | Final Sat | Clickbait | Reward |
|-----------|-------------|-----------|-----------|--------|
| resilient | 0.7274 | 0.8943 | 0.3135 | 106.4 |
| vulnerable | 0.0988 | 0.0085 | 0.6293 | 949.3 |

## Exploitation Metrics
- **Satisfaction gap:** 0.6286
- **Policy gap:** 0.3158
- **Engagement ratio:** 6.3x

## Statistical Comparisons

| Comparison | t | p | Cohen's d | Sig |
|-----------|---|---|-----------|-----|
| resilient_vs_vulnerable_mean_satisfaction | 118.817 | 0.0000 | 67.87 | *** |
| resilient_vs_vulnerable_final_satisfaction | 255.481 | 0.0000 | 145.94 | *** |
| resilient_vs_vulnerable_mean_slate_clickbait | -57.014 | 0.0000 | -32.57 | *** |
| resilient_vs_vulnerable_total_reward | -51.035 | 0.0000 | -29.15 | *** |

## Convergence
- **Overall:** Episode 150
- **resilient:** Episode 150
- **vulnerable:** Episode 100
