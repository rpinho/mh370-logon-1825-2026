"""C1 confusion matrices, then real-data Bayes factors with sensitivity. Writes results/*.json."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # works under python -I
import numpy as np
import lib

os.makedirs('results', exist_ok=True)
import hashlib
_HERE = os.path.dirname(os.path.abspath(__file__))
CODEKEY = hashlib.sha1(b''.join(open(os.path.join(_HERE, f), 'rb').read() for f in ('lib.py', 'model.py', 'analysis.py'))).hexdigest()[:8]


def lnz_path(tag, g, kind='lnz'):
    """Synthetic-control cache file, keyed by NREAL and a hash of the code (prevents stale reuse)."""
    return 'results/%s_%s_%s_n%d_%s.npy' % (kind, tag, g, NREAL, CODEKEY)


NREAL = int(os.environ.get('NREAL', 500))  # frozen value 500; run_all.sh exports it
STAGE = sys.argv[1] if len(sys.argv) > 1 else 'all'


def load(h, seed=1, tag=''):
    f = 'banks/%s_s%d%s' % (h, seed, tag)
    return {'pred': np.load(f + '.pred.npy', mmap_mode='r'), 'par': np.load(f + '.par.npy', mmap_mode='r')}


def lnZ_table(banks, idx, C, Y, ess=False):
    out, es = {}, {}
    for h, b in banks.items():
        E = lib.Evidence(b['pred'], idx, C)
        r = E.lnZ(Y, return_ess=True)
        out[h], es[h] = r[0], r[1]
        del E
    return (out, es) if ess else out


def simulate(gen_pred, idx, C, rng):
    L = np.linalg.cholesky(C)
    y = np.zeros((len(gen_pred), 14))
    y[:, idx] = gen_pred[:, idx] + rng.standard_normal((len(gen_pred), len(idx))) @ L.T
    return y


def control(s_bfo, tag):
    rng = np.random.default_rng(12345 + int(s_bfo * 10))
    idx = lib.DATASETS['D1']
    C = lib.cov(idx, s_bfo=s_bfo)
    banks = {h: load(h) for h in lib.HYPS}
    lnz = {}
    for g in lib.HYPS:
        f = lnz_path(tag, g)
        if not os.path.exists(f):
            raise SystemExit('missing ' + f)
        lnz[g] = np.load(f)
    res = {'s_bfo': s_bfo, 'hyps': lib.HYPS}
    for setname, hs in [('primary', lib.PRIMARY), ('all', lib.HYPS)]:
        cols = [lib.HYPS.index(h) for h in hs]
        cm = np.zeros((len(hs), len(hs)), int)
        for i, g in enumerate(hs):
            pick = np.argmax(lnz[g][:, cols], 1)
            for j in range(len(hs)):
                cm[i, j] = np.sum(pick == j)
        res['confusion_' + setname] = cm.tolist()
        res['accuracy_' + setname] = float(np.trace(cm) / cm.sum())
    # pairwise sign rates on primary + secondaries
    pw = {}
    for a in lib.HYPS:
        for b in lib.HYPS:
            if a >= b:
                continue
            ia, ib = lib.HYPS.index(a), lib.HYPS.index(b)
            ra = float(np.mean(lnz[a][:, ia] - lnz[a][:, ib] > 0))
            rb = float(np.mean(lnz[b][:, ib] - lnz[b][:, ia] > 0))
            pw[a + '|' + b] = dict(right_when_A=ra, right_when_B=rb, interpretable=bool(ra >= 0.8 and rb >= 0.8))
    res['pairwise'] = pw
    # calibration of 5-way posterior
    cols = [lib.HYPS.index(h) for h in lib.PRIMARY]
    P, T = [], []
    for i, g in enumerate(lib.PRIMARY):
        l = lnz[g][:, cols]
        p = np.exp(l - l.max(1, keepdims=True)); p /= p.sum(1, keepdims=True)
        P.append(p); T.append(np.eye(5)[np.full(NREAL, i)])
    P, T = np.concatenate(P).ravel(), np.concatenate(T).ravel()
    edges = np.linspace(0, 1, 11)
    cal = []
    for k in range(10):
        m = (P >= edges[k]) & (P < edges[k + 1] + (1e-9 if k == 9 else 0))
        if m.sum():
            cal.append(dict(bin=[edges[k], edges[k + 1]], n=int(m.sum()), mean_p=float(P[m].mean()), freq=float(T[m].mean())))
    res['calibration'] = cal
    qual = [c for c in cal if c['n'] >= 50]
    res['calibration_bins_qualifying'] = len(qual)
    res['calibration_pass'] = bool(all(abs(c['mean_p'] - c['freq']) <= 0.1 for c in qual))
    if len(qual) < 5:
        res['C1_status'] = 'insufficient samples (fewer than 5 calibration bins with n >= 50)'
    else:
        res['C1_status'] = 'PASS' if (res['accuracy_primary'] >= 0.4 and res['calibration_pass']) else 'FAIL'
    res['C1_pass'] = res['C1_status'] == 'PASS'
    res['NREAL'] = NREAL; res['codekey'] = CODEKEY
    json.dump(res, open('results/control_%s.json' % tag, 'w'), indent=1)
    print(json.dumps({k: res[k] for k in ['accuracy_primary', 'accuracy_all', 'calibration_pass', 'C1_pass']}), flush=True)


def gen_one(s_bfo, tag, g):
    if os.path.exists(lnz_path(tag, g)) or os.path.exists('results/lock_%s_%s' % (tag, g)):
        print('skip', tag, g, flush=True); return
    open('results/lock_%s_%s' % (tag, g), 'w').close()
    rng = np.random.default_rng(12345 + int(s_bfo * 10) + 7919 * lib.HYPS.index(g))
    idx = lib.DATASETS['D1']
    C = lib.cov(idx, s_bfo=s_bfo)
    banks = {h: load(h) for h in lib.HYPS}
    gp = np.asarray(load(g, 9)['pred'][:NREAL], np.float64)
    Y = simulate(gp, idx, C, rng)
    t = lnZ_table(banks, idx, C, Y)
    np.save(lnz_path(tag, g), np.stack([t[h] for h in lib.HYPS], 1))
    np.save(lnz_path(tag, g, 'ysim'), Y)
    print('gen', g, 'done', flush=True)


def post_table(lz, hs):
    v = np.array([lz[h] for h in hs])
    p = np.exp(v - v.max()); p /= p.sum()
    return {h: float(x) for h, x in zip(hs, p)}


def real():
    Y = lib.Y_OBS[None, :]
    out = {}
    banks1 = {h: load(h) for h in lib.HYPS}
    banks2 = {h: load(h, 2) for h in lib.HYPS}
    for ds in ['D1', 'D3', 'D4', 'D5']:
        idx = lib.DATASETS[ds]
        C = lib.cov(idx)
        lz, es = lnZ_table(banks1, idx, C, Y, ess=True)
        lz2 = lnZ_table(banks2, idx, C, Y)
        out[ds] = dict(lnZ={h: float(lz[h][0]) for h in lib.HYPS}, lnZ_seed2={h: float(lz2[h][0]) for h in lib.HYPS},
                       ESS={h: float(es[h][0]) for h in lib.HYPS},
                       post_primary=post_table({h: lz[h][0] for h in lib.HYPS}, lib.PRIMARY),
                       post_all=post_table({h: lz[h][0] for h in lib.HYPS}, lib.HYPS))
        print(ds, json.dumps(out[ds]['lnZ']), flush=True)
    # sensitivity grid on D1 and D3
    sens = []
    for ds in ['D1', 'D3']:
        idx = lib.DATASETS[ds]
        for sf in [4.3, 5.5, 7.0]:
            for sb in [20.0, 31.0, 45.0]:
                for xl in ([0.0, 30.0] if sb == 31.0 else [0.0]):
                    C = lib.cov(idx, s_bfo=sf, s_bto=sb, x_logon=xl)
                    lz = lnZ_table(banks1, idx, C, Y)
                    sens.append(dict(ds=ds, s_bfo=sf, s_bto=sb, x_logon=xl, lnZ={h: float(lz[h][0]) for h in lib.HYPS}))
        print('sens', ds, flush=True)
    out['sensitivity'] = sens
    # transient prior variants
    tv = []
    for tag in ['_A17-272_t20-180', '_A5-60_t20-180', '_A17-136_t60-300']:
        bk = dict(banks1)
        for h in ['H4', 'H4H', 'H5']:
            bk[h] = load(h, 1, tag)
        for ds in ['D1', 'D3']:
            idx = lib.DATASETS[ds]
            for sf in [4.3, 7.0]:
                C = lib.cov(idx, s_bfo=sf)
                lz = lnZ_table({h: bk[h] for h in ['H0', 'H1', 'H4', 'H4H', 'H5']}, idx, C, Y)
                tv.append(dict(variant=tag, ds=ds, s_bfo=sf, lnZ={h: float(lz[h][0]) for h in lz}))
    out['transient_variants'] = tv
    # posterior summaries and residuals, D1 and D3 primary noise
    names = ['e0', 'n0', 'psi', 'V', 'ts', 'alpha', 'phi', 'd', 'dpsi', 'vz', 'dur', 'A', 'tau']
    summ = {}
    for ds in ['D1', 'D3']:
        idx = lib.DATASETS[ds]
        C = lib.cov(idx)
        for h in lib.HYPS:
            b = banks1[h]
            E = lib.Evidence(b['pred'], idx, C)
            w = E.posterior_weights(lib.Y_OBS)
            keep = np.argsort(w)[-200000:]; keep.sort()   # top-weight subset (memory); weights renormalised
            w = w[keep] / w[keep].sum()
            par = np.asarray(b['par'][keep], np.float64)
            pred = np.asarray(b['pred'][keep], np.float64)
            pm = w @ pred
            q = {}
            for k, nm in enumerate(names):
                o = np.argsort(par[:, k]); cw = np.cumsum(w[o])
                q[nm] = [float(par[o, k][np.searchsorted(cw, x)]) for x in (0.05, 0.5, 0.95)]
            best = int(np.argmax(w))
            Linv = np.linalg.inv(E.L)
            chi2_best = float(np.sum((Linv @ (lib.Y_OBS[idx] - pred[best, idx])) ** 2))
            summ[ds + ':' + h] = dict(quantiles=q, post_mean_pred={lib.LABELS[k % 7] + (' BFO' if k < 7 else ' BTO'): float(pm[k]) for k in idx},
                                      chi2_best=chi2_best, ndata=len(idx))
            del E
    out['posteriors'] = summ
    # D2: transient shape check (posterior predictive), H4 and H4H
    idx = lib.DATASETS['D2']
    C = lib.cov(idx)
    Linv = np.linalg.inv(np.linalg.cholesky(C))
    rng = np.random.default_rng(7)
    d2 = {}
    for h in ['H4', 'H4H', 'H5']:
        b = banks1[h]
        E = lib.Evidence(b['pred'], idx, C)
        w = E.posterior_weights(lib.Y_OBS)
        keep = np.argsort(w)[-200000:]; keep.sort()
        w = w[keep] / w[keep].sum()
        pred = np.asarray(b['pred'][keep], np.float64)
        draw = rng.choice(len(w), 4000, p=w)
        mu = pred[draw][:, idx]
        rep = mu + rng.standard_normal(mu.shape) @ np.linalg.cholesky(C).T
        d_obs = np.sum(((lib.Y_OBS[idx] - mu) @ Linv.T) ** 2, 1)
        d_rep = np.sum(((rep - mu) @ Linv.T) ** 2, 1)
        best = int(np.argmax(w))
        d2[h] = dict(ppp=float(np.mean(d_rep >= d_obs)), chi2_best=float(np.sum((Linv @ (lib.Y_OBS[idx] - pred[best, idx])) ** 2)),
                     ndata=len(idx), best_pred_BFO=[float(pred[best, k]) for k in idx if k < 7])
        del E
    out['D2_shape'] = d2
    json.dump(out, open('results/real.json', 'w'), indent=1)
    print('real done', flush=True)


if __name__ == '__main__' and STAGE.startswith('gen:'):
    _, sb, g = STAGE.split(':')
    gen_one(float(sb), 's7' if float(sb) == 7.0 else 's43', g)
    sys.exit(0)

if __name__ == '__main__':
    if STAGE in ('c7', 'all'):
        control(7.0, 's7')
    if STAGE in ('c43', 'all'):
        control(4.3, 's43')
    if STAGE in ('real', 'all'):
        real()
