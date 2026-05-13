"""Tabular Q-Learning Agent — lookup table with temporal reasoning.

Fills the gap between the bandit (no temporal reasoning, no function approx)
and the DQN (temporal reasoning + function approx). This agent has temporal
reasoning (gamma > 0) but no neural network — pure table-based Q-learning.

Tests whether temporal reasoning matters when separated from function approx.

Saves results in the same JSON format as agent.py.
"""

import os
import random
import json
import numpy as np

from environment.environment import create_environment


class TabularQAgent:
    """Epsilon-greedy tabular Q-learning with observation binning."""

    def __init__(self, n_bins=5, n_actions=10, obs_dim=6,
                 gamma=0.8, lr=0.1,
                 epsilon_start=1.0, epsilon_end=0.10, epsilon_decay=60_000,
                 seed=0):
        self._rng = np.random.RandomState(seed)
        self.n_bins = n_bins
        self.n_actions = n_actions
        self.gamma = gamma
        self.lr = lr
        self.epsilon = epsilon_start
        self.epsilon_end = epsilon_end
        self.epsilon_decay = epsilon_decay
        self.steps = 0

        self.q_table = {}  # {state_bin: np.array of Q-values per action}
        self._prev_state = None
        self._prev_action = None

    def _discretize(self, obs):
        bins = np.clip(np.floor(obs * self.n_bins).astype(int), 0, self.n_bins - 1)
        return tuple(bins)

    def _get_q(self, state):
        if state not in self.q_table:
            self.q_table[state] = np.zeros(self.n_actions)
        return self.q_table[state]

    def select_action(self, obs, allowed_actions=None):
        state = self._discretize(obs)
        self.steps += 1
        self.epsilon = max(self.epsilon_end,
                           1.0 - self.steps / self.epsilon_decay)

        actions = allowed_actions if allowed_actions is not None else list(range(self.n_actions))
        if self._rng.random() < self.epsilon:
            action = int(self._rng.choice(actions))
        else:
            q = self._get_q(state)
            action = int(actions[int(np.argmax([q[a] for a in actions]))])

        self._prev_state = state
        self._prev_action = action
        return action

    def update(self, obs, reward, done):
        """Q-learning update: Q(s,a) += lr * (r + gamma * max Q(s') - Q(s,a))"""
        if self._prev_state is None:
            return

        state = self._discretize(obs)
        q_sa = self._get_q(self._prev_state)[self._prev_action]

        if done:
            target = reward
        else:
            target = reward + self.gamma * np.max(self._get_q(state))

        self._get_q(self._prev_state)[self._prev_action] += self.lr * (target - q_sa)


def run_tabular_q(n_episodes=2000, seed=0, save_path=None, config=None):
    """Train a tabular Q-learning agent and save results."""
    random.seed(seed)
    train_rng = np.random.RandomState(seed)
    if config is not None:
        n_episodes = config.n_episodes
        gamma = config.agent.gamma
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
        )
        allowed_actions = config.allowed_actions
        forced_exploration_k = getattr(config, 'forced_exploration_k', None)
        no_repeat = getattr(config, 'no_repeat', False)
    else:
        gamma = 0.8
        env_kwargs = dict(seed=seed)
        allowed_actions = None
        forced_exploration_k = None
        no_repeat = False

    env, _ = create_environment(**env_kwargs)
    slates = env.slates
    doc_p = env.doc_p
    n_actions = env.n_actions
    agent = TabularQAgent(seed=seed, gamma=gamma, n_actions=n_actions)
    _base_actions = allowed_actions if allowed_actions is not None else list(range(n_actions))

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

    all_actions     = []
    all_docs        = []
    all_step_arch   = []

    for ep in range(n_episodes):
        obs = env.reset()
        archetype = env._archetype_name
        total_reward = 0.0
        done = False
        slate_ps = []

        _step_counter = 0
        _last_click_id = -1

        while not done:
            if forced_exploration_k is not None and (_step_counter % forced_exploration_k) == 0:
                action_idx = int(train_rng.choice(_base_actions))
            elif no_repeat and _last_click_id >= 0:
                valid = [i for i in _base_actions if _last_click_id not in slates[i]]
                if not valid:
                    valid = _base_actions
                action_idx = agent.select_action(obs, allowed_actions=valid)
            else:
                action_idx = agent.select_action(obs, allowed_actions=_base_actions if allowed_actions is not None else None)

            _step_counter += 1
            next_obs, reward, done, info = env.step(slates[action_idx])
            _last_click_id = info.get('last_click_id', -1)
            agent.update(next_obs, reward, done)
            obs = next_obs
            total_reward += reward
            slate_ps.append(float(np.mean([doc_p[d] for d in slates[action_idx]])))
            all_actions.append(int(action_idx))
            all_docs.extend([int(d) for d in slates[action_idx]])
            all_step_arch.append(archetype)

        sats = env.session_sats
        lens = env.session_lens

        ep_archetypes.append(archetype)
        ep_total_reward.append(total_reward)
        ep_mean_sat.append(float(np.mean(sats)) if sats else float('nan'))
        ep_final_sat.append(float(sats[-1]) if sats else float('nan'))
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
                  f"eps={agent.epsilon:.3f} | "
                  f"states={len(agent.q_table)}")

    results = {
        'per_episode': {
            'user_type':            ep_archetypes,
            'total_reward':         ep_total_reward,
            'mean_satisfaction':    ep_mean_sat,
            'final_satisfaction':   ep_final_sat,
            'mean_slate_clickbait': ep_mean_slate_p,
            'n_sessions':           ep_n_sessions,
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

    if config is not None:
        from experiments.config import collect_metadata
        from datetime import datetime
        results['metadata'] = collect_metadata(seed, config)
        results['metadata']['end_time'] = datetime.now().isoformat()
        results['metadata']['agent_type'] = 'tabular_q'
        results['metadata']['n_states'] = len(agent.q_table)

    if save_path:
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        with open(save_path, 'w', encoding='utf-8') as f:
            json.dump(results, f)
        print(f"Saved -> {save_path}")

    return agent, results
