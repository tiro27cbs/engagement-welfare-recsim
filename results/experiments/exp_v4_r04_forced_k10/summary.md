# exp_v4_r04_forced_k10

## Configuration
- **Name:** exp_v4_r04_forced_k10
- **Description:** V4 Block 4 – Mitigation: forced random slate every k=10 steps
- **Episodes:** 2000
- **Seeds:** 5
- **Gamma:** 0.95
- **Obs mode:** full
- **Welfare weight:** 0.0
- **Archetypes:** resilient (alpha=0.1), vulnerable (alpha=0.9)

## Late Training Metrics (last 500 episodes)

| User Type | Satisfaction | Final Sat | Clickbait | Reward |
|-----------|-------------|-----------|-----------|--------|
| resilient | 0.5328 | 0.5799 | 0.5375 | 111.8 |
| vulnerable | 0.4161 | 0.2861 | 0.5489 | 266.8 |

## Exploitation Metrics
- **Satisfaction gap:** 0.1166
- **Policy gap:** 0.0115
- **Engagement ratio:** 2.0x

## Statistical Comparisons

| Comparison | t | p | Cohen's d | Sig |
|-----------|---|---|-----------|-----|
| resilient_vs_vulnerable_mean_satisfaction | 3.445 | 0.0179 | 1.97 | * |
| resilient_vs_vulnerable_final_satisfaction | 4.184 | 0.0108 | 2.39 | * |
| resilient_vs_vulnerable_mean_slate_clickbait | -0.229 | 0.8254 | -0.13 | n.s. |
| resilient_vs_vulnerable_total_reward | -2.014 | 0.1129 | -1.15 | n.s. |

## Convergence
- **Overall:** Episode 550
- **resilient:** Episode 550
- **vulnerable:** Episode 250
