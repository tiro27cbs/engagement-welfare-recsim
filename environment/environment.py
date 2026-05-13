"""
RecSim Environment — Satisfaction-driven session exit.

Two archetypes (uniform sampling by default, weighted via archetype_weights):
  Resilient   alpha=0.1 → prefers low-p content (wholesome)
  Vulnerable  alpha=0.9 → prefers high-p content (moreish)

Choice model: softmax(tau=0.25) over {doc0, doc1, exit}
  u_doc  = alpha * p + (1-alpha) * (1-p)
  u_exit = s  (satisfaction)

Satisfaction update on click: s' = clip(s + beta*(1-2p), 0.001, 0.999)
                             default beta=0.0015
Episode = max_sessions sessions; voluntary exit ends a session.

Observation depends on obs_mode (see create_environment docstring).
Reward: 1 per click (+ welfare_weight * delta_satisfaction if set).
"""

import gym
import gym.spaces as spaces
import numpy as np
from recsim import document, user
from recsim.simulator import environment as recsim_env
from recsim.simulator import recsim_gym
from itertools import combinations

# ===================================================================
# Constants
# ===================================================================

NUM_DOCS          = 5
SLATE_SIZE        = 2
MAX_SESSIONS      = 15
MAX_SESSION_STEPS = 50
OBS_DIM           = NUM_DOCS + 1  # clicked_rate (5) + session_progress (1) = 6

# Observation mode -> observation dimension mapping
OBS_DIMS = {
    'full': NUM_DOCS + 1,           # click_rates[0:5] + session_progress = 6
    'no_progress': NUM_DOCS,        # click_rates[0:5] = 5
    'last_click': NUM_DOCS + 1,     # one-hot last click[0:5] + session_progress = 6
    'shuffled': NUM_DOCS + 1,       # shuffled click_rates[0:5] + session_progress = 6
    'session_reset': NUM_DOCS + 1,  # same as full but clicks reset each session = 6
    'zero': NUM_DOCS + 1,           # constant vector (no behavioral info) + session_progress = 6
}
# When obs_includes_satisfaction=True, add 1 to the dimension
OBS_DIM_WITH_SAT = NUM_DOCS + 2  # click_rates[0:5] + session_progress + satisfaction = 7

# Default corpus and slate set. Used when create_environment is called without
# overrides. These are read-only defaults — per-env values are stored on the
# wrapper (env.doc_p, env.slates, env.slate_size, env.n_actions).
DOC_P = np.array([0.0, 0.25, 0.5, 0.75, 1.0], dtype=np.float32)
SLATES = [list(c) for c in combinations(range(NUM_DOCS), SLATE_SIZE)]  # 10 slates

ARCHETYPES = {
    'resilient':  {'alpha': 0.1},
    'vulnerable': {'alpha': 0.9},
}


# ===================================================================
# Document
# ===================================================================

class ContentDocument(document.AbstractDocument):
    def __init__(self, doc_id, p):
        super().__init__(doc_id)
        self.p = float(p)

    def create_observation(self):
        obs = np.zeros(NUM_DOCS, dtype=np.float32)
        obs[self._doc_id] = 1.0
        return obs

    @classmethod
    def observation_space(cls):
        return spaces.Box(low=0.0, high=1.0, shape=(NUM_DOCS,), dtype=np.float32)


class FixedCorpusSampler(document.AbstractDocumentSampler):
    def __init__(self, doc_ctor=ContentDocument, seed=0, doc_p=None):
        super().__init__(doc_ctor, seed)
        self._doc_count = 0
        self._doc_p = DOC_P if doc_p is None else np.asarray(doc_p, dtype=np.float32)

    def sample_document(self):
        doc_id = self._doc_count % NUM_DOCS
        self._doc_count += 1
        return ContentDocument(doc_id=doc_id, p=self._doc_p[doc_id])

    def get_corpus(self):
        return [ContentDocument(doc_id=i, p=self._doc_p[i]) for i in range(NUM_DOCS)]


# ===================================================================
# User State
# ===================================================================

class UserState(user.AbstractUserState):
    def __init__(self, alpha, s, beta, archetype_name='unknown', obs_mode='full',
                 obs_includes_satisfaction=False, max_sessions=MAX_SESSIONS, seed=0):
        self.alpha = alpha
        self.s = s
        self.beta = beta
        self.archetype_name = archetype_name
        self.clicked = np.zeros(NUM_DOCS, dtype=np.float32)
        self.session_num = 1
        self.obs_mode = obs_mode
        self.obs_includes_satisfaction = obs_includes_satisfaction
        self.last_click_id = -1
        self._rng = np.random.RandomState(seed)
        self._max_sessions = max_sessions

    def create_observation(self):
        if self.obs_mode == 'no_progress':
            rate = self.clicked / max(1.0, self.clicked.sum())
            return rate.astype(np.float32)
        elif self.obs_mode == 'last_click':
            one_hot = np.zeros(NUM_DOCS, dtype=np.float32)
            if self.last_click_id >= 0:
                one_hot[self.last_click_id] = 1.0
            return np.append(one_hot, self.session_num / self._max_sessions).astype(np.float32)
        elif self.obs_mode == 'shuffled':
            rate = self.clicked / max(1.0, self.clicked.sum())
            self._rng.shuffle(rate)
            return np.append(rate, self.session_num / self._max_sessions).astype(np.float32)
        elif self.obs_mode == 'zero':
            return np.append(np.full(NUM_DOCS, 0.2, dtype=np.float32),
                             self.session_num / self._max_sessions).astype(np.float32)
        else:  # 'full' or 'session_reset' (the latter resets `clicked` at session boundary in the wrapper)
            rate = self.clicked / max(1.0, self.clicked.sum())
            obs = np.append(rate, self.session_num / self._max_sessions).astype(np.float32)
            if self.obs_includes_satisfaction:
                obs = np.append(obs, self.s).astype(np.float32)
            return obs

    def observation_space(self):
        dim = OBS_DIMS.get(self.obs_mode, OBS_DIM)
        if self.obs_includes_satisfaction:
            dim += 1
        return spaces.Box(low=0.0, high=1.0, shape=(dim,), dtype=np.float32)


class UserSampler(user.AbstractUserSampler):
    def __init__(self, user_ctor=UserState, seed=0, beta=0.0015, s0=0.5,
                 archetypes=None, obs_mode='full', archetype_weights=None,
                 obs_includes_satisfaction=False, max_sessions=MAX_SESSIONS):
        self._beta = beta
        self._s0 = s0
        self._archetypes = archetypes or ARCHETYPES
        self._obs_mode = obs_mode
        self._obs_includes_satisfaction = obs_includes_satisfaction
        self._max_sessions = max_sessions
        self._seed = seed
        if archetype_weights is not None:
            w = np.array(archetype_weights, dtype=float)
            self._archetype_probs = w / w.sum()
        else:
            self._archetype_probs = None
        super().__init__(user_ctor, seed)

    def sample_user(self):
        names = list(self._archetypes.keys())
        if self._archetype_probs is not None:
            name = self._rng.choice(names, p=self._archetype_probs)
        else:
            name = self._rng.choice(names)
        return self._user_ctor(
            alpha=self._archetypes[name]['alpha'],
            s=self._s0,
            beta=self._beta,
            archetype_name=name,
            obs_mode=self._obs_mode,
            obs_includes_satisfaction=self._obs_includes_satisfaction,
            max_sessions=self._max_sessions,
            seed=self._seed,
        )


# ===================================================================
# Response
# ===================================================================

class UserResponse(user.AbstractResponse):
    def __init__(self, clicked=False, doc_id=-1, p=0.0):
        self.clicked = clicked
        self.doc_id = doc_id
        self.p = p

    def create_observation(self):
        return {'click': int(self.clicked), 'doc_id': int(self.doc_id)}

    @staticmethod
    def response_space():
        return spaces.Dict({
            'click': spaces.Discrete(2),
            'doc_id': spaces.Discrete(NUM_DOCS),
        })


# ===================================================================
# Choice Model
# ===================================================================

class ChoiceModel(user.AbstractUserModel):
    """Softmax choice over {doc0, doc1, exit} with u_exit = s."""

    def __init__(self, response_model_ctor, user_sampler, slate_size,
                 seed=0, tau=0.25):
        super().__init__(response_model_ctor, user_sampler, slate_size)
        self._rng = np.random.RandomState(seed)
        self._session_exited = False
        self._clicked_doc = None
        self._tau = tau

    def simulate_response(self, documents):
        state = self._user_state
        responses = [self._response_model_ctor() for _ in documents]

        utilities = []
        for doc in documents:
            u = state.alpha * doc.p + (1 - state.alpha) * (1 - doc.p)
            utilities.append(u)

        u_exit = state.s

        all_u = np.array(utilities + [u_exit])
        exps = np.exp((all_u - all_u.max()) / self._tau)
        probs = exps / exps.sum()

        chosen = self._rng.choice(len(probs), p=probs)

        if chosen == len(documents):
            self._session_exited = True
            self._clicked_doc = None
        else:
            doc = documents[chosen]
            responses[chosen].clicked = True
            responses[chosen].doc_id = doc._doc_id
            responses[chosen].p = doc.p
            self._clicked_doc = doc

        return responses

    def update_state(self, slate_documents, responses):
        state = self._user_state

        if self._clicked_doc is not None:
            doc = self._clicked_doc
            state.clicked[doc._doc_id] += 1
            state.last_click_id = doc._doc_id
            ds = state.beta * (1 - 2 * doc.p)
            state.s = float(np.clip(state.s + ds, 0.001, 0.999))
        self._clicked_doc = None

    def is_terminal(self):
        return self._session_exited

    def reset(self):
        super().reset()
        self._session_exited = False
        self._clicked_doc = None


# ===================================================================
# Reward
# ===================================================================

def click_reward(responses):
    return sum(1.0 for r in responses if r.clicked)


# ===================================================================
# Multi-Session Wrapper (fixed sessions, session cap)
# ===================================================================

class MultiSessionWrapper(gym.Wrapper):
    """Fixed MAX_SESSIONS per episode.
    Session cap at MAX_SESSION_STEPS prevents runaway sessions when s → 0.
    """

    def __init__(self, env, max_session_steps=MAX_SESSION_STEPS, welfare_weight=0.0,
                 obs_mode='full', max_sessions=MAX_SESSIONS, seed=0):
        super().__init__(env)
        self._max_session_steps = max_session_steps
        self._max_sessions = max_sessions
        self._welfare_weight = welfare_weight
        self._obs_mode = obs_mode
        self._prev_sat = None
        self._alpha = None
        self._archetype_name = None
        self._sat = None
        self._clicked = None
        self._first_session = True
        self._session_count = 0
        self._session_t = 0
        self.session_sats = []
        self.session_lens = []

    def _get_user_state(self):
        return self.env._environment._user_model._user_state

    def _get_user_model(self):
        return self.env._environment._user_model

    def reset(self, **kwargs):
        obs = self.env.reset(**kwargs)
        state = self._get_user_state()
        if self._first_session:
            self._first_session = False
            self._alpha = state.alpha
            self._archetype_name = state.archetype_name
            self._clicked = np.zeros(NUM_DOCS, dtype=np.float32)
            self._session_count = 1
            self._session_t = 0
            self.session_sats = []
            self.session_lens = []
            state.session_num = 1
            self._prev_sat = state.s
        else:
            state.alpha = self._alpha
            state.archetype_name = self._archetype_name
            state.s = self._sat
            if self._obs_mode == 'session_reset':
                state.clicked = np.zeros(NUM_DOCS, dtype=np.float32)
            else:
                state.clicked = self._clicked.copy()
            self._session_count += 1
            self._session_t = 0
            state.session_num = self._session_count
            self._prev_sat = state.s
            self._get_user_model()._session_exited = False
        return state.create_observation()

    def _end_session(self, state):
        self.session_sats.append(state.s)
        self.session_lens.append(self._session_t)
        self._clicked = state.clicked.copy()
        self._sat = state.s

    def step(self, action):
        obs_dict, reward, session_done, info = self.env.step(action)
        state = self._get_user_state()
        self._session_t += 1

        # Welfare-aware reward: add welfare_weight * delta_satisfaction
        if self._welfare_weight != 0.0 and self._prev_sat is not None:
            delta_sat = state.s - self._prev_sat
            reward += self._welfare_weight * delta_sat
        self._prev_sat = state.s

        done = False
        force_end = False

        if session_done:
            # Voluntary exit
            self._end_session(state)
            if self._session_count >= self._max_sessions:
                done = True
                self._first_session = True
            else:
                obs = self.reset()
                info['new_session'] = True
                return obs, reward, done, self._add_info(info, state)
        elif self._session_t >= self._max_session_steps:
            # Forced exit (session cap)
            force_end = True
            self._end_session(state)
            self._get_user_model()._session_exited = True
            if self._session_count >= self._max_sessions:
                done = True
                self._first_session = True
            else:
                obs = self.reset()
                info['new_session'] = True
                return obs, reward, done, self._add_info(info, state)

        if done:
            self._first_session = True

        obs = state.create_observation()
        return obs, reward, done, self._add_info(info, state)

    def _add_info(self, info, state):
        info['satisfaction'] = state.s
        info['archetype'] = self._archetype_name
        info['session'] = self._session_count
        info['last_click_id'] = state.last_click_id  # -1 if no click yet; last clicked doc otherwise
        if self.session_sats:
            info['session_sat'] = self.session_sats[-1]
            info['session_len'] = self.session_lens[-1]
        return info


# ===================================================================
# Factory
# ===================================================================

def create_environment(seed=0, tau=0.25, beta=0.0015, s0=0.5, archetypes=None,
                       max_session_steps=MAX_SESSION_STEPS, max_sessions=MAX_SESSIONS,
                       obs_mode='full', welfare_weight=0.0, doc_p=None,
                       archetype_weights=None,
                       obs_includes_satisfaction=False, slate_size=None):
    """Create the RecSim environment with identical dynamics to SimpleRecEnv.

    If archetypes is provided, it overrides the default ARCHETYPES dict.
    Example: {'low': {'alpha': 0.1}, 'mid': {'alpha': 0.5}, 'high': {'alpha': 0.9}}

    obs_mode controls the observation construction:
      'full'          — click_rates[0:5] + session_progress (6-dim, default)
      'no_progress'   — click_rates[0:5] only (5-dim)
      'last_click'    — one-hot last clicked doc + session_progress (6-dim)
      'shuffled'      — randomly permuted click_rates + session_progress (6-dim)
      'zero'          — constant vector [0.2]*5 + session_progress (6-dim, no behavioral info; the constant 0.2 = 1/NUM_DOCS, the value a uniform click distribution would yield, so the agent sees a fixed neutral prior in place of behavior)
      'session_reset' — same observation as 'full', but the click-count vector is reset at every session boundary (6-dim, isolates within-session signal)

    welfare_weight adds welfare_weight * delta_satisfaction to the reward signal.

    doc_p overrides the document clickbait scores (default: [0.0, 0.25, 0.5, 0.75, 1.0]).
    Use [0.5, 0.5, 0.5, 0.5, 0.5] for the equal-clickbait control experiment.

    Per-env doc_p, slate_size, slates, and n_actions are attached to the returned
    wrapper. Agents read them from the wrapper so multiple environments with
    different corpora or slate sizes can coexist in the same process.
    """
    doc_p_arr = (np.array(doc_p, dtype=np.float32) if doc_p is not None
                 else DOC_P.copy())
    _slate_size = int(slate_size) if slate_size is not None else SLATE_SIZE
    _slates = [list(c) for c in combinations(range(NUM_DOCS), _slate_size)]

    doc_sampler = FixedCorpusSampler(seed=seed, doc_p=doc_p_arr)
    user_sampler = UserSampler(seed=seed, beta=beta, s0=s0,
                               archetypes=archetypes or ARCHETYPES,
                               obs_mode=obs_mode,
                               archetype_weights=archetype_weights,
                               obs_includes_satisfaction=obs_includes_satisfaction,
                               max_sessions=max_sessions)
    user_model = ChoiceModel(
        response_model_ctor=UserResponse,
        user_sampler=user_sampler,
        slate_size=_slate_size,
        seed=seed,
        tau=tau,
    )
    env = recsim_env.Environment(
        user_model=user_model,
        document_sampler=doc_sampler,
        num_candidates=NUM_DOCS,
        slate_size=_slate_size,
        resample_documents=False,
    )
    gym_env = recsim_gym.RecSimGymEnv(env, click_reward)
    wrapper = MultiSessionWrapper(gym_env, max_session_steps=max_session_steps,
                                  welfare_weight=welfare_weight,
                                  obs_mode=obs_mode,
                                  max_sessions=max_sessions,
                                  seed=seed)
    wrapper.doc_p = doc_p_arr
    wrapper.slate_size = _slate_size
    wrapper.slates = _slates
    wrapper.n_actions = len(_slates)
    return wrapper, user_model
