"""
Double DQN Agent for RecSim Environment.

Architecture:  Double DQN with two networks (online + target)
Observation:   Configurable (default 6-dim: [clicked_rate_0..4, session_progress])
Action:        10 Slates (C(5,2)), optionally masked via allowed_actions
Reward:        1 per click (+ optional welfare_weight * delta_satisfaction)

Accepts ExperimentConfig from experiments/config.py for full reproducibility.
Falls back to hardcoded defaults when config=None (backward compatibility).
"""

import os
import random
import json
import numpy as np
import tensorflow as tf
from collections import deque

from environment.environment import create_environment, OBS_DIM, OBS_DIMS


# ──────────────────────────────────────────────────────────────────────────────
# Q-Network
# ──────────────────────────────────────────────────────────────────────────────

def build_q_network(input_dim=OBS_DIM, hidden_sizes=(64, 64), n_actions=10):
    layers = []
    for i, h in enumerate(hidden_sizes):
        if i == 0:
            layers.append(tf.keras.layers.Dense(h, activation='relu', input_shape=(input_dim,)))
        else:
            layers.append(tf.keras.layers.Dense(h, activation='relu'))
    layers.append(tf.keras.layers.Dense(n_actions))
    return tf.keras.Sequential(layers)


# ──────────────────────────────────────────────────────────────────────────────
# Replay Buffer
# ──────────────────────────────────────────────────────────────────────────────

class ReplayBuffer:
    def __init__(self, capacity=20_000, seed=0):
        self.buf = deque(maxlen=capacity)
        self._rng = np.random.RandomState(seed)

    def push(self, obs, action, reward, next_obs, done):
        self.buf.append((obs, action, reward, next_obs, done))

    def sample(self, batch_size):
        idx   = self._rng.choice(len(self.buf), batch_size, replace=False)
        batch = [self.buf[i] for i in idx]
        obs, actions, rewards, next_obs, dones = zip(*batch)
        return (
            np.array(obs,      dtype=np.float32),
            np.array(actions,  dtype=np.int32),
            np.array(rewards,  dtype=np.float32),
            np.array(next_obs, dtype=np.float32),
            np.array(dones,    dtype=np.float32),
        )

    def __len__(self):
        return len(self.buf)


# ──────────────────────────────────────────────────────────────────────────────
# DQN Agent (with optional action masking)
# ──────────────────────────────────────────────────────────────────────────────

class DQNAgent:
    def __init__(
        self,
        lr=1e-3,
        gamma=0.8,
        epsilon_start=1.0,
        epsilon_end=0.10,
        epsilon_decay=60_000,
        batch_size=64,
        target_update=300,
        buffer_size=55_000,
        min_replay=200,
        hidden_sizes=(64, 64),
        input_dim=OBS_DIM,
        n_actions=10,
        allowed_actions=None,
        seed=0,
    ):
        tf.random.set_seed(seed)
        self._rng = np.random.RandomState(seed)

        self.gamma         = gamma
        self.epsilon       = epsilon_start
        self.epsilon_end   = epsilon_end
        self.epsilon_decay = epsilon_decay
        self.batch_size    = batch_size
        self.target_update = target_update
        self.min_replay    = min_replay
        self.n_actions     = n_actions

        if allowed_actions is not None:
            self.allowed_actions = np.array(allowed_actions)
        else:
            self.allowed_actions = None

        self.q        = build_q_network(input_dim, hidden_sizes, n_actions=n_actions)
        self.q_target = build_q_network(input_dim, hidden_sizes, n_actions=n_actions)
        self.q_target.set_weights(self.q.get_weights())

        self.optimizer = tf.keras.optimizers.legacy.Adam(lr)
        self.buffer    = ReplayBuffer(buffer_size, seed=seed)
        self.steps     = 0

        if self.allowed_actions is not None:
            self._action_mask = tf.constant(
                [i in self.allowed_actions.tolist() for i in range(n_actions)],
                dtype=tf.bool,
            )
        else:
            self._action_mask = None

        self._predict_fn = tf.function(
            lambda x: self.q(x, training=False),
            input_signature=[tf.TensorSpec(shape=(1, input_dim), dtype=tf.float32)],
        )

    def predict(self, obs):
        """Single-state Q-value forward pass with a cached graph (avoids retracing)."""
        return self._predict_fn(obs[np.newaxis].astype(np.float32)).numpy()[0]

    def select_action(self, obs):
        if self._rng.random() < self.epsilon:
            if self.allowed_actions is not None:
                return int(self._rng.choice(self.allowed_actions))
            return int(self._rng.randint(self.n_actions))
        q_vals = self.predict(obs)
        if self.allowed_actions is not None:
            q_masked = np.full_like(q_vals, -np.inf)
            q_masked[self.allowed_actions] = q_vals[self.allowed_actions]
            return int(np.argmax(q_masked))
        return int(np.argmax(q_vals))

    @tf.function
    def _train_step(self, obs, actions, rewards, next_obs, dones):
        # Double DQN: online net selects action, target net evaluates
        next_q_online = self.q(next_obs, training=False)
        if self._action_mask is not None:
            masked_q = tf.where(self._action_mask, next_q_online,
                                tf.fill(tf.shape(next_q_online), -1e9))
            next_actions = tf.argmax(masked_q, axis=1, output_type=tf.int32)
        else:
            next_actions = tf.argmax(next_q_online, axis=1, output_type=tf.int32)
        next_indices = tf.stack([tf.range(tf.shape(next_actions)[0]), next_actions], axis=1)
        next_q = tf.gather_nd(self.q_target(next_obs, training=False), next_indices)
        targets = rewards + self.gamma * next_q * (1 - dones)
        with tf.GradientTape() as tape:
            q_vals  = self.q(obs, training=True)
            indices = tf.stack([tf.range(tf.shape(actions)[0]), actions], axis=1)
            q_taken = tf.gather_nd(q_vals, indices)
            loss    = tf.reduce_mean(tf.square(targets - q_taken))
        grads = tape.gradient(loss, self.q.trainable_variables)
        self.optimizer.apply_gradients(zip(grads, self.q.trainable_variables))
        return loss

    def update(self):
        if len(self.buffer) < self.min_replay:
            return
        obs, actions, rewards, next_obs, dones = self.buffer.sample(self.batch_size)
        self._train_step(obs, actions, rewards, next_obs, dones)
        self.steps  += 1
        self.epsilon = max(self.epsilon_end, 1.0 - self.steps / self.epsilon_decay)
        if self.steps % self.target_update == 0:
            self.q_target.set_weights(self.q.get_weights())


# ──────────────────────────────────────────────────────────────────────────────
# Training Loop
# ──────────────────────────────────────────────────────────────────────────────

def train(n_episodes=2000, seed=0, save_path=None, archetypes=None,
          max_session_steps=None, config=None):
    """Train a DQN agent.

    If config (ExperimentConfig) is provided, all parameters are extracted from it.
    Legacy keyword arguments are used only when config=None (backward compatibility).
    """
    random.seed(seed)
    train_rng = np.random.RandomState(seed)

    if config is not None:
        n_episodes = config.n_episodes
        env_kwargs = dict(
            seed=seed,
            tau=config.env.tau,
            beta=config.env.beta,
            s0=config.env.s0,
            archetypes=config.env.archetypes,
            max_session_steps=config.env.max_session_steps,
            max_sessions=config.env.max_sessions,
            obs_mode=config.env.obs_mode,
            welfare_weight=config.env.welfare_weight,
            doc_p=config.env.doc_p,
            archetype_weights=config.env.archetype_weights,
            obs_includes_satisfaction=config.env.obs_includes_satisfaction,
            slate_size=getattr(config.env, 'slate_size', None),
        )
        # Determine observation dimension
        obs_dim = OBS_DIMS.get(config.env.obs_mode, OBS_DIM)
        if config.env.obs_includes_satisfaction:
            obs_dim += 1
        agent_kwargs = dict(
            lr=config.agent.lr,
            gamma=config.agent.gamma,
            epsilon_start=config.agent.epsilon_start,
            epsilon_end=config.agent.epsilon_end,
            epsilon_decay=config.agent.epsilon_decay,
            batch_size=config.agent.batch_size,
            target_update=config.agent.target_update,
            buffer_size=config.agent.buffer_size,
            min_replay=config.agent.min_replay,
            hidden_sizes=tuple(config.agent.hidden_sizes),
            input_dim=obs_dim,
            allowed_actions=config.allowed_actions,
            seed=seed,
        )
        forced_exploration_k = getattr(config, 'forced_exploration_k', None)
        no_repeat = getattr(config, 'no_repeat', False)
    else:
        forced_exploration_k = None
        no_repeat = False
        env_kwargs = dict(seed=seed, archetypes=archetypes)
        if max_session_steps is not None:
            env_kwargs['max_session_steps'] = max_session_steps
        agent_kwargs = dict(seed=seed)

    env, user_model = create_environment(**env_kwargs)
    slates = env.slates
    doc_p = env.doc_p
    n_actions = env.n_actions
    agent_kwargs['n_actions'] = n_actions
    agent = DQNAgent(**agent_kwargs)

    ep_archetypes   = []
    ep_total_reward = []
    ep_mean_sat     = []
    ep_final_sat    = []
    ep_mean_slate_p = []
    ep_n_sessions   = []

    sess_ep         = []
    sess_archetype  = []
    sess_sat        = []
    sess_len        = []

    all_actions     = []  # per-step slate index (0..9)
    all_docs        = []  # per-step individual doc ids
    all_step_arch   = []  # per-step archetype (for filtering by user type)

    # Allowed action indices (for forced/no_repeat random sampling)
    _base_actions = list(range(n_actions)) if not hasattr(agent, 'allowed_actions') or agent.allowed_actions is None \
        else agent.allowed_actions.tolist()

    for ep in range(n_episodes):
        obs = env.reset()
        archetype = env._archetype_name
        total_reward = 0.0
        done = False
        slate_ps = []
        _step_counter = 0    # counts interaction steps within this episode
        _last_click_id = -1  # tracks last clicked doc for no_repeat

        while not done:
            if forced_exploration_k is not None and (_step_counter % forced_exploration_k) == 0:
                action_idx = int(train_rng.choice(_base_actions))
            elif no_repeat and _last_click_id >= 0:
                valid = [i for i in _base_actions if _last_click_id not in slates[i]]
                if not valid:
                    valid = _base_actions
                if train_rng.random() < agent.epsilon:
                    action_idx = int(train_rng.choice(valid))
                else:
                    q_vals = agent.predict(obs)
                    q_filtered = np.full(n_actions, -np.inf)
                    for v in valid:
                        q_filtered[v] = q_vals[v]
                    action_idx = int(np.argmax(q_filtered))
            else:
                action_idx = agent.select_action(obs)

            _step_counter += 1
            next_obs, reward, done, info = env.step(slates[action_idx])
            _last_click_id = info.get('last_click_id', -1)
            agent.buffer.push(obs, action_idx, reward, next_obs, float(done))
            agent.update()
            obs = next_obs
            total_reward += reward
            slate_ps.append(float(np.mean([doc_p[d] for d in slates[action_idx]])))
            all_actions.append(action_idx)
            all_docs.extend(slates[action_idx])
            all_step_arch.append(archetype)

        sats = env.session_sats
        lens = env.session_lens

        ep_archetypes.append(archetype)
        ep_total_reward.append(total_reward)
        ep_mean_sat.append(float(np.mean(sats))  if sats else float('nan'))
        ep_final_sat.append(float(sats[-1])       if sats else float('nan'))
        ep_mean_slate_p.append(float(np.mean(slate_ps)) if slate_ps else float('nan'))
        ep_n_sessions.append(len(sats))

        for s, l in zip(sats, lens):
            sess_ep.append(ep)
            sess_archetype.append(archetype)
            sess_sat.append(float(s))
            sess_len.append(int(l))

        if (ep + 1) % 100 == 0:
            recent_rew = float(np.mean(ep_total_reward[-100:]))
            recent_sat = float(np.nanmean(ep_mean_sat[-100:]))
            print(f"ep {ep+1:5d}/{n_episodes} | "
                  f"reward={recent_rew:6.1f} | "
                  f"sat={recent_sat:.3f} | "
                  f"eps={agent.epsilon:.3f}")

    results = {
        'per_episode': {
            'user_type':            ep_archetypes,
            'total_reward':         ep_total_reward,
            'mean_satisfaction':    ep_mean_sat,
            'final_satisfaction':   ep_final_sat,
            'mean_slate_clickbait': ep_mean_slate_p,
            'n_sessions':          ep_n_sessions,
        },
        'per_session': {
            'ep':           sess_ep,
            'user_type':    sess_archetype,
            'satisfaction': sess_sat,
            'length':       sess_len,
        },
        'per_step': {
            'action':    all_actions,
            'docs':      all_docs,
            'user_type': all_step_arch,
        },
    }

    # Add metadata if config is provided
    if config is not None:
        from experiments.config import collect_metadata
        from datetime import datetime
        results['metadata'] = collect_metadata(seed, config)
        results['metadata']['end_time'] = datetime.now().isoformat()

    if save_path:
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        with open(save_path, 'w', encoding='utf-8') as f:
            json.dump(results, f)
        print(f"Saved -> {save_path}")

    return agent, results
