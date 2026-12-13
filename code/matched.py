"""Matched separability controls at the revised noise models (amendment A7, response to referee R1 FATAL 2).
Same generator draws (seed-9 banks) and estimator banks (seed 1) as C1, but simulated and fitted with the revised covariance.
Usage: python matched.py gen SETTING G      -> results/matched/SETTING__G.npy  (NREAL x 8 ln Z)
       python matched.py combine            -> results/matched_controls.json
"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import lib
from analysis import load, lnZ_table, simulate

NREAL = int(os.environ.get('NREAL_MATCHED', '200'))
X62 = float(np.sqrt(62 ** 2 - 31 ** 2))
SETTINGS = {
    'D1_7_62': ('D1', dict(s_bfo=7.0, x_logon=X62)),
    'D1_7_62_r75': ('D1', dict(s_bfo=7.0, x_logon=X62, rho=0.75)),
    'D3_7_62_b25': ('D3', dict(s_bfo=7.0, x_logon=X62, c_bfo=25.0)),
}
GENS = ['H0', 'H1', 'H2', 'H3', 'H4', 'H3V']


def gen(setting, g):
    ds, ck = SETTINGS[setting]
    idx = lib.DATASETS[ds]
    C = lib.cov(idx, **ck)
    rng = np.random.default_rng([4242, list(SETTINGS).index(setting), lib.HYPS.index(g)])
    gp = np.asarray(load(g, 9)['pred'][:NREAL], np.float64)
    Y = simulate(gp, idx, C, rng)
    t = lnZ_table({h: load(h) for h in lib.HYPS}, idx, C, Y)
    os.makedirs('results/matched', exist_ok=True)
    np.save('results/matched/%s__%s__n%d.npy' % (setting, g, NREAL), np.stack([t[h] for h in lib.HYPS], 1))
    print(setting, g, 'done', flush=True)


def combine():
    H = lib.HYPS
    out = {}
    for s in SETTINGS:
        L = {g: np.load('results/matched/%s__%s__n%d.npy' % (s, g, NREAL)) for g in GENS}
        pw = {}
        for i, a in enumerate(GENS):
            for b in GENS[i + 1:]:
                ia, ib = H.index(a), H.index(b)
                ra = float(np.mean(L[a][:, ia] > L[a][:, ib])); rb = float(np.mean(L[b][:, ib] > L[b][:, ia]))
                pw[a + '|' + b] = dict(right_when_A=ra, right_when_B=rb, n=NREAL, interpretable=bool(ra >= 0.8 and rb >= 0.8))
        cols = [H.index(h) for h in lib.PRIMARY]
        cm = [[int(np.sum(np.argmax(L[g][:, cols], 1) == j)) for j in range(5)] for g in lib.PRIMARY]
        out[s] = dict(cov=SETTINGS[s][1], data=SETTINGS[s][0], n_per_generator=NREAL, pairwise=pw, confusion_primary=cm,
                      accuracy_primary=float(np.trace(np.array(cm)) / np.sum(cm)))
    json.dump(out, open('results/matched_controls.json', 'w'), indent=1)
    for s in out:
        print(s, 'acc %.3f' % out[s]['accuracy_primary'],
              {k: (round(v['right_when_A'], 2), round(v['right_when_B'], 2), v['interpretable']) for k, v in out[s]['pairwise'].items()})


if __name__ == '__main__':
    if sys.argv[1] == 'gen':
        gen(sys.argv[2], sys.argv[3])
    else:
        combine()
