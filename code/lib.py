"""Log-on (18:25-18:28 UTC) hypothesis test: prior banks, predictions, evidence. Uses code/model.py unchanged."""
import os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import model as M  # noqa: E402  (vendored, unchanged copy of the lane's tested forward model)

G = 9.80665e-3  # km/s^2
T_RADAR = M.hms(18, 22, 12)
T0 = M.hms(18, 25, 27)
T_END = M.hms(18, 28, 15)
TIMES = np.array([M.hms(18, 25, 27), M.hms(18, 25, 34), M.hms(18, 27, 4), M.hms(18, 27, 4),
                  M.hms(18, 27, 8), M.hms(18, 28, 6), M.hms(18, 28, 15)], float)
BFO_OBS = np.array([142, 273, 176, 175, 172, 144, 143], float)
BTO_OBS = np.array([12520, 51700, 12560, 12520, 12520, 12500, 12480], float)
LABELS = ['18:25:27', '18:25:34', '18:27:04a', '18:27:04b', '18:27:08', '18:28:06', '18:28:15']
# prediction vector layout: [BFO x7, BTO x7]
Y_OBS = np.concatenate([BFO_OBS, BTO_OBS])

# data sets: indices into the 14-vector
BFO_I = lambda ks: [k for k in ks]
BTO_I = lambda ks: [7 + k for k in ks]
DATASETS = {
    'D1': BFO_I([0, 2, 3, 4, 5, 6]) + BTO_I([0, 2, 3, 4, 5, 6]),
    'D2': BFO_I([0, 1, 2, 3, 4, 5, 6]) + BTO_I([0, 2, 3, 4, 5, 6]),
    'D3': BFO_I([2, 3, 4, 5, 6]) + BTO_I([0, 2, 3, 4, 5, 6]),
    'D4': BFO_I([0, 2, 3, 4, 5, 6]) + BTO_I([0]),
    'D5': BFO_I([0, 2, 3, 4, 5, 6]) + BTO_I([2, 3, 4, 5, 6]),
}

KT = M.KT
NM = 1.852
# BFO burst clusters: 18:27:04a, 18:27:04b, 18:27:08 -> 1; 18:28:06, 18:28:15 -> 2
CLUSTER = [-1, -1, 1, 1, 1, 2, 2] + [-1] * 7

# ---- baseline prior centre: MEKAR (Ashton §6.1) + 10 NM along 296 deg at 18:22:12, then 195 s at prior mean ----
PSI_MU, PSI_SD = 296.0, 4.0
V_MU, V_SD = 490.0, 20.0
POS_SD = 15.0  # km
MEKAR = (6.5, 96.5)
REF_LAT, REF_LON = MEKAR
_Mr, _Nr = M.radii(REF_LAT)
KM_PER_DEG_N = np.radians(1) * (_Mr + M.ALT_KM)
KM_PER_DEG_E = np.radians(1) * (_Nr + M.ALT_KM) * np.cos(np.radians(REF_LAT))


def _u(psi_deg):
    p = np.radians(psi_deg)
    return np.sin(p), np.cos(p)


_ue, _un = _u(PSI_MU)
POS_MU_EN = np.array([(10 * NM + V_MU * KT * (T0 - T_RADAR)) * _ue, (10 * NM + V_MU * KT * (T0 - T_RADAR)) * _un])


def en_to_ll(e, n):
    return REF_LAT + n / KM_PER_DEG_N, REF_LON + e / KM_PER_DEG_E


HYPS = ['H0', 'H1', 'H2', 'H3', 'H4', 'H3V', 'H4H', 'H5']
PRIMARY = ['H0', 'H1', 'H2', 'H3', 'H4']


def draw_prior(h, n, rng, tr_A=(17, 136), tr_tau=(20, 180)):
    p = dict(
        e0=rng.normal(POS_MU_EN[0], POS_SD, n), n0=rng.normal(POS_MU_EN[1], POS_SD, n),
        psi=rng.normal(PSI_MU, PSI_SD, n), V=rng.normal(V_MU, V_SD, n) * KT)
    z = np.zeros(n)
    p.update(kind=h, ts=z + 1e9, alpha=z, phi=z + 20.0, d=z, dpsi=z, vz=z, dur=z, A=z, tau=z + 60.0, tL=z + 1e9)
    if h in ('H1', 'H5'):
        p['ts'] = rng.uniform(T_RADAR, T_END, n); p['phi'] = rng.uniform(10, 25, n)
        p['alpha'] = rng.uniform(20, 60, n); p['d'] = rng.uniform(5, 20, n) * NM
    if h == 'H2':
        p['ts'] = rng.uniform(T_RADAR, T_END, n); p['phi'] = rng.uniform(10, 25, n)
        p['dpsi'] = rng.uniform(-120, 120, n)
    if h in ('H3', 'H3V'):
        p['ts'] = rng.uniform(T_RADAR, T_END, n); p['dur'] = rng.uniform(10, 360, n)
        p['vz'] = rng.uniform(-20, -1, n) if h == 'H3' else rng.uniform(-20, 20, n)
        p['vz'] = p['vz'] / 1000.0
    if h in ('H4', 'H4H', 'H5'):
        p['A'] = rng.uniform(*tr_A, n)
        p['tau'] = np.exp(rng.uniform(np.log(tr_tau[0]), np.log(tr_tau[1]), n))
        p['tL'] = np.full(n, M.hms(18, 25, 27) if h == 'H4H' else M.hms(18, 25, 34), float)
    return p


def heading_offset(p, t):
    """Heading deviation (deg) at time t (scalar) for each sample."""
    kind = p['kind']
    V = p['V']
    om = np.degrees(G * np.tan(np.radians(p['phi'])) / V)  # deg/s
    dt = t - p['ts']
    if kind in ('H1', 'H5'):
        R = V / np.radians(om)
        a = p['alpha'].copy()
        lat_turns = 2 * R * (1 - np.cos(np.radians(a)))
        short = lat_turns >= p['d']
        a = np.where(short, np.degrees(np.arccos(np.clip(1 - p['d'] / (2 * R), -1, 1))), a)
        TL = np.where(short, 0.0, (p['d'] - lat_turns) / (V * np.sin(np.radians(a))))
        T1 = a / om
        h = np.where(dt < 0, 0.0,
            np.where(dt < T1, om * dt,
            np.where(dt < T1 + TL, a,
            np.where(dt < 2 * T1 + TL, a - om * (dt - T1 - TL), 0.0))))
        return h
    if kind == 'H2':
        T1 = np.abs(p['dpsi']) / om
        return np.where(dt < 0, 0.0, np.where(dt < T1, np.sign(p['dpsi']) * om * dt, p['dpsi']))
    return np.zeros_like(V)


def vrate(p, t):
    if p['kind'] in ('H3', 'H3V'):
        dt = t - p['ts']
        return np.where((dt >= 0) & (dt < p['dur']), p['vz'], 0.0)
    return np.zeros_like(p['V'])


def predict(p, dt=1.0):
    """Return (n, 14) predictions [BFO x7, BTO x7] (noise-free)."""
    n = len(p['V'])
    V, psi0 = p['V'], p['psi']
    ue0, un0 = _u(psi0)
    de = np.zeros(n); dn = np.zeros(n); dh = np.zeros(n)
    out = np.zeros((n, 14))
    steps = int(round((T_END - T_RADAR) / dt))
    want = {int(round((t - T_RADAR) / dt)): [k for k in range(7) if TIMES[k] == t] for t in np.unique(TIMES)}
    for i in range(steps + 1):
        t = T_RADAR + i * dt
        if i in want:
            hd = heading_offset(p, t)
            ue, un = _u(psi0 + hd)
            vu = vrate(p, t)
            e = p['e0'] + V * ue0 * (t - T0) + de
            nn = p['n0'] + V * un0 * (t - T0) + dn
            lat, lon = en_to_ll(e, nn)
            h = M.ALT_KM + dh
            bfo = M.bfo_pred(np.full(n, t), lat, lon, V * ue, V * un, vu, h=h)
            tr = np.where(t >= p['tL'], p['A'] * np.exp(-np.clip(t - p['tL'], 0, None) / p['tau']), 0.0)
            bfo = bfo + tr
            bto = M.bto_pred(np.full(n, t), lat, lon, h)
            for k in want[i]:
                out[:, k] = bfo; out[:, 7 + k] = bto
        if i == steps:
            break
        tm = t + 0.5 * dt
        hd = heading_offset(p, tm)
        ue, un = _u(psi0 + hd)
        de += V * (ue - ue0) * dt
        dn += V * (un - un0) * dt
        dh += vrate(p, tm) * dt
    return out


def cov(idx, s_bfo=7.0, s_bto=31.0, c_bfo=2.0, c_bto=8.0, x_logon=0.0, rho=0.0, s_ack=43.0):
    idx = list(idx)
    m = len(idx)
    C = np.zeros((m, m))
    isf = np.array([i < 7 for i in idx])
    for a in range(m):
        for b in range(m):
            if isf[a] and isf[b]:
                C[a, b] = c_bfo ** 2 + (s_bfo ** 2 if a == b else 0)
                # post-hoc (amendment A5): time-correlated BFO errors within the 18:27 and 18:28 clusters
                if a != b and rho and CLUSTER[idx[a]] >= 0 and CLUSTER[idx[a]] == CLUSTER[idx[b]]:
                    C[a, b] += rho * s_bfo ** 2
            elif (not isf[a]) and (not isf[b]):
                C[a, b] = c_bto ** 2 + (s_bto ** 2 if a == b else 0)
                if a == b and idx[a] == 7:
                    C[a, b] += x_logon ** 2
                if a == b and idx[a] == 8:  # 18:25:34 BTO, only used after the N x 7820 us recovery (post hoc)
                    C[a, b] += s_ack ** 2 - s_bto ** 2
    return C


class Evidence:
    """ln Z for many data vectors against one prior bank, streamed in chunks (low memory: the machine's mem-guard
    kills Python jobs above ~0.6 GB). pred may be a memory-mapped (N, 14) float32 array."""
    def __init__(self, pred, idx, C, chunk=200000):
        self.idx = list(idx)
        self.pred = pred
        self.N = pred.shape[0]
        self.chunk = chunk
        self.L = np.linalg.cholesky(C)
        self.Linv = np.linalg.inv(self.L)
        self.mu = np.asarray(pred[:20000][:, self.idx], np.float64).mean(0)
        self.const = -0.5 * (len(self.idx) * np.log(2 * np.pi) + 2 * np.sum(np.log(np.diag(self.L))))

    def _chunks(self):
        for s in range(0, self.N, self.chunk):
            P = np.asarray(self.pred[s:s + self.chunk][:, self.idx], np.float64) - self.mu
            W = (P @ self.Linv.T).astype(np.float32)
            yield s, W, np.sum(W.astype(np.float64) ** 2, 1).astype(np.float32)

    def lnZ(self, Y, batch=16, return_ess=False):
        Y = np.atleast_2d(Y)
        Z = ((Y[:, self.idx] - self.mu) @ self.Linv.T).astype(np.float32)  # (B, m)
        B = Y.shape[0]
        mx = np.full(B, -np.inf); s1 = np.zeros(B); s2 = np.zeros(B)
        for _, W, W2 in self._chunks():
            for s in range(0, B, batch):
                zb = Z[s:s + batch]
                ll = W @ zb.T
                ll -= 0.5 * W2[:, None]
                ll -= 0.5 * np.sum(zb.astype(np.float64) ** 2, 1).astype(np.float32)[None, :]
                m = ll.max(0).astype(np.float64)
                newm = np.maximum(mx[s:s + batch], m)
                ll -= newm.astype(np.float32)[None, :]
                np.exp(ll, out=ll)
                sc = np.exp(mx[s:s + batch] - newm)
                s1[s:s + batch] = s1[s:s + batch] * sc + ll.sum(0, dtype=np.float64)
                s2[s:s + batch] = s2[s:s + batch] * sc ** 2 + np.einsum('ij,ij->j', ll, ll, dtype=np.float64)
                mx[s:s + batch] = newm
        res = mx + np.log(s1) - np.log(self.N) + self.const
        ess = s1 ** 2 / s2
        return (res, ess) if return_ess else res

    def loglik(self, y):
        z = ((y[self.idx] - self.mu) @ self.Linv.T)
        out = np.empty(self.N)
        for s, W, _ in self._chunks():
            out[s:s + len(W)] = -0.5 * np.sum((W.astype(np.float64) - z) ** 2, 1)
        return out

    def posterior_weights(self, y):
        ll = self.loglik(y)
        w = np.exp(ll - ll.max())
        return w / w.sum()


# ---------------- analytic trajectory (exact for piecewise constant-rate turns) ----------------
def _seg_int(psi0, h0, rate, T):
    """Integral over a segment of (sin, cos)(psi0 + h0 + rate*s) ds, s in [0, T]; angles deg, rate deg/s."""
    a = np.radians(psi0 + h0)
    r = np.radians(rate)
    x = r * T
    small = np.abs(x) < 1e-6
    rs = np.where(small, 1.0, r)
    si = np.where(small, T * np.sin(a + x / 2), (np.cos(a) - np.cos(a + x)) / rs)
    co = np.where(small, T * np.cos(a + x / 2), (np.sin(a + x) - np.sin(a)) / rs)
    return si, co


def _profile(p):
    """Per-sample heading profile: list of (rate deg/s, duration s) segments after ts (last one open-ended, rate 0)."""
    kind = p['kind']
    V = p['V']
    om = np.degrees(G * np.tan(np.radians(p['phi'])) / V)
    if kind in ('H1', 'H5'):
        R = V / np.radians(om)
        a = p['alpha'].copy()
        lat_turns = 2 * R * (1 - np.cos(np.radians(a)))
        short = lat_turns >= p['d']
        a = np.where(short, np.degrees(np.arccos(np.clip(1 - p['d'] / (2 * R), -1, 1))), a)
        TL = np.where(short, 0.0, (p['d'] - lat_turns) / (V * np.sin(np.radians(a))))
        T1 = a / om
        return [(om, T1), (0 * om, TL), (-om, T1)]
    if kind == 'H2':
        return [(np.sign(p['dpsi']) * om, np.abs(p['dpsi']) / om)]
    return []


def predict_analytic(p):
    n = len(p['V'])
    V, psi0 = p['V'], p['psi']
    ue0, un0 = _u(psi0)
    segs = _profile(p)
    out = np.zeros((n, 14))
    for t in np.unique(TIMES):
        tau = np.clip(t - p['ts'], 0, None)  # time since manoeuvre start
        de = np.zeros(n); dn = np.zeros(n); h = np.zeros(n); used = np.zeros(n)
        hd_now = np.zeros(n)
        for rate, T in segs:
            dur = np.clip(np.minimum(T, tau - used), 0, None)
            si, co = _seg_int(psi0, h, rate, dur)
            de += V * (si - ue0 * dur); dn += V * (co - un0 * dur)
            h = h + rate * dur
            used = used + dur
        # final straight part at heading h
        rest = np.clip(tau - used, 0, None)
        si, co = _seg_int(psi0, h, 0 * V, rest)
        de += V * (si - ue0 * rest); dn += V * (co - un0 * rest)
        ue, un = _u(psi0 + h)
        if p['kind'] in ('H3', 'H3V'):
            dt_ = t - p['ts']
            vu = np.where((dt_ >= 0) & (dt_ < p['dur']), p['vz'], 0.0)
            dh = p['vz'] * np.clip(np.minimum(dt_, p['dur']), 0, None)
        else:
            vu = np.zeros(n); dh = np.zeros(n)
        e = p['e0'] + V * ue0 * (t - T0) + de
        nn = p['n0'] + V * un0 * (t - T0) + dn
        lat, lon = en_to_ll(e, nn)
        hh = M.ALT_KM + dh
        bfo = M.bfo_pred(np.full(n, t), lat, lon, V * ue, V * un, vu, h=hh)
        bfo = bfo + np.where(t >= p['tL'], p['A'] * np.exp(-np.clip(t - p['tL'], 0, None) / p['tau']), 0.0)
        bto = M.bto_pred(np.full(n, t), lat, lon, hh)
        for k in range(7):
            if TIMES[k] == t:
                out[:, k] = bfo; out[:, 7 + k] = bto
    return out
