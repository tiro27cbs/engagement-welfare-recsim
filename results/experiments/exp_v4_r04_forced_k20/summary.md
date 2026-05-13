# exp_v4_r04_forced_k20

## Configuration
- **Name:** exp_v4_r04_forced_k20
- **Description:** V4 Block 4 – Mitigation: forced random slate every k=20 steps
- **Episodes:** 2000
- **Seeds:** 5
- **Gamma:** 0.95
- **Obs mode:** full
- **Welfare weight:** 0.0
- **Archetypes:** resilient (alpha=0.1), vulnerable (alpha=0.9)

## Late Training Metrics (last 500 episodes)

| User Type | Satisfaction | Final Sat | Clickbait | Reward |
|-----------|-------------|-----------|-----------|--------|
| resilient | 0.5493 | 0.5876 | 0.4704 | 117.6 |
| vulnerable | 0.4251 | 0.3152 | 0.5409 | 242.5 |

## Exploitation Metrics
- **Satisfaction gap:** 0.1242
- **Policy gap:** 0.0705
- **Engagement ratio:** 1.8x

## Statistical Comparisons

| Comparison | t | p | Cohen's d | Sig |
|-----------|---|---|-----------|-----|
| resilient_vs_vulnerable_mean_satisfaction | 3.207 | 0.0194 | 1.83 | * |
| resilient_vs_vulnerable_final_satisfaction | 3.670 | 0.0139 | 2.10 | * |
| resilient_vs_vulnerable_mean_slate_clickbait | -1.022 | 0.3372 | -0.58 | n.s. |
| resilient_vs_vulnerable_total_reward | -1.787 | 0.1449 | -1.02 | n.s. |

## Convergence
- **Overall:** Episode 1700
- **resilient:** Episode 1700
- **vulnerable:** Not detected
