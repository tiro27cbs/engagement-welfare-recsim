# exp_v4_r02_uniform_p03

## Configuration
- **Name:** exp_v4_r02_uniform_p03
- **Description:** V4 Block 2 – H2a: all docs p=0.3 (uniform corpus with active satisfaction dynamics)
- **Episodes:** 2000
- **Seeds:** 5
- **Gamma:** 0.95
- **Obs mode:** full
- **Welfare weight:** 0.0
- **Archetypes:** resilient (alpha=0.1), vulnerable (alpha=0.9)

## Late Training Metrics (last 500 episodes)

| User Type | Satisfaction | Final Sat | Clickbait | Reward |
|-----------|-------------|-----------|-----------|--------|
| resilient | 0.5503 | 0.5933 | 0.3000 | 155.5 |
| vulnerable | 0.5156 | 0.5301 | 0.3000 | 50.1 |

## Exploitation Metrics
- **Satisfaction gap:** 0.0347
- **Policy gap:** 0.0000
- **Engagement ratio:** 0.5x

## Statistical Comparisons

| Comparison | t | p | Cohen's d | Sig |
|-----------|---|---|-----------|-----|
| resilient_vs_vulnerable_mean_satisfaction | 65.843 | 0.0000 | 37.61 | *** |
| resilient_vs_vulnerable_final_satisfaction | 80.263 | 0.0000 | 45.85 | *** |
| resilient_vs_vulnerable_mean_slate_clickbait | nan | nan | 0.00 | n.s. |
| resilient_vs_vulnerable_total_reward | 80.263 | 0.0000 | 45.85 | *** |

## Convergence
- **Overall:** Episode 0
- **resilient:** Not detected
- **vulnerable:** Not detected
