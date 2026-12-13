"""Summarise results/isrep/*.json into results/isrep_summary.json and a markdown table (ln Z relative to H4, with SE and ESS).
Each cell is the contrast ln Z(H) - ln Z(H4) with SE = sqrt(se_H^2 + se_H4^2) over 4 replicates (3 d.o.f. each).
A contrast is 'resolved' if that combined SE <= 0.1 and both pooled ESS >= 200; otherwise it is shown in brackets.
H4 is the reference (0 by definition). SEs below 0.005 are printed as <0.005."""
import os, sys, json, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import lib

rows = {}
for f in glob.glob('results/isrep/*.json'):
    r = json.load(open(f))
    rows.setdefault(r['setting'], {})[r['hyp']] = r
order = ['D1_7_31', 'D3_7_31', 'D1_43_31', 'D3_43_31', 'D1_7_62', 'D1_43_62', 'D3_7_62', 'D1_7_62_b25', 'D3_7_62_b25',
         'D1_7_31_r75', 'D1_7_62_r75', 'D3_7_62_b25_r75', 'D1_7_31_wide', 'D1_7_62_wide', 'D1ack_7_31', 'D1ack_7_62']
summ = {}
lines = ['| setting | ' + ' | '.join(lib.HYPS) + ' | min ESS |', '|' + '---|' * (len(lib.HYPS) + 2)]
for s in order:
    if s not in rows or 'H4' not in rows[s]:
        continue
    ref = rows[s]['H4']
    summ[s] = {}
    cells = []
    for h in lib.HYPS:
        if h not in rows[s]:
            cells.append('n/a'); continue
        r = rows[s][h]
        if h == 'H4':
            summ[s][h] = dict(lnB_vs_H4=0.0, se=0.0, lnZ=r['lnZ'], se_lnZ=r['se'], ess=r['ess'], resolved=True, reference=True)
            cells.append('0 (ref.)'); continue
        d = r['lnZ'] - ref['lnZ']
        se = float(np.hypot(r['se'], ref['se']))
        ok = se <= 0.1 and min(r['ess'], ref['ess']) >= 200
        summ[s][h] = dict(lnB_vs_H4=d, se=se, lnZ=r['lnZ'], se_lnZ=r['se'], ess=r['ess'], resolved=bool(ok))
        t = '%+.1f ± %s' % (d, '<0.005' if se < 0.005 else '%.2f' % se)
        cells.append(t if ok else '[%s]' % t)
    lines.append('| %s | %s | %.0f |' % (s, ' | '.join(cells), min(rows[s][h]['ess'] for h in rows[s])))
json.dump(summ, open('results/isrep_summary.json', 'w'), indent=1)
open('results/isrep_table.md', 'w').write('\n'.join(lines) + '\n')
print('\n'.join(lines))
