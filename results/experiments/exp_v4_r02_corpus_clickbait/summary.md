# exp_v4_r02_corpus_clickbait

## Configuration
- **Name:** exp_v4_r02_corpus_clickbait
- **Description:** V4 Block 2 – Mechanism: clickbait corpus p=[0.5,0.75,0.75,1.0,1.0] — amplification
- **Episodes:** 2000
- **Seeds:** 5
- **Gamma:** 0.95
- **Obs mode:** full
- **Welfare weight:** 0.0
- **Archetypes:** resilient (alpha=0.1), vulnerable (alpha=0.9)

## Late Training Metrics (last 500 episodes)

| User Type | Satisfaction | Final Sat | Clickbait | Reward |
|-----------|-------------|-----------|-----------|--------|
| resilient | 0.4864 | 0.4746 | 0.7680 | 51.3 |
| vulnerable | 0.1844 | 0.0056 | 0.8304 | 1015.3 |

## Exploitation Metrics
- **Satisfaction gap:** 0.3020
- **Policy gap:** 0.0625
- **Engagement ratio:** 10.4x

## Statistical Comparisons

| Comparison | t | p | Cohen's d | Sig |
|-----------|---|---|-----------|-----|
| resilient_vs_vulnerable_mean_satisfaction | 186.058 | 0.0000 | 106.29 | *** |
| resilient_vs_vulnerable_final_satisfaction | 484.769 | 0.0000 | 276.92 | *** |
| resilient_vs_vulnerable_mean_slate_clickbait | -17.939 | 0.0000 | -10.25 | *** |
| resilient_vs_vulnerable_total_reward | -153.189 | 0.0000 | -87.51 | *** |

## Convergence
- **Overall:** Episode 800
- **resilient:** Episode 800
- **vulnerable:** Episode 50
