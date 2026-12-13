"""Replicated, adaptive defensive importance sampling for ln Z (amendment A6, response to referee R1 FATAL 3).

For one hypothesis and one likelihood setting:
  1. pilot proposal g0 = Gaussian on the shared nuisance (e0, n0, psi, V) fitted to the posterior of the seed-1 prior bank
     (covariance inflated x4 plus 10% of the prior covariance);
  2. one adaptation step: refit g from a 2e5-draw pilot;
  3. R independent replicates of N draws from the defensive mixture q = 0.5 prior + 0.5 g (manoeuvre/transient parameters
     always from their prior), weights prior/q on the nuisance block.
Reports ln Z per replicate, the pooled ln Z, its standard error (sd of replicate ln Z / sqrt(R)) and the pooled ESS.
Usage: python isrep.py SETTING H [R N]   -> results/isrep/SETTING__H.json
"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import lib
from analysis import load

SETTINGS = {
    # name: (data set, cov kwargs, prior kwargs)
    'D1_7_31':      ('D1', dict(s_bfo=7.0), {}),
    'D3_7_31':      ('D3', dict(s_bfo=7.0), {}),
    'D1_43_31':     ('D1', dict(s_bfo=4.3), {}),
    'D3_43_31':     ('D3', dict(s_bfo=4.3), {}),
    'D1_7_62':      ('D1', dict(s_bfo=7.0, x_logon=float(np.sqrt(62 ** 2 - 31 ** 2))), {}),
    'D1_43_62':     ('D1', dict(s_bfo=4.3, x_logon=float(np.sqrt(62 ** 2 - 31 ** 2))), {}),
    'D3_7_62':      ('D3', dict(s_bfo=7.0, x_logon=float(np.sqrt(62 ** 2 - 31 ** 2))), {}),
    'D1_7_62_b25':  ('D1', dict(s_bfo=7.0, x_logon=float(np.sqrt(62 ** 2 - 31 ** 2)), c_bfo=25.0), {}),
    'D3_7_62_b25':  ('D3', dict(s_bfo=7.0, x_logon=float(np.sqrt(62 ** 2 - 31 ** 2)), c_bfo=25.0), {}),
    # time-correlated BFO errors (rho within the 18:27 and 18:28 clusters)
    'D1_7_31_r75':  ('D1', dict(s_bfo=7.0, rho=0.75), {}),
    'D1_7_62_r75':  ('D1', dict(s_bfo=7.0, rho=0.75, x_logon=float(np.sqrt(62 ** 2 - 31 ** 2))), {}),
    'D3_7_62_b25_r75': ('D3', dict(s_bfo=7.0, rho=0.75, c_bfo=25.0, x_logon=float(np.sqrt(62 ** 2 - 31 ** 2))), {}),
    # broader radar prior (not N571-anchored): position sd 30 km, track sd 10 deg, speed sd 40 kt
    'D1_7_31_wide': ('D1', dict(s_bfo=7.0), dict(pos_sd=30.0, psi_sd=10.0, v_sd=40.0)),
    'D1_7_62_wide': ('D1', dict(s_bfo=7.0, x_logon=float(np.sqrt(62 ** 2 - 31 ** 2))), dict(pos_sd=30.0, psi_sd=10.0, v_sd=40.0)),
    # recovered acknowledgement BTO (51700 - 5 x 7820 = 12600 us, sigma 43 us; DSTG 5.2), BFO 273 still excluded
    'D1ack_7_31':   ('D1ack', dict(s_bfo=7.0), {}),
    'D1ack_7_62':   ('D1ack', dict(s_bfo=7.0, x_logon=float(np.sqrt(62 ** 2 - 31 ** 2))), {}),
}
DATA = dict(lib.DATASETS)
DATA['D1ack'] = lib.DATASETS['D1'] + [8]
Y = lib.Y_OBS.copy()
Y_ACK = Y.copy(); Y_ACK[8] = 51700.0 - 5 * 7820.0


def target_moments(pk):
    pos = pk.get('pos_sd', lib.POS_SD); psd = pk.get('psi_sd', lib.PSI_SD); vsd = pk.get('v_sd', lib.V_SD)
    mu = np.array([lib.POS_MU_EN[0], lib.POS_MU_EN[1], lib.PSI_MU, lib.V_MU * lib.KT])
    sd = np.array([pos, pos, psd, vsd * lib.KT])
    return mu, sd


def logn(x, mu, sd):
    return np.sum(-0.5 * ((x - mu) / sd) ** 2 - np.log(sd) - 0.5 * np.log(2 * np.pi), 1)


def logmvn(x, mu, C):
    L = np.linalg.cholesky(C)
    z = np.linalg.solve(L, (x - mu).T)
    return -0.5 * np.sum(z ** 2, 0) - np.sum(np.log(np.diag(L))) - 0.5 * len(mu) * np.log(2 * np.pi)


def draw(h, n, rng, mu_t, sd_t, gmu, gC, frac=0.5):
    p = lib.draw_prior(h, n, rng)
    comp = rng.random(n) < frac
    x = mu_t + sd_t * rng.standard_normal((n, 4))
    if comp.any():
        x[comp] = rng.multivariate_normal(gmu, gC, size=int(comp.sum()))
    p['e0'], p['n0'], p['psi'], p['V'] = x[:, 0], x[:, 1], x[:, 2], x[:, 3]
    lp = logn(x, mu_t, sd_t)
    lq = np.logaddexp(np.log(1 - frac) + lp, np.log(frac) + logmvn(x, gmu, gC))
    return p, x, lp - lq


def loglik_of(pred, idx, Linv, y):
    r = (pred[:, idx] - y[idx]) @ Linv.T
    return -0.5 * np.sum(r ** 2, 1)


def fit_g(x, w, mu_t, sd_t):
    w = w / w.sum()
    m = w @ x
    d = x - m
    C = (d * w[:, None]).T @ d
    return m, 4.0 * C + 0.1 * np.diag(sd_t ** 2)


def run(setting, h, R=4, N=250000, seed=0):
    ds, ck, pk = SETTINGS[setting]
    idx = DATA[ds]
    y = Y_ACK if ds == 'D1ack' else Y
    C = lib.cov(idx, **ck)
    L = np.linalg.cholesky(C); Linv = np.linalg.inv(L)
    const = -0.5 * (len(idx) * np.log(2 * np.pi)) - np.sum(np.log(np.diag(L)))
    mu_t, sd_t = target_moments(pk)
    # pilot g from the seed-1 bank posterior (bank drawn from the frozen prior; only used to place g)
    bk = load(h)
    E = lib.Evidence(bk['pred'], [i for i in idx if i != 8] if ds == 'D1ack' else idx,
                     lib.cov([i for i in idx if i != 8], **ck) if ds == 'D1ack' else C)
    w = E.posterior_weights(y)
    top = np.argsort(w)[-100000:]
    xb = np.asarray(bk['par'][np.sort(top)][:, :4], np.float64)
    gmu, gC = fit_g(xb, w[np.sort(top)], mu_t, sd_t)
    rng = np.random.default_rng([seed, lib.HYPS.index(h), list(SETTINGS).index(setting)])
    # adaptation step
    p, x, lw = draw(h, 200000, rng, mu_t, sd_t, gmu, gC)
    ll = loglik_of(lib.predict_analytic(p), idx, Linv, y) + lw
    ww = np.exp(ll - ll.max())
    gmu, gC = fit_g(x, ww, mu_t, sd_t)
    reps, allw_max, s1, s2 = [], -np.inf, [], []
    lls = []
    for r in range(R):
        tot = []
        for c in range(0, N, 125000):
            p, x, lw = draw(h, min(125000, N - c), rng, mu_t, sd_t, gmu, gC)
            tot.append(loglik_of(lib.predict_analytic(p), idx, Linv, y) + lw)
        t = np.concatenate(tot)
        lls.append(t)
        m = t.max()
        reps.append(float(m + np.log(np.mean(np.exp(t - m))) + const))
    t = np.concatenate(lls); m = t.max(); e = np.exp(t - m)
    pooled = float(m + np.log(e.mean()) + const)
    ess = float(e.sum() ** 2 / np.sum(e ** 2))
    se = float(np.std(reps, ddof=1) / np.sqrt(R))
    out = dict(setting=setting, hyp=h, data=ds, cov=ck, prior=pk, R=R, N=N, lnZ_reps=reps, lnZ=pooled, se=se,
               ess=ess, ess_per_rep=ess / R)
    os.makedirs('results/isrep', exist_ok=True)
    json.dump(out, open('results/isrep/%s__%s.json' % (setting, h), 'w'), indent=1)
    print(setting, h, 'lnZ %.3f +- %.3f  ESS %.0f' % (pooled, se, ess), flush=True)


if __name__ == '__main__':
    a = sys.argv[1:]
    run(a[0], a[1], *(int(v) for v in a[2:4]))
