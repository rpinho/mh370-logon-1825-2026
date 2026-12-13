"""Posterior summaries quoted in RESULT §1 (D1, frozen noise, seed-1 bank): H2 turn angle, H3V vertical rate and duration.
-> results/turn_climb.json"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import lib
from analysis import load
idx = lib.DATASETS['D1']
def q(x, w):
    o = np.argsort(x); c = np.cumsum(w[o]) / w.sum()
    return [float(x[o][min(np.searchsorted(c, p), len(x) - 1)]) for p in (.05, .5, .95)]
out = {}
for h in ['H2', 'H3V']:
    b = load(h); w = lib.Evidence(b['pred'], idx, lib.cov(idx)).posterior_weights(lib.Y_OBS); w = w / w.sum()
    if h == 'H2':
        x = np.asarray(b['par'][:, 8], float)
        out['H2_dpsi_deg_q05_50_95'] = q(x, w); out['H2_P_right_turn'] = float(w[x > 0].sum())
        out['H2_P_abs_gt_100'] = float(w[np.abs(x) > 100].sum())
    else:
        x = np.asarray(b['par'][:, 9], float) * 1000; d = np.asarray(b['par'][:, 10], float)
        out['H3V_vz_mps_q05_50_95'] = q(x, w); out['H3V_P_climb'] = float(w[x > 0].sum()); out['H3V_dur_s_q05_50_95'] = q(d, w)
json.dump(out, open('results/turn_climb.json', 'w'), indent=1); print(out)
