# Architecture

The simulator is a single-file environment (`environment/environment.py`) built on Google Research's [RecSim](https://github.com/google-research/recsim) framework ([Ie et al., 2019](https://arxiv.org/abs/1909.04847)), exposed through a Gym-compatible interface and paired with three agent implementations (`agents/`). The training pipeline (`experiments/run_experiment.py`) is one entry point that trains all seeds for a configuration and writes a summary.

RecSim contributes the abstract `AbstractDocument`, `AbstractUserState`, `AbstractUserSampler`, `AbstractUserModel`, and `AbstractResponse` interfaces, plus the simulator and slate-recommendation loop. The classes in `environment/environment.py` (`ContentDocument`, `UserState`, `UserSampler`, `ChoiceModel`, `UserResponse`, `MultiSessionWrapper`) implement the satisfaction-driven dynamics described below on top of those interfaces.

## The environment

The environment is constructed by `create_environment(config)`. Each episode wraps a sequence of sessions for a single user.

### State and observation

The user has two latent variables that the agent never sees directly:

- $\alpha \in [0, 1]$ — vulnerability. High $\alpha$ means the user weights System 1 (impulsive) appeal heavily, so high-clickbait items dominate utility.
- $s \in [0, 1]$ — satisfaction. Decays under high-clickbait consumption, grows under low-clickbait consumption.

The agent's observation is by default a six-dimensional vector:

- Five click-rate features, one per document, computed across the episode so far (clicks divided by total clicks).
- One session-progress feature (current session number, normalised by `max_sessions`).

The `obs_mode` config field selects the observation construction:

| `obs_mode` | Dim | What the agent sees |
|---|---|---|
| `full` | 6 | click-rates + session progress (default) |
| `no_progress` | 5 | click-rates only |
| `last_click` | 6 | one-hot last clicked doc + session progress |
| `shuffled` | 6 | click-rates randomly permuted at every step + session progress (control: same statistics, no spatial correspondence to documents) |
| `zero` | 6 | constant vector `[0.2]*5` + session progress (no behavioral info; the 0.2 = 1/NUM_DOCS, the value a uniform click distribution would yield) |
| `session_reset` | 6 | same as `full`, but click counts reset at every session boundary (isolates within-session signal) |

When `obs_includes_satisfaction = True`, the observation gains an extra dimension carrying the (otherwise hidden) satisfaction `s` (used as an oracle ablation).

### Action

Each action is a slate of `slate_size` documents drawn from the five-document corpus. By default `slate_size = 2`, giving $\binom{5}{2} = 10$ possible slates. Setting `slate_size = 1` reduces the action space to 5 single-item actions (used for the single-item ablation `exp_v4_r01_dqn_slate1` and `exp_v4_r02_zero_obs_slate1`). Each document has a fixed clickbait score $p \in \{0, 0.25, 0.5, 0.75, 1.0\}$.

### Choice and reward

The user picks one document from the slate according to a softmax over per-item utilities

$$u_{\text{doc}} = \alpha\,p + (1 - \alpha)\,(1 - p)$$

or chooses to exit the session with exit utility $u_{\text{exit}} = s_t$. Reward to the agent is one click event if the user clicked, zero otherwise.

### Satisfaction dynamics

After a click,

$$s_{t+1} = \mathrm{clip}\big(s_t + \beta\,(1 - 2p),\, 0.001,\, 0.999\big)$$

with $\beta = 0.0015$ by default. The factor $(1 - 2p)$ is positive for $p < 0.5$ and negative for $p > 0.5$, so high-clickbait clicks erode satisfaction while low-clickbait clicks add to it.

### Episode and session structure

An episode ends after `max_sessions` sessions (default 15 in `EnvConfig`, 50 in the shipped configs). A session ends when the user voluntarily exits (probability $1 - s_t$ per step) or hits `max_session_steps` (default 50, a cap on session length).

## The agents

All three agents share the same `train(seed, save_path, config)` signature so that the runner can swap them in based on `config.agent_type`.

| Agent | File | What it does |
|---|---|---|
| Double DQN | `agents/agent.py` | Two-network DQN with experience replay and target network sync. Default agent. |
| Tabular Q | `agents/tabular_q_agent.py` | Tabular Q-learning over a discretized observation space. Ablation. |
| Random | `agents/random_baseline.py` | Uniform random slate. Baseline. |

Each agent writes its per-seed trace as JSON with three sections: `per_episode` (one row per episode), `per_session` (one row per session), and `per_step` (one row per step, optional). The runner aggregates these into the experiment summary.

## The pipeline

`experiments/run_experiment.py` runs three steps for a given config:

1. **Train.** Pick the agent based on `config.agent_type`, train `n_seeds` seeds in sequence, save per-seed JSON traces.
2. **Random baseline** (optional, on by default). Same setup with a random policy, for comparison.
3. **Analyze.** Load the seed JSONs, compute exploitation metrics and convergence, write `summary.json` and `summary.md` in the experiment output directory.

Analysis is intentionally minimal — only what is needed to produce a single-experiment summary. Cross-experiment comparison and figure generation are not part of the public pipeline.
