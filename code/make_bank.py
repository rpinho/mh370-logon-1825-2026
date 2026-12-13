"""Build a prior bank: python make_bank.py H SEED N [Alo Ahi taulo tauhi] -> banks/H_sSEED[_var].{pred,par}.npy"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # works under python -I
import numpy as np
import lib
h, seed, n = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
kw, tag = {}, ''
if len(sys.argv) > 4:
    a0, a1, t0, t1 = map(float, sys.argv[4:8]); kw = dict(tr_A=(a0, a1), tr_tau=(t0, t1)); tag = '_A%g-%g_t%g-%g' % (a0, a1, t0, t1)
rng = np.random.default_rng(seed * 1000 + lib.HYPS.index(h))
preds, pars = [], []
for s in range(0, n, 200000):
    m = min(200000, n - s)
    p = lib.draw_prior(h, m, rng, **kw)
    preds.append(lib.predict_analytic(p).astype(np.float32))
    pars.append(np.stack([p[k] for k in ['e0','n0','psi','V','ts','alpha','phi','d','dpsi','vz','dur','A','tau']], 1).astype(np.float32))
os.makedirs('banks', exist_ok=True)
np.save('banks/%s_s%d%s.par.npy' % (h, seed, tag), np.concatenate(pars))
np.save('banks/%s_s%d%s.tmp.npy' % (h, seed, tag), np.concatenate(preds))
os.replace('banks/%s_s%d%s.tmp.npy' % (h, seed, tag), 'banks/%s_s%d%s.pred.npy' % (h, seed, tag))  # pred last, atomically
print('done', h, seed, tag)
