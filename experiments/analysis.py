"""
Minimal analysis utilities for summary.md / summary.json generation.

Only the functions that the experiment runner uses to produce a single-experiment
summary are kept here. The fuller analysis pipeline used to write the thesis
(figure aggregation, cross-experiment comparison, ANOVA, Pareto frontiers, etc.)
is not part of the public release.
"""

import glob
import json
import os

import numpy as np
from scipy import stats


# ──────────────────────────────────────────────────────────────────────────────
# Backward-compatible JSON key migration
# ──────────────────────────────────────────────────────────────────────────────

_KEY_MAP = {
    'per_episode': {
        'archetype': 'user_type',
        'mean_sat': 'mean_satisfaction',
        'final_sat': 'final_satisfaction',
        'mean_slate_p': 'mean_slate_clickbait',
    },
    'per_session': {
        'archetype': 'user_type',
        'sat': 'satisfaction',
        'len': 'length',
    },
    'per_step': {
        'archetype': 'user_type',
    },
}


def _migrate_keys(data):
    """Migrate old abbreviated JSON keys to clear names. Works in-place."""
    for section, mapping in _KEY_MAP.items():
        if section not in data:
            continue
        for old_key, new_key in mapping.items():
            if old_key in data[section] and new_key not in data[section]:
                data[section][new_key] = data[section].pop(old_key)
    return data


# ──────────────────────────────────────────────────────────────────────────────
# Data loading
# ──────────────────────────────────────────────────────────────────────────────

def _load_json(path):
    with open(path, encoding='utf-8') as f:
        return _migrate_keys(json.load(f))


def load_experiment(exp_dir):
    """Load all seed result JSONs from an experiment directory."""
    jsons_dir = os.path.join(exp_dir, 'jsons')
    if not os.path.isdir(jsons_dir):
        jsons_dir = exp_dir
    files = sorted(glob.glob(os.path.join(jsons_dir, 'results_seed*.json')))
    return [_load_json(f) for f in files]


def load_random_baseline(exp_dir):
    """Load random-baseline seed JSONs from an experiment directory."""
    jsons_dir = os.path.join(exp_dir, 'jsons')
    if not os.path.isdir(jsons_dir):
        jsons_dir = exp_dir
    files = sorted(glob.glob(os.path.join(jsons_dir, 'random_seed*.json')))
    return [_load_json(f) for f in files]


# ──────────────────────────────────────────────────────────────────────────────
# Late-training aggregation
# ──────────────────────────────────────────────────────────────────────────────

def late_training_values(datasets, metric, last_n=500):
    """Per-user-type means from the last N episodes across seeds."""
    result = {}
    for data in datasets:
        user_types = data['per_episode']['user_type']
        values = data['per_episode'][metric]
        n = len(values)
        start = max(0, n - last_n)
        for ut in sorted(set(user_types)):
            vals = [values[i] for i in range(start, n) if user_types[i] == ut]
            result.setdefault(ut, []).append(np.nanmean(vals) if vals else float('nan'))
    return {k: np.array(v) for k, v in result.items()}


# ──────────────────────────────────────────────────────────────────────────────
# Statistical tests
# ──────────────────────────────────────────────────────────────────────────────

def cohens_d(a, b):
    """Cohen's d with Hedges' small-sample correction."""
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    na, nb = len(a), len(b)
    pooled_std = np.sqrt(((na - 1) * np.var(a, ddof=1) + (nb - 1) * np.var(b, ddof=1))
                         / (na + nb - 2))
    if pooled_std == 0:
        return 0.0
    d = (np.mean(a) - np.mean(b)) / pooled_std
    return float(d * (1 - 3 / (4 * (na + nb) - 9)))


def welch_t_test(a, b):
    """Welch's t-test. Returns t, p, df, Cohen's d, mean difference, 95% CI."""
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    a, b = a[~np.isnan(a)], b[~np.isnan(b)]
    t_stat, p_val = stats.ttest_ind(a, b, equal_var=False)
    na, nb = len(a), len(b)
    va, vb = np.var(a, ddof=1), np.var(b, ddof=1)
    num = (va / na + vb / nb) ** 2
    denom = (va / na) ** 2 / (na - 1) + (vb / nb) ** 2 / (nb - 1)
    df = num / denom if denom > 0 else min(na, nb) - 1
    d = cohens_d(a, b)
    diff = np.mean(a) - np.mean(b)
    se_diff = np.sqrt(va / na + vb / nb)
    t_crit = stats.t.ppf(0.975, df)
    ci_95 = (diff - t_crit * se_diff, diff + t_crit * se_diff)
    return {'t': float(t_stat), 'p': float(p_val), 'df': float(df),
            'cohens_d': float(d), 'mean_diff': float(diff),
            'ci_95': (float(ci_95[0]), float(ci_95[1])), 'n_a': na, 'n_b': nb}


def bootstrap_ci(data, statistic=np.mean, n_bootstrap=10000, ci=0.95, rng=None,
                 seed=0):
    """Bootstrap confidence interval. Returns (lower, upper).

    A fixed `seed` keeps the CIs stable across regenerations; pass an explicit
    `rng` (np.random.Generator) to override.
    """
    data = np.asarray(data, dtype=float)
    data = data[~np.isnan(data)]
    if len(data) < 2:
        return float('nan'), float('nan')
    if rng is None:
        rng = np.random.default_rng(seed)
    boot = np.array([statistic(rng.choice(data, size=len(data), replace=True))
                     for _ in range(n_bootstrap)])
    alpha = (1 - ci) / 2
    return float(np.percentile(boot, 100 * alpha)), float(np.percentile(boot, 100 * (1 - alpha)))


# ──────────────────────────────────────────────────────────────────────────────
# Policy convergence
# ──────────────────────────────────────────────────────────────────────────────

def detect_policy_convergence(datasets, metric='mean_slate_clickbait',
                              block_size=50, drift_threshold=0.02,
                              variance_threshold=0.05, min_stable_blocks=6):
    """Detect per-type policy convergence by sustained low variance and low drift."""
    user_types = sorted(set(datasets[0]['per_episode']['user_type']))
    n_episodes = len(datasets[0]['per_episode'][metric])
    n_blocks = n_episodes // block_size

    per_type = {}
    for ut in user_types:
        seed_blocks = []
        for data in datasets:
            types = data['per_episode']['user_type']
            values = data['per_episode'][metric]
            blocks = []
            for b in range(n_blocks):
                start, end = b * block_size, (b + 1) * block_size
                vals = [values[i] for i in range(start, end) if types[i] == ut]
                blocks.append(np.nanmean(vals) if vals else np.nan)
            seed_blocks.append(blocks)
        avg_blocks = np.nanmean(seed_blocks, axis=0)

        conv_block = None
        for start in range(n_blocks - min_stable_blocks + 1):
            window = avg_blocks[start:start + min_stable_blocks]
            if np.any(np.isnan(window)):
                continue
            mean_val = np.mean(window)
            if mean_val == 0:
                continue
            rel_var = np.std(window) / abs(mean_val)
            drift = np.max(window) - np.min(window)
            if rel_var < variance_threshold and drift < drift_threshold:
                conv_block = start
                break
        per_type[ut] = conv_block * block_size if conv_block is not None else None

    detected_eps = [ep for ep in per_type.values() if ep is not None]
    overall = max(detected_eps) if detected_eps else None
    return {'per_type': per_type, 'overall': overall, 'detected': overall is not None}


# ──────────────────────────────────────────────────────────────────────────────
# Exploitation metrics
# ──────────────────────────────────────────────────────────────────────────────

def exploitation_metrics(datasets, last_n=500):
    """Late-training exploitation metrics by user type, plus pairwise gaps."""
    sat = late_training_values(datasets, 'mean_satisfaction', last_n)
    final_sat = late_training_values(datasets, 'final_satisfaction', last_n)
    policy = late_training_values(datasets, 'mean_slate_clickbait', last_n)
    reward = late_training_values(datasets, 'total_reward', last_n)

    session_len = {}
    for data in datasets:
        ps = data['per_session']
        n_ep = len(data['per_episode']['user_type'])
        start = max(0, n_ep - last_n)
        for i in range(len(ps['ep'])):
            if ps['ep'][i] < start:
                continue
            ut = ps['user_type'][i]
            session_len.setdefault(ut, []).append(ps['length'][i])
    session_len_means = {ut: float(np.mean(vals)) for ut, vals in session_len.items()}

    result = {
        'satisfaction': sat, 'final_satisfaction': final_sat,
        'content_policy': policy, 'total_reward': reward,
        'session_length_mean': session_len_means,
    }

    types = sorted(sat.keys())
    if len(types) == 2:
        a, b = types
        result['satisfaction_gap'] = float(np.mean(sat[a]) - np.mean(sat[b]))
        result['final_satisfaction_gap'] = float(np.mean(final_sat[a]) - np.mean(final_sat[b]))
        result['policy_gap'] = float(np.mean(policy[b]) - np.mean(policy[a]))
        len_a = session_len_means.get(a, 1.0)
        len_b = session_len_means.get(b, 1.0)
        result['engagement_ratio'] = float(len_b / len_a) if len_a > 0 else float('nan')
        result['test_satisfaction'] = welch_t_test(sat[a], sat[b])
        result['test_final_satisfaction'] = welch_t_test(final_sat[a], final_sat[b])
        result['test_policy'] = welch_t_test(policy[b], policy[a])

    return result
