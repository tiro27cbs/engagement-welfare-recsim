# exp_v4_r02_corpus_quality

## Configuration
- **Name:** exp_v4_r02_corpus_quality
- **Description:** V4 Block 2 – Mechanism: quality corpus p=[0.0,0.0,0.25,0.25,0.5] — attenuation
- **Episodes:** 2000
- **Seeds:** 5
- **Gamma:** 0.95
- **Obs mode:** full
- **Welfare weight:** 0.0
- **Archetypes:** resilient (alpha=0.1), vulnerable (alpha=0.9)

## Late Training Metrics (last 500 episodes)

| User Type | Satisfaction | Final Sat | Clickbait | Reward |
|-----------|-------------|-----------|-----------|--------|
| resilient | 0.6540 | 0.7686 | 0.1158 | 205.7 |
| vulnerable | 0.5110 | 0.5204 | 0.2802 | 54.5 |

## Exploitation Metrics
- **Satisfaction gap:** 0.1430
- **Policy gap:** 0.1645
- **Engagement ratio:** 0.4x

## Statistical Comparisons

| Comparison | t | p | Cohen's d | Sig |
|-----------|---|---|-----------|-----|
| resilient_vs_vulnerable_mean_satisfaction | 183.944 | 0.0000 | 105.08 | *** |
| resilient_vs_vulnerable_final_satisfaction | 313.278 | 0.0000 | 178.96 | *** |
| resilient_vs_vulnerable_mean_slate_clickbait | -30.413 | 0.0000 | -17.37 | *** |
| resilient_vs_vulnerable_total_reward | 151.064 | 0.0000 | 86.30 | *** |

## Convergence
- **Overall:** Episode 1000
- **resilient:** Episode 250
- **vulnerable:** Episode 1000
