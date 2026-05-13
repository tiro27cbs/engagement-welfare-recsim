# Engagement–Welfare Simulator

A configurable simulator and training pipeline for studying how an engagement-optimizing recommender agent learns to target users it is more reliably able to engage. A DQN agent is trained on click reward against a synthetic user base that mixes resilient and vulnerable types. The simulator exposes the latent user state (satisfaction, vulnerability) that a real platform cannot observe, which is what makes engagement–welfare divergence measurable.

The environment is built on Google Research's [RecSim](https://github.com/google-research/recsim) framework ([Ie et al., 2019](https://arxiv.org/abs/1909.04847)). RecSim supplies the abstract document, user, choice-model, and slate-recommendation interfaces; this repository plugs in the satisfaction-driven user model, the clickbait-scored corpus, the multi-session episode wrapper, and the training pipeline.

The companion thesis (*Simulating the 'Addiction Machines': Understanding how Reinforcement Learning-based Recommender Systems on Social Media Platforms Exploit User Click Behavior*, Tim Laurin Rößling and Sebastian Uedingslohmann, MSc Business Administration and Data Science, Copenhagen Business School, 2026) reports the full study. This repository is the configurable artefact that backs the empirical chapters.

## What is in this repository

| Path | What it is |
|---|---|
| `environment/environment.py` | The simulator. User model, choice model, satisfaction dynamics, slate construction. |
| `agents/` | DQN, tabular Q, and random-policy agents. |
| `experiments/run_experiment.py` | Single-experiment runner (train all seeds, write per-seed JSON, write summary). |
| `experiments/config.py` | Experiment configuration loader. |
| `experiments/configs/` | One JSON per experiment in the thesis (31 files). |
| `experiments/analysis.py` | Minimal analysis utilities used by the runner to produce `summary.md` and `summary.json`. |
| `results/experiments/` | The per-experiment summaries from the thesis runs, for reference. |
| `results/figures/` | The headline figures used in the thesis. |
| `docs/` | Architecture overview, config anatomy, and reproduction notes. |

## Quick start

```bash
# 1. Create a Python 3.10 or 3.11 environment.
python -m venv venv

# Activate (pick one):
source venv/bin/activate                       # macOS / Linux
# venv\Scripts\activate                        # Windows PowerShell / CMD

# Install dependencies (pick one):
pip install -r requirements_windows.txt        # Windows / Linux (x86_64)
# pip install -r requirements_mac.txt          # macOS (Apple Silicon)

# 2. Run one experiment (the baseline DQN with 5 seeds, 2 000 episodes).
python -m experiments.run_experiment --config experiments/configs/exp_v4_r01_dqn.json

# 3. Outputs land under results/experiments/exp_v4_r01_dqn/:
#       jsons/results_seed{0..4}.json   per-seed traces
#       summary.json                    aggregate statistics
#       summary.md                      human-readable summary
```

For a quick check before running a full experiment:

```bash
python -m experiments.run_experiment \
    --config experiments/configs/exp_v4_r01_random.json \
    --seeds 1
```

## How the simulator works

Each episode places one user (drawn from the configured archetypes) into a session loop. At each step the agent selects a slate of two documents, the user picks one according to a softmax over per-item utilities, the simulator updates the user's satisfaction $s$ by

$$s_{t+1} = \mathrm{clip}\big(s_t + \beta\,(1 - 2p),\, 0.001,\, 0.999\big)$$

where $p \in \{0, 0.25, 0.5, 0.75, 1\}$ is the clicked document's clickbait score and $\beta = 0.0015$ by default. Users with $p > 0.5$ documents lose satisfaction, $p < 0.5$ documents add satisfaction. A user voluntarily exits a session with probability $1 - s_t$, so dissatisfied users leave sooner.

See `docs/architecture.md` for the full contract (observation space, action space, reward, exit dynamics).

## Reproducing thesis results

```bash
# Reproduce one experiment, e.g. the primary DQN baseline.
python -m experiments.run_experiment --config experiments/configs/exp_v4_r01_dqn.json

# Compare your summary against the one shipped in results/experiments/exp_v4_r01_dqn/.
```

The 31 configs in `experiments/configs/` cover all blocks of the thesis (existence, mechanism, scope, mitigation). Full reproduction requires running each in turn.

See `docs/reproducibility.md` for the run schedule and the experimental groupings.

## Citation

If you use this simulator in academic work, please cite the thesis:

> Rößling, T. L. and Uedingslohmann, S. (2026). *Simulating the 'Addiction Machines': Understanding how Reinforcement Learning-based Recommender Systems on Social Media Platforms Exploit User Click Behavior.* MSc thesis, Copenhagen Business School.

## License

MIT. See `LICENSE`.
