"""Literal frozen pair decisions (FREEZE.md rule): ln B on D1 at the frozen noise (replicated IS values) with the 7 Hz
C1 sign rates; only pairs passing the 80%/80% rule are read. -> results/pair_decisions.json and .md"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib
c = json.load(open('results/control_s7.json'))['pairwise']
s = json.load(open('results/isrep_summary.json'))
m = json.load(open('results/matched_controls.json'))
m.setdefault('D1_7_62', {'pairwise': {}})
H = lib.HYPS
C7 = json.load(open('results/control_s7.json'))
n1 = C7.get('NREAL') or int(sum(C7['confusion_primary'][0]))
st = C7.get('C1_status', 'PASS' if C7.get('C1_pass') else 'FAIL')
n2 = m.get('D1_7_62', {}).get('n_per_generator', 'n/a')
head = ['C1 status at 7 Hz: %s (n = %s per generator). Matched controls: n = %s per generator.' % (st, n1, n2)]
if st != 'PASS':
    head.append('C1 status is not PASS, so the decisions below are provisional (reduced or failed run).')
rows, md = [], head + ['', '| pair A vs B | ln B(A:B), D1 frozen noise | C1 sign rate A / B (7 Hz) | frozen decision | D1 at 62 µs on the request: ln B | matched control at 62 µs |', '|---|---|---|---|---|---|']
for i, a in enumerate(H):
    for b in H[i + 1:]:
        k = a + '|' + b if a + '|' + b in c else b + '|' + a
        r = c[k]
        ra, rb = (r['right_when_A'], r['right_when_B']) if k.startswith(a) else (r['right_when_B'], r['right_when_A'])
        if not all(h in s.get(k2, {}) for k2 in ('D1_7_31', 'D1_7_62') for h in (a, b)):
            print('skip %s/%s: IS entries missing (reduced IS_JOBS run)' % (a, b)); continue
        A, B = s['D1_7_31'][a], s['D1_7_31'][b]
        d = A['lnZ'] - B['lnZ']; se = (A['se_lnZ'] ** 2 + B['se_lnZ'] ** 2) ** 0.5
        A6, B6 = s['D1_7_62'][a], s['D1_7_62'][b]; d6 = A6['lnZ'] - B6['lnZ']
        mk = None
        for kk in (a + '|' + b, b + '|' + a):
            if kk in m['D1_7_62']['pairwise']:
                v = m['D1_7_62']['pairwise'][kk]
                mk = (v['right_when_A'], v['right_when_B']) if kk.startswith(a) else (v['right_when_B'], v['right_when_A'])
                mi = v['interpretable']
        dec = 'interpretable' if r['interpretable'] else 'not interpretable (empirical rule fails)'
        rows.append(dict(A=a, B=b, lnB=d, se=se, rate_A=ra, rate_B=rb, interpretable=r['interpretable'], lnB_62=d6,
                         matched62=None if mk is None else dict(rate_A=mk[0], rate_B=mk[1], interpretable=mi)))
        md.append('| %s vs %s | %+.1f ± %.2f | %.1f%% / %.1f%% | %s | %+.1f | %s |' % (
            a, b, d, se, 100 * ra, 100 * rb, dec, d6,
            'not run' if mk is None else '%.1f%% / %.1f%%, %s' % (100 * mk[0], 100 * mk[1], 'passes' if mi else 'fails')))
json.dump(dict(C1_status=st, NREAL=n1, NREAL_matched=n2, pairs=rows), open('results/pair_decisions.json', 'w'), indent=1)
open('results/pair_decisions.md', 'w').write('\n'.join(md) + '\n')
print('\n'.join(md))
