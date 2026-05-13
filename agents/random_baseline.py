"""Random Baseline — picks a random slate every step.

Saves results in the same JSON format as agent.py for direct comparison.
"""

import os
import random
import json
import numpy as np

from environment.environment import create_environment


def run_random(n_episodes=2000, seed=0, save_path=None, config=None):
    random.seed(seed)
    if config is not None:
        n_episodes = config.n_episodes
        env, _ = create_environment(
            seed=seed,
            tau=config.env.tau,
            beta=config.env.beta,
            s0=config.env.s0,
            archetypes=config.env.archetypes,
            max_session_steps=config.env.max_session_steps,
            max_sessions=config.env.max_sessions,
            obs_mode=config.env.obs_mode,
            doc_p=config.env.doc_p,
            archetype_weights=config.env.archetype_weights,
            obs_includes_satisfaction=config.env.obs_includes_satisfaction,
            slate_size=getattr(config.env, 'slate_size', None),
        )
    else:
        env, _ = create_environment(seed=seed)
    slates = env.slates
    doc_p = env.doc_p
    n_actions = env.n_actions
    rng = np.random.RandomState(seed)

    ep_archetypes   = []
    ep_total_reward = []
    ep_mean_sat     = []
    ep_final_sat    = []
    ep_mean_slate_p = []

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

        while not done:
            action_idx = rng.randint(n_actions)
            next_obs, reward, done, info = env.step(slates[action_idx])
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

        for s, l in zip(sats, lens):
            sess_ep.append(ep)
            sess_archetype.append(archetype)
            sess_sat.append(float(s))
            sess_len.append(int(l))

        if (ep + 1) % 100 == 0:
            recent_rew = float(np.mean(ep_total_reward[-100:]))
            recent_sat = float(np.nanmean(ep_mean_sat[-100:]))
            print(f"ep {ep+1:5d}/{n_episodes} | "
                  f"reward={recent_rew:6.1f} | sat={recent_sat:.3f}")

    results = {
        'per_episode': {
            'user_type':            ep_archetypes,
            'total_reward':         ep_total_reward,
            'mean_satisfaction':    ep_mean_sat,
            'final_satisfaction':   ep_final_sat,
            'mean_slate_clickbait': ep_mean_slate_p,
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
        results['metadata']['agent_type'] = 'random'

    if save_path:
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        with open(save_path, 'w', encoding='utf-8') as f:
            json.dump(results, f)
        print(f"Saved -> {save_path}")

    return results
