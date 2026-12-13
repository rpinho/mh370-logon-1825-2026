"""Post-hoc sensitivity (added after reading the DSTG book, Davey et al. 2016 §5.2-5.3): the 18:25:27 log-on request is an
R600 message, for which DSTG's empirical BTO sigma is 62 us (R1200: 29 us); DSTG also gives the BFO bias a 25 Hz prior sd.
Not part of the frozen analysis; reported as a sensitivity."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # works under python -I
import json, numpy as np, lib
from analysis import load
H = lib.HYPS
X62 = float(np.sqrt(62.0 ** 2 - 31.0 ** 2))
rows = []
for ds in ['D1', 'D3']:
    idx = lib.DATASETS[ds]
    for sf in [4.3, 7.0]:
        for lab, kw in [('R600 log-on BTO sigma 62 us', dict(x_logon=X62)),
                        ('BFO common bias sd 25 Hz', dict(c_bfo=25.0)),
                        ('both', dict(x_logon=X62, c_bfo=25.0))]:
            C = lib.cov(idx, s_bfo=sf, **kw)
            lz = {h: float(lib.Evidence(load(h)['pred'], idx, C).lnZ(lib.Y_OBS[None, :])[0]) for h in H}
            rows.append(dict(ds=ds, s_bfo=sf, variant=lab, lnZ=lz, lnB_vs_H4={h: lz[h] - lz['H4'] for h in H}))
            print(ds, sf, lab, ' '.join('%s %+.1f' % (h, lz[h] - lz['H4']) for h in H), flush=True)
json.dump(rows, open('results/posthoc_dstg.json', 'w'), indent=1)
