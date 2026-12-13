"""Diagnostics requested by referee R1 (NON-FATAL 4-5): bank stability across the frozen sensitivity grid, achieved vs target
offset, D2 fitted amplitude, conditional separability counts, H0 false-alarm tail over all alternatives.
-> results/diag.json"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import lib
from analysis import load, lnz_path

H = lib.HYPS
out = {}
NAMES = ['e0', 'n0', 'psi', 'V', 'ts', 'alpha', 'phi', 'd', 'dpsi', 'vz', 'dur', 'A', 'tau']

# 1. two-bank stability and ESS over the frozen sensitivity grid (D1, D3)
# the grid is cached in results/diag_grid.json (depends only on the banks); delete it to recompute
grid = json.load(open('results/diag_grid.json')) if os.path.exists('results/diag_grid.json') else []
for ds in ([] if grid else ['D1', 'D3']):
    idx = lib.DATASETS[ds]
    for sf in [4.3, 5.5, 7.0]:
        for sb in [20.0, 31.0, 45.0]:
            for xl in ([0.0, 30.0] if sb == 31.0 else [0.0]):
                C = lib.cov(idx, s_bfo=sf, s_bto=sb, x_logon=xl)
                row = dict(ds=ds, s_bfo=sf, s_bto=sb, x_logon=xl, lnZ1={}, lnZ2={}, ess1={})
                for h in H:
                    z1, e1 = lib.Evidence(load(h, 1)['pred'], idx, C).lnZ(lib.Y_OBS[None, :], return_ess=True)
                    z2 = lib.Evidence(load(h, 2)['pred'], idx, C).lnZ(lib.Y_OBS[None, :])
                    row['lnZ1'][h], row['lnZ2'][h], row['ess1'][h] = float(z1[0]), float(z2[0]), float(e1[0])
                row['unresolved'] = [h for h in H if abs(row['lnZ1'][h] - row['lnZ2'][h]) > 0.3 or row['ess1'][h] < 100]
                grid.append(row)
                print(ds, sf, sb, xl, 'unresolved:', row['unresolved'], flush=True)
json.dump(grid, open('results/diag_grid.json', 'w'))
out['bank_stability_grid'] = grid

# 2. achieved vs target offset under H1 (D1 and D3, frozen noise)
for ds in ['D1', 'D3']:
    idx = lib.DATASETS[ds]
    E = lib.Evidence(load('H1')['pred'], idx, lib.cov(idx))
    w = E.posterior_weights(lib.Y_OBS)
    keep = np.sort(np.argsort(w)[-200000:])  # top-weight subset (memory); omitted mass reported below
    w = w[keep] / w[keep].sum()
    par = np.asarray(load('H1')['par'][keep], np.float64)
    p = {k: par[:, i] for i, k in enumerate(NAMES)}
    p['kind'] = 'H1'
    V = p['V']
    om = np.degrees(lib.G * np.tan(np.radians(p['phi'])) / V)
    R = V / np.radians(om)
    a = p['alpha'].copy()
    lat_turns = 2 * R * (1 - np.cos(np.radians(a)))
    short = lat_turns >= p['d']
    a_ach = np.where(short, np.degrees(np.arccos(np.clip(1 - p['d'] / (2 * R), -1, 1))), a)
    TL = np.where(short, 0.0, (p['d'] - lat_turns) / (V * np.sin(np.radians(a_ach))))
    t_done = p['ts'] + 2 * a_ach / om + TL
    complete = t_done <= lib.T_END
    # cross-track displacement reached at 18:28:15
    segs = lib._profile(p)
    tau = np.clip(lib.T_END - p['ts'], 0, None)
    de = np.zeros(len(V)); dn = np.zeros(len(V)); hh = np.zeros(len(V)); used = np.zeros(len(V))
    ue0, un0 = lib._u(p['psi'])
    for rate, T in segs:
        dur = np.clip(np.minimum(T, tau - used), 0, None)
        si, co = lib._seg_int(p['psi'], hh, rate, dur)
        de += V * (si - ue0 * dur); dn += V * (co - un0 * dur); hh = hh + rate * dur; used += dur
    rest = np.clip(tau - used, 0, None)
    si, co = lib._seg_int(p['psi'], hh, 0 * V, rest)
    de += V * (si - ue0 * rest); dn += V * (co - un0 * rest)
    xt = (de * np.cos(np.radians(p['psi'])) - dn * np.sin(np.radians(p['psi']))) / lib.NM

    def q(x):
        o = np.argsort(x); cw = np.cumsum(w[o])
        return [float(x[o][np.searchsorted(cw, v)]) for v in (0.05, 0.5, 0.95)]
    out[ds + '_H1'] = dict(P_complete_by_181815=float(w[complete].sum()), target_NM=q(p['d'] / lib.NM),
                           achieved_crosstrack_NM_at_181815=q(xt), requested_alpha=q(p['alpha']), achieved_alpha=q(a_ach),
                           manoeuvre_duration_s_mean=float(w @ (t_done - p['ts'])))
    print(ds, out[ds + '_H1'], flush=True)

# 3. D2 fitted transient amplitude (H4, H5) and omitted mass of the top-200k summaries
idx = lib.DATASETS['D2']
for h in ['H4', 'H5']:
    E = lib.Evidence(load(h)['pred'], idx, lib.cov(idx))
    w = E.posterior_weights(lib.Y_OBS)
    A = np.asarray(load(h)['par'][:, NAMES.index('A')], np.float64)
    del E
    o = np.argsort(A); cw = np.cumsum(w[o])
    out['D2_' + h + '_A_q05_50_95'] = [float(A[o][np.searchsorted(cw, v)]) for v in (0.05, 0.5, 0.95)]
    out['D2_' + h + '_A_best'] = float(A[np.argmax(w)])
for ds in ['D1', 'D3']:
    idx = lib.DATASETS[ds]
    out['top200k_omitted_mass_' + ds] = {}
    for h in H:
        w = lib.Evidence(load(h)['pred'], idx, lib.cov(idx)).posterior_weights(lib.Y_OBS)
        out['top200k_omitted_mass_' + ds][h] = float(1 - np.sort(w)[-200000:].sum())

# 4. conditional separability (post hoc; selection rule: mean BFO of 18:27 bursts minus mean of 18:28 bursts > 20 Hz)
cond = {}
for tag in ['s7', 's43']:
    for g in ['H1', 'H4', 'H5', 'H2', 'H3V', 'H0']:
        Y = np.load(lnz_path(tag, g, 'ysim')); l = np.load(lnz_path(tag, g))
        m = (Y[:, [2, 3, 4]].mean(1) - Y[:, [5, 6]].mean(1)) > 20
        d = l[m, H.index('H1')] - l[m, H.index('H4')]
        cond['%s_%s' % (tag, g)] = dict(n_selected=int(m.sum()), n_total=int(len(m)),
                                        n_lnB_H1_H4_positive=int(np.sum(d > 0)),
                                        median_abs_lnB=float(np.median(np.abs(d))) if m.sum() else None)
out['conditional_separability_posthoc'] = cond

# 5. H0 false-alarm tail over all seven alternatives (exploratory, one-sided)
for tag in ['s7', 's43']:
    l = np.load(lnz_path(tag, 'H0'))
    alt = np.max(np.delete(l, H.index('H0'), 1), 1) - l[:, H.index('H0')]
    out[tag + '_H0gen_max_lnB_any_alt'] = dict(max=float(alt.max()), n=int(len(alt)), n_ge_9=int(np.sum(alt >= 9)))
json.dump(out, open('results/diag.json', 'w'), indent=1)
print('diag done')
