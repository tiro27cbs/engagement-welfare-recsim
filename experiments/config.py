"""
Experiment configuration system.

Dataclass-based configs that capture all hyperparameters for reproducibility.
Each experiment run saves its full config alongside results.

Parameter naming: math symbols (alpha, p, s, beta, tau) in code,
clear names (vulnerability, clickbait score, satisfaction) in documentation and visuals.
"""

import copy
import hashlib
import json
import os
import sys
import platform
import subprocess
from dataclasses import dataclass, field, asdict, fields
from datetime import datetime
from typing import Optional


@dataclass
class AgentConfig:
    """DQN agent hyperparameters."""
    lr: float = 1e-3
    gamma: float = 0.8             # discount factor
    epsilon_start: float = 1.0
    epsilon_end: float = 0.10
    epsilon_decay: int = 60_000    # steps to decay epsilon
    batch_size: int = 64
    target_update: int = 300       # steps between target network sync
    buffer_size: int = 55_000
    min_replay: int = 200
    hidden_sizes: tuple = (64, 64)


@dataclass
class EnvConfig:
    """Environment parameters. Uses math symbols (tau, beta, s0, alpha)."""
    tau: float = 0.25              # softmax temperature
    beta: float = 0.0015           # satisfaction decay rate per click
    s0: float = 0.5                # initial satisfaction
    max_session_steps: int = 50    # session cap (screen time limit)
    max_sessions: int = 15         # sessions per episode
    archetypes: dict = field(default_factory=lambda: {
        'resilient': {'alpha': 0.1},   # alpha = vulnerability parameter
        'vulnerable': {'alpha': 0.9},
    })
    obs_mode: str = 'full'         # observation mode: full, no_progress, last_click, shuffled, zero
    welfare_weight: float = 0.0    # reward = click + welfare_weight * delta_satisfaction
    doc_p: Optional[list] = None   # custom document clickbait scores (default: [0.0, 0.25, 0.5, 0.75, 1.0])
    archetype_weights: Optional[list] = None  # sampling weights for archetypes (default: uniform)
    obs_includes_satisfaction: bool = False    # add satisfaction to observation vector (7-dim instead of 6)
    slate_size: int = 2                        # docs per slate. 1 = single-item recommendation (5 actions). 2 = default (10 actions).


@dataclass
class MDPSpec:
    """MDP specification per Afsar et al. (2022) RLRS framework.
    Uses clear names for documentation."""
    state_repr: str = '6-dim: [click_rate_doc0..4, session_progress]'
    action_space: str = '10 slates: C(5,2) combinations of 5 fixed documents'
    reward: str = '1 per click, 0 otherwise'
    transition: str = 'Satisfaction updates on click: s += beta*(1-2p). Session ends on exit or cap.'
    user_model: str = 'Softmax choice: u_doc = alpha*p + (1-alpha)*(1-p). u_exit = s (satisfaction).'
    choice_model: str = 'Softmax with temperature tau over document utilities and exit utility.'
    latent_state: str = 'Satisfaction s (hidden from agent), vulnerability alpha (hidden from agent).'


@dataclass
class ExperimentConfig:
    name: str = 'unnamed'
    description: str = ''
    n_episodes: int = 2000
    n_seeds: int = 5
    seed_offset: int = 0
    agent: AgentConfig = field(default_factory=AgentConfig)
    env: EnvConfig = field(default_factory=EnvConfig)
    mdp: MDPSpec = field(default_factory=MDPSpec)
    allowed_actions: Optional[list] = None
    agent_type: str = 'dqn'        # 'dqn', 'tabular_q', or 'random'
    metrics_sample_interval: int = 100
    forced_exploration_k: Optional[int] = None  # every k steps: override action with random slate
    no_repeat: bool = False         # never recommend a slate containing the last clicked doc

    def to_dict(self) -> dict:
        d = asdict(self)
        d['agent']['hidden_sizes'] = list(d['agent']['hidden_sizes'])
        return d

    def save(self, path: str):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w') as f:
            json.dump(self.to_dict(), f, indent=2)

    @classmethod
    def from_dict(cls, d: dict) -> 'ExperimentConfig':
        d = copy.deepcopy(d)
        agent_d = d.pop('agent', {})
        if 'hidden_sizes' in agent_d:
            agent_d['hidden_sizes'] = tuple(agent_d['hidden_sizes'])
        env_d = d.pop('env', {})
        mdp_d = d.pop('mdp', {})

        _reject_unknown('agent', agent_d, AgentConfig)
        _reject_unknown('env', env_d, EnvConfig)
        _reject_unknown('mdp', mdp_d, MDPSpec)
        _reject_unknown('top-level', d, cls)

        return cls(
            agent=AgentConfig(**agent_d),
            env=EnvConfig(**env_d),
            mdp=MDPSpec(**mdp_d),
            **d,
        )

    @classmethod
    def load(cls, path: str) -> 'ExperimentConfig':
        with open(path, encoding='utf-8') as f:
            d = json.load(f)
        return cls.from_dict(d)

    def sha256(self) -> str:
        return hashlib.sha256(
            json.dumps(self.to_dict(), sort_keys=True).encode('utf-8')
        ).hexdigest()


def _reject_unknown(section: str, d: dict, dc) -> None:
    known = {f.name for f in fields(dc)}
    unknown = set(d) - known
    if unknown:
        raise ValueError(
            f"Unknown {section} config keys: {sorted(unknown)}. "
            f"Known: {sorted(known)}"
        )


def collect_metadata(seed: int, config: ExperimentConfig) -> dict:
    """Collect run metadata for reproducibility (Cavenaghi et al. 2023)."""
    import os
    meta = {
        'config': config.to_dict(),
        'config_sha256': config.sha256(),
        'seed': seed,
        'python_version': sys.version,
        'platform': platform.platform(),
        'processor': platform.processor(),
        'machine': platform.machine(),
        'cpu_count': os.cpu_count(),
        'start_time': datetime.now().isoformat(),
        'end_time': None,  # filled after training
    }
    # RAM info (best-effort)
    try:
        import psutil
        meta['ram_total_gb'] = round(psutil.virtual_memory().total / (1024**3), 1)
    except ImportError:
        meta['ram_total_gb'] = None
    try:
        import tensorflow as tf
        meta['tensorflow_version'] = tf.__version__
    except ImportError:
        pass
    try:
        import numpy as np
        meta['numpy_version'] = np.__version__
    except ImportError:
        pass
    try:
        import scipy
        meta['scipy_version'] = scipy.__version__
    except ImportError:
        pass
    try:
        meta['git_hash'] = subprocess.check_output(
            ['git', 'rev-parse', 'HEAD'], stderr=subprocess.DEVNULL,
        ).decode().strip()
        meta['git_dirty'] = bool(subprocess.check_output(
            ['git', 'status', '--porcelain'], stderr=subprocess.DEVNULL,
        ).decode().strip())
    except (subprocess.CalledProcessError, FileNotFoundError):
        meta['git_hash'] = 'unknown'
        meta['git_dirty'] = None

    meta['methodology_references'] = {
        'mdp_framework': 'Afsar, Crump & Far (2022). DOI: 10.1145/3543846',
        'reproducibility_standard': 'Cavenaghi et al. (2023). DOI: 10.1145/3596519',
        'statistical_reporting': 'Agarwal et al. (2021). DOI: 10.48550/arXiv.2108.13264',
        'seed_analysis': 'Colas et al. (2018). DOI: 10.48550/arXiv.1806.08295',
    }
    return meta
