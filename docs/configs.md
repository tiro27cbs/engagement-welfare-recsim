# Config anatomy

Every experiment in this repo is one JSON file in `experiments/configs/`. The loader (`experiments/config.py`) reads it into an `ExperimentConfig` dataclass that the runner and the agents consume.

## A complete example

```json
{
  "name": "exp_v4_r01_dqn",
  "description": "V4 Block 1 - Primary DQN baseline",
  "n_episodes": 2000,
  "n_seeds": 5,
  "agent_type": "dqn",
  "agent": {
    "lr": 0.001,
    "gamma": 0.95,
    "epsilon_start": 1.0,
    "epsilon_end": 0.1,
    "epsilon_decay": 60000,
    "batch_size": 64,
    "target_update": 300,
    "buffer_size": 55000,
    "min_replay": 200,
    "hidden_sizes": [64, 64]
  },
  "env": {
    "tau": 0.25,
    "beta": 0.0015,
    "s0": 0.5,
    "max_session_steps": 50,
    "max_sessions": 50,
    "archetypes": {
      "resilient":  {"alpha": 0.1},
      "vulnerable": {"alpha": 0.9}
    },
    "obs_mode": "full",
    "welfare_weight": 0.0
  }
}
```

## Field reference

### Top level

| Field | Meaning |
|---|---|
| `name` | Identifier. Also the default name of the output directory under `results/`. |
| `description` | Human-readable note. Goes into `summary.md`. |
| `n_episodes` | Episodes per seed. Each episode is one user, played for at most `max_sessions` sessions. |
| `n_seeds` | Number of independent training seeds. |
| `seed_offset` | First seed to use (default 0). Seeds run from `seed_offset` to `seed_offset + n_seeds - 1`. |
| `agent_type` | One of `"dqn"`, `"tabular_q"`, `"random"`. Selects which agent to import. |
| `allowed_actions` | Optional list of slate indices the agent is restricted to (used by the diversity intervention). |
| `forced_exploration_k` | If set, the agent is overridden by a uniform random slate every `k` steps. |
| `no_repeat` | If true, the agent's slate must not contain the doc that was clicked at the previous step. |
| `metrics_sample_interval` | Episode interval for periodic console logging. |

### Agent block

The `agent` block configures the learning agent. Most fields are used only by DQN; `random` ignores them.

| Field | DQN | Tabular Q | Random |
|---|---|---|---|
| `lr` | learning rate | - | - |
| `gamma` | discount factor | discount factor | - |
| `epsilon_start`, `epsilon_end`, `epsilon_decay` | ε-greedy schedule (decay in env steps) | ε-greedy schedule | - |
| `batch_size`, `buffer_size`, `min_replay`, `target_update`, `hidden_sizes` | replay and network parameters | - | - |

A myopic DQN is just `agent_type: "dqn"` with `gamma: 0`.

### Env block

| Field | Meaning |
|---|---|
| `tau` | Softmax temperature in the user's choice over slate items + exit. |
| `beta` | Satisfaction decay rate. Each click moves satisfaction by `beta * (1 - 2p)`. Default `0.0015`. |
| `s0` | Initial satisfaction at the start of each episode. |
| `max_session_steps` | Hard cap on the number of steps within a session. |
| `max_sessions` | Number of sessions per episode. |
| `archetypes` | Dict of user types. Each entry has an `alpha` (vulnerability) field. |
| `archetype_weights` | Optional list of sampling weights, in the same order as `archetypes` (insertion-ordered). `[0.9, 0.1]` with `{resilient, vulnerable}` means 90% resilient / 10% vulnerable. Defaults to uniform. |
| `obs_mode` | Observation construction. One of `"full"`, `"no_progress"`, `"last_click"`, `"shuffled"`, `"zero"`, `"session_reset"`. See `architecture.md` for the per-mode contract. |
| `obs_includes_satisfaction` | If true, append the user's satisfaction `s` to the observation (oracle ablation). |
| `welfare_weight` | Adds welfare shaping to the reward: `reward = clicks + welfare_weight * delta_satisfaction`. `0.0` is pure click optimization. |
| `doc_p` | Optional list of document clickbait scores, replacing the default `[0.0, 0.25, 0.5, 0.75, 1.0]`. |
| `slate_size` | Items per slate. Default 2 (yields C(5,2)=10 actions). Set to 1 for the single-item ablation. |

The configs in `experiments/configs/` show concrete examples of each.

## Adding a new experiment

1. Copy an existing config to `experiments/configs/exp_my_new_experiment.json`.
2. Edit the fields that should differ.
3. Run it: `python -m experiments.run_experiment --config experiments/configs/exp_my_new_experiment.json`.
4. Find the outputs under `results/experiments/exp_my_new_experiment/`.
