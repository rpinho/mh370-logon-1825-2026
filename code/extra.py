"""Post-run extras: H3 two-bank combination (freeze stability rule), H3V climb/descent split, H1 start-time split,
and how often H0 synthetic data give a Bayes factor as large as the real one."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # works under python -I
import json, numpy as np, lib
from analysis import load, lnz_path
r = json.load(open('results/real.json'))
out = {}
for ds in ['D1', 'D3']:
    a, b = r[ds]['lnZ']['H3'], r[ds]['lnZ_seed2']['H3']
    out[ds + '_H3_combined_2e6'] = float(np.logaddexp(a, b) - np.log(2))
names = ['e0','n0','psi','V','ts','alpha','phi','d','dpsi','vz','dur','A','tau']
for ds in ['D1', 'D3']:
    idx = lib.DATASETS[ds]; C = lib.cov(idx)
    for h, k, cut, lab in [('H3V', 'vz', 0.0, 'P(climb)'), ('H1', 'ts', float(lib.T0), 'P(offset starts before 18:25:27)')]:
        bk = load(h); E = lib.Evidence(bk['pred'], idx, C); w = E.posterior_weights(lib.Y_OBS)
        x = np.asarray(bk['par'][:, names.index(k)], np.float64)
        out['%s_%s_%s' % (ds, h, lab)] = float(w[x > cut].sum()) if h == 'H3V' else float(w[x < cut].sum())
        if h == 'H3V':
            o = np.argsort(x); cw = np.cumsum(w[o])
            out['%s_H3V_vz_ms_q05_50_95' % ds] = [float(x[o][np.searchsorted(cw, q)] * 1000) for q in (0.05, 0.5, 0.95)]
            dur = np.asarray(bk['par'][:, names.index('dur')], np.float64); o = np.argsort(dur); cw = np.cumsum(w[o])
            out['%s_H3V_dur_s_q05_50_95' % ds] = [float(dur[o][np.searchsorted(cw, q)]) for q in (0.05, 0.5, 0.95)]
        if h == 'H1':
            d = np.asarray(bk['par'][:, names.index('d')], np.float64) / lib.NM; o = np.argsort(d); cw = np.cumsum(w[o])
            out['%s_H1_offset_NM_q05_50_95' % ds] = [float(d[o][np.searchsorted(cw, q)]) for q in (0.05, 0.5, 0.95)]
H = lib.HYPS
for tag in ['s7', 's43']:
    l = np.load(lnz_path(tag, 'H0'))
    alt = np.max(l[:, [H.index(h) for h in lib.PRIMARY if h != 'H0']], 1) - l[:, H.index('H0')]
    out[tag + '_H0gen_max_lnB_alt_vs_H0'] = dict(max=float(alt.max()), q99=float(np.quantile(alt, 0.99)), frac_ge_10=float(np.mean(alt >= 10)))
    for g in ['H1', 'H4']:
        l = np.load(lnz_path(tag, g))
        d = l[:, H.index('H1')] - l[:, H.index('H4')]
        out['%s_gen%s_frac_|lnB(H1:H4)|<1.6' % (tag, g)] = float(np.mean(np.abs(d) < 1.6))
json.dump(out, open('results/extra.json', 'w'), indent=1)
print(json.dumps(out, indent=1))
