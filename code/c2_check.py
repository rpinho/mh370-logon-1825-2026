"""C2: forward model at 18:25:27 with Ashton Table 9 route values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # works under python -I
import numpy as np, json
from lib import M
t = float(M.hms(18, 25, 27)); v = 800 / 3600.0; trk = np.radians(300)
p = M.bfo_pred(np.array(t), np.array(6.9), np.array(95.8), np.array(v*np.sin(trk)), np.array(v*np.cos(trk)), parts=True)
bto = float(M.bto_pred(np.array(t), np.array(6.9), np.array(95.8)))
ref = dict(total=141, up_air=575, comp=-556, down=-37, up_sat=-1)
out = {k: float(p[k]) for k in ref}; out['bto'] = bto
ok = abs(out['total'] - 141) <= 2 and all(abs(out[k] - ref[k]) <= 3 for k in ['up_air', 'comp', 'down', 'up_sat']) and abs(bto - 12520) <= 93
out['pass'] = bool(ok)
print(json.dumps(out, indent=1)); json.dump(out, open('results/c2_result.json', 'w'), indent=1)
assert ok, 'C2 FAILED'
