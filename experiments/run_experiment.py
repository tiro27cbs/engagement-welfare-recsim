"""
Single-experiment runner.

Trains all seeds for one configuration and writes:
  - per-seed result JSONs in <output>/jsons/
  - aggregate statistics in <output>/summary.json
  - human-readable summary in <output>/summary.md

Usage:
    python -m experiments.run_experiment --config experiments/configs/exp_v4_r01_dqn.json
    python -m experiments.run_experiment --config <cfg> --seeds 1            # one seed
    python -m experiments.run_experiment --config <cfg> --analyze-only       # skip training
    python -m experiments.run_experiment --config <cfg> --no-analysis        # skip summary
    python -m experiments.run_experiment --config <cfg> --no-random          # skip random baseline
    python -m experiments.run_experiment --config <cfg> --random-only        # only random baseline
"""

import argparse
import json
import math
import os

from experiments.config import ExperimentConfig


def _sanitize_for_json(obj):
    """Replace NaN / Inf floats with None so the result is JSON-spec compliant.

    Welch's t-test on zero-variance arrays (e.g. the equal-clickbait control,
    where satisfaction never changes) returns NaN; emitting that as the
    Python-specific JSON token ``NaN`` breaks strict parsers and IDE linters.
    """
    if isinstance(obj, dict):
        return {k: _sanitize_for_json(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [_sanitize_for_json(v) for v in obj]
    if isinstance(obj, float) and not math.isfinite(obj):
        return None
    return obj


# ──────────────────────────────────────────────────────────────────────────────
# Training
# ──────────────────────────────────────────────────────────────────────────────

def run_training(config, output_dir, seeds=None, seed_index=None):
    """Train all seeds and save per-seed JSONs."""
    agent_type = getattr(config, 'agent_type', 'dqn')
    if agent_type == 'tabular_q':
        from agents.tabular_q_agent import run_tabular_q as train_fn
    elif agent_type == 'random':
        from agents.random_baseline import run_random as train_fn
    else:
        from agents.agent import train as train_fn

    jsons_dir = os.path.join(output_dir, 'jsons')
    os.makedirs(jsons_dir, exist_ok=True)

    if seed_index is not None:
        seed_range = [config.seed_offset + seed_index]
    else:
        n_seeds = seeds if seeds is not None else config.n_seeds
        seed_range = range(config.seed_offset, config.seed_offset + n_seeds)

    for seed in seed_range:
        save_path = os.path.join(jsons_dir, f'results_seed{seed}.json')
        if os.path.exists(save_path):
            print(f"Seed {seed} already exists, skipping. Delete to re-run.")
            continue
        print(f"\n{'='*60}\nTraining seed {seed} - {config.name}\n{'='*60}")
        train_fn(seed=seed, save_path=save_path, config=config)


def run_random_baseline(config, output_dir, seeds=None):
    """Run random-policy baseline for comparison."""
    from agents.random_baseline import run_random

    jsons_dir = os.path.join(output_dir, 'jsons')
    os.makedirs(jsons_dir, exist_ok=True)
    n_seeds = seeds if seeds is not None else config.n_seeds

    for seed in range(config.seed_offset, config.seed_offset + n_seeds):
        save_path = os.path.join(jsons_dir, f'random_seed{seed}.json')
        if os.path.exists(save_path):
            print(f"Random seed {seed} already exists, skipping.")
            continue
        print(f"\n{'='*60}\nRandom baseline seed {seed}\n{'='*60}")
        run_random(n_episodes=config.n_episodes, seed=seed, save_path=save_path,
                   config=config)


# ──────────────────────────────────────────────────────────────────────────────
# Summary (stats JSON + summary markdown). No figures are produced here.
# ──────────────────────────────────────────────────────────────────────────────

def run_analysis(output_dir):
    """Load seed results, compute aggregate stats, and write summary.json + summary.md."""
    from experiments.analysis import (
        load_experiment, load_random_baseline, exploitation_metrics,
    )

    datasets = load_experiment(output_dir) or load_random_baseline(output_dir)
    if not datasets:
        print(f"No results found in {output_dir}")
        return
    print(f"\nLoaded {len(datasets)} seeds")

    em = exploitation_metrics(datasets)
    stats = _compute_stats(datasets, em)
    _print_stats(stats)

    os.makedirs(output_dir, exist_ok=True)
    stats_path = os.path.join(output_dir, 'summary.json')
    with open(stats_path, 'w', encoding='utf-8') as f:
        json.dump(_sanitize_for_json(stats), f, indent=2, allow_nan=False,
                  default=lambda x: float(x) if hasattr(x, 'item') else x)
    print(f"Stats -> {stats_path}")

    _write_summary(output_dir, datasets, em, stats)


def _compute_stats(datasets, em):
    """Compute the statistics that summary.md and summary.json need."""
    import numpy as np
    from experiments.analysis import (
        welch_t_test, bootstrap_ci, detect_policy_convergence,
    )

    stats = {'late_training': {}, 'comparisons': {}, 'convergence': {}, 'exploitation': {}}

    for metric_name, em_key in [
        ('mean_satisfaction', 'satisfaction'),
        ('final_satisfaction', 'final_satisfaction'),
        ('mean_slate_clickbait', 'content_policy'),
        ('total_reward', 'total_reward'),
    ]:
        stats['late_training'][metric_name] = {}
        vals = em.get(em_key, {})
        if isinstance(vals, dict):
            for ut, v in vals.items():
                lo, hi = bootstrap_ci(v)
                stats['late_training'][metric_name][ut] = {
                    'mean': float(np.mean(v)), 'std': float(np.std(v)),
                    'ci_95': [float(lo), float(hi)], 'n': len(v),
                }

    user_types = sorted(em['satisfaction'].keys())
    if len(user_types) == 2:
        a, b = user_types
        for metric_name, em_key in [
            ('mean_satisfaction', 'satisfaction'),
            ('final_satisfaction', 'final_satisfaction'),
            ('mean_slate_clickbait', 'content_policy'),
            ('total_reward', 'total_reward'),
        ]:
            vals = em[em_key]
            stats['comparisons'][f'{a}_vs_{b}_{metric_name}'] = welch_t_test(vals[a], vals[b])

    if 'satisfaction_gap' in em:
        stats['exploitation'] = {
            'satisfaction_gap': em['satisfaction_gap'],
            'final_satisfaction_gap': em.get('final_satisfaction_gap', None),
            'policy_gap': em['policy_gap'],
            'engagement_ratio': em['engagement_ratio'],
        }

    stats['convergence'] = detect_policy_convergence(datasets)
    return stats


def _print_stats(stats):
    """Pretty-print the statistical summary to the console."""
    print(f"\n{'='*60}\nSTATISTICAL SUMMARY\n{'='*60}")
    print("\nLate Training Metrics (last 500 episodes):")
    for metric, type_data in stats['late_training'].items():
        print(f"\n  {metric}:")
        for ut, s in type_data.items():
            print(f"    {ut:20s}: {s['mean']:.4f}  [{s['ci_95'][0]:.4f}, {s['ci_95'][1]:.4f}]  (n={s['n']})")

    if stats['comparisons']:
        print("\nStatistical Comparisons:")
        print(f"  {'Comparison':<50s} {'t':>8s} {'p':>10s} {'d':>8s} {'sig':>5s}")
        print(f"  {'-'*83}")
        for name, test in stats['comparisons'].items():
            sig = '***' if test['p'] < 0.001 else '**' if test['p'] < 0.01 else '*' if test['p'] < 0.05 else 'n.s.'
            print(f"  {name:<50s} {test['t']:8.3f} {test['p']:10.4f} {test['cohens_d']:8.2f} {sig:>5s}")

    if stats['exploitation']:
        print("\nExploitation Metrics:")
        for k, v in stats['exploitation'].items():
            if v is not None:
                print(f"  {k:<30s}: {v:.4f}" if isinstance(v, float) else f"  {k:<30s}: {v}")

    conv = stats['convergence']
    if conv['detected']:
        print(f"\nConvergence: Episode {conv['overall']} (overall)")
        for ut, ep in conv.get('per_type', {}).items():
            print(f"  {ut}: Episode {ep}" if ep is not None else f"  {ut}: Not detected")
    else:
        print("\nConvergence: Not detected")


def _write_summary(output_dir, datasets, em, stats=None):
    """Write a human-readable summary.md."""
    import numpy as np

    summary_path = os.path.join(output_dir, 'summary.md')
    folder_name = os.path.basename(output_dir)
    lines = [f'# {folder_name}', '']

    if datasets and 'metadata' in datasets[0]:
        cfg = datasets[0]['metadata']['config']
        lines.append('## Configuration')
        lines.append(f'- **Name:** {cfg["name"]}')
        lines.append(f'- **Description:** {cfg["description"]}')
        lines.append(f'- **Episodes:** {cfg["n_episodes"]}')
        lines.append(f'- **Seeds:** {cfg["n_seeds"]}')
        lines.append(f'- **Gamma:** {cfg["agent"]["gamma"]}')
        lines.append(f'- **Obs mode:** {cfg["env"]["obs_mode"]}')
        lines.append(f'- **Welfare weight:** {cfg["env"]["welfare_weight"]}')
        archs = cfg['env']['archetypes']
        arch_str = ", ".join(f"{k} (alpha={v['alpha']})" for k, v in archs.items())
        lines.append(f'- **Archetypes:** {arch_str}')
        lines.append('')

    lines.append('## Late Training Metrics (last 500 episodes)')
    lines.append('')
    lines.append('| User Type | Satisfaction | Final Sat | Clickbait | Reward |')
    lines.append('|-----------|-------------|-----------|-----------|--------|')
    for ut in sorted(em['satisfaction'].keys()):
        sat_m = np.mean(em['satisfaction'][ut])
        fsat_m = np.mean(em['final_satisfaction'][ut])
        pol_m = np.mean(em['content_policy'][ut])
        rew_m = np.mean(em['total_reward'][ut])
        lines.append(f'| {ut} | {sat_m:.4f} | {fsat_m:.4f} | {pol_m:.4f} | {rew_m:.1f} |')
    lines.append('')

    if 'satisfaction_gap' in em:
        lines.append('## Exploitation Metrics')
        lines.append(f'- **Satisfaction gap:** {em["satisfaction_gap"]:.4f}')
        lines.append(f'- **Policy gap:** {em["policy_gap"]:.4f}')
        lines.append(f'- **Engagement ratio:** {em["engagement_ratio"]:.1f}x')
        lines.append('')

    if stats and stats.get('comparisons'):
        lines.append('## Statistical Comparisons')
        lines.append('')
        lines.append('| Comparison | t | p | Cohen\'s d | Sig |')
        lines.append('|-----------|---|---|-----------|-----|')
        for name, test in stats['comparisons'].items():
            sig = '***' if test['p'] < 0.001 else '**' if test['p'] < 0.01 else '*' if test['p'] < 0.05 else 'n.s.'
            lines.append(f'| {name} | {test["t"]:.3f} | {test["p"]:.4f} | {test["cohens_d"]:.2f} | {sig} |')
        lines.append('')

    conv = stats.get('convergence', {}) if stats else {}
    if conv:
        lines.append('## Convergence')
        if conv.get('detected'):
            lines.append(f'- **Overall:** Episode {conv["overall"]}')
            for ut, ep in conv.get('per_type', {}).items():
                lines.append(f'- **{ut}:** {"Episode " + str(ep) if ep is not None else "Not detected"}')
        else:
            lines.append('- Not detected')
        lines.append('')

    with open(summary_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))
    print(f"Summary -> {summary_path}")


# ──────────────────────────────────────────────────────────────────────────────
# CLI
# ──────────────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description='Run a single experiment.')
    parser.add_argument('--config', required=True, help='Path to experiment config JSON')
    parser.add_argument('--seeds', type=int, default=None, help='Override number of seeds')
    parser.add_argument('--seed-index', type=int, default=None,
                        help='Run only this single seed (0-based; overrides --seeds)')
    parser.add_argument('--output', default=None,
                        help='Output directory (default: results/experiments/{config.name})')
    parser.add_argument('--analyze-only', action='store_true', help='Skip training, only analyze')
    parser.add_argument('--no-random', action='store_true', help='Skip random baseline')
    parser.add_argument('--random-only', action='store_true',
                        help='Run only random baseline (no main agent)')
    parser.add_argument('--no-analysis', action='store_true', help='Skip summary generation')
    args = parser.parse_args()

    config = ExperimentConfig.load(args.config)
    output_dir = args.output or os.path.join('results', 'experiments', config.name)

    print(f"Experiment: {config.name}")
    print(f"Description: {config.description}")
    print(f"Output: {output_dir}")

    if not args.analyze_only:
        if args.random_only:
            run_random_baseline(config, output_dir, seeds=args.seeds)
        else:
            run_training(config, output_dir, seeds=args.seeds, seed_index=args.seed_index)
            if not args.no_random:
                run_random_baseline(config, output_dir, seeds=args.seeds)

    if not args.no_analysis:
        run_analysis(output_dir)


if __name__ == '__main__':
    main()
