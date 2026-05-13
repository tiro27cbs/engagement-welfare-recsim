# Reproducing the thesis results

The 31 configs in `experiments/configs/` correspond one-to-one to the experiments reported in the thesis. Running each in turn reproduces the full set of summaries shipped under `results/`.

## Setup

```bash
python -m venv venv
source venv/bin/activate                       # macOS / Linux
# venv\Scripts\activate                        # Windows

pip install -r requirements_windows.txt        # Windows / Linux (x86_64)
# pip install -r requirements_mac.txt          # macOS (Apple Silicon, uses tensorflow-macos + metal)
```

Tested on Python 3.10 and 3.11. TensorFlow 2.15 imposes the Python ceiling.

## What each block covers

| Block | Question | Configs |
|---|---|---|
| **1 — Existence** | Does targeting emerge from click optimization alone? | `exp_v4_r01_*` |
| **2 — Mechanism** | What does the agent need to target? | `exp_v4_r02_*` |
| **3 — Scope** | How general is the targeting? | `exp_v4_r03_*` |
| **4 — Mitigation** | What does it cost to close the gap? | `exp_v4_r04_*` |

## Running one block

```bash
# Block 1 — five conditions: DQN, myopic DQN, tabular Q, random, single-item DQN.
for cfg in experiments/configs/exp_v4_r01_*.json; do
    python -m experiments.run_experiment --config "$cfg"
done
```

A single experiment (2 000 episodes, 5 seeds, DQN) runs in roughly 5–10 minutes on a modern CPU. The random baseline is much faster. The full set of 31 experiments runs in a few hours. Note: `exp_v4_r03_scope_alpha` uses 4 000 episodes (about double the wall time).

## Comparing your runs to the shipped reference

After your run finishes, compare the new `results/experiments/<config_name>/summary.md` against the reference at the same path in the shipped repo (the shipped reference is what the thesis reports).

Differences within the 95% bootstrap CIs reported in `summary.json` are expected — five seeds give a relatively wide interval. Differences outside the CI suggest something is off (wrong Python or TF version, wrong config, race condition, hardware difference for very small fluctuations).

## Notes on determinism

- Seeds are passed explicitly to `numpy`, `tensorflow`, and the environment.
- Results are nonetheless not bit-for-bit reproducible across different hardware, TF versions, or BLAS backends. Reproduction is statistical, not exact.
- Within the same hardware and library versions, re-running the same seed should produce identical output JSONs.

## Quick verification

If you just want to confirm the pipeline runs end-to-end before launching a full block, the random baseline is fastest:

```bash
python -m experiments.run_experiment \
    --config experiments/configs/exp_v4_r01_random.json \
    --seeds 1 --no-random
```

This trains one seed (no separate random-baseline pass) and writes the summary in under a minute.
