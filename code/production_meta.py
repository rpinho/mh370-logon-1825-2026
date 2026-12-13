"""Write results/production_meta.json: what is and is not on record for the SHIPPED results (produced in the author's
working directory before the runner was hardened). Counts and the C1 status are recomputed here from the shipped files with
the same rule analysis.py now applies. Run from the repository root on the shipped results only."""
import json, glob, os, platform, sys
import numpy as np, scipy
out = dict(note='The shipped results/ were produced by the working-directory versions of these scripts on 2026-12-13 '
                '(same model.py, lib.py likelihood and seeds; before the cache keys, gates and run_meta.json were added). '
                'No run_meta.json, code hash or C1_status field was written at production time; the fields below are '
                'reconstructed from the shipped files.',
           environment_at_revision=dict(python=sys.version.split()[0], numpy=np.__version__, scipy=scipy.__version__,
                                        platform=platform.platform()),
           environment_note='Same interpreter environment as production (one virtualenv was used throughout); versions read at revision time.')
for tag in ('s7', 's43'):
    c = json.load(open('results/control_%s.json' % tag))
    n = int(sum(c['confusion_primary'][0]))
    qual = [b for b in c['calibration'] if b['n'] >= 50]
    maxdev = max(abs(b['mean_p'] - b['freq']) for b in qual)
    st = 'insufficient samples' if len(qual) < 5 else ('PASS' if c['accuracy_primary'] >= 0.4 and maxdev <= 0.1 else 'FAIL')
    out['C1_' + tag] = dict(NREAL=n, calibration_bins_n_ge_50=len(qual), max_calibration_deviation=maxdev,
                            accuracy_primary=c['accuracy_primary'], C1_status_reconstructed=st)
m = json.load(open('results/matched_controls.json'))
out['matched'] = {s: m[s]['n_per_generator'] for s in m}
r = [json.load(open(f)) for f in glob.glob('results/isrep/*.json')]
out['isrep'] = dict(n_files=len(r), replicates=sorted({len(x['lnZ_reps']) for x in r}),
                    draws_per_replicate=sorted({x.get('N', x.get('n_draws')) for x in r if x.get('N', x.get('n_draws'))}))
out['estimators'] = dict(real_json='prior-bank Monte Carlo (10^6 draws, seed 1; seed 2 as check); posterior summaries in real.json are bank outputs',
                         isrep='replicated adaptive defensive importance sampling; used for all headline ln B',
                         controls='prior-bank evidence (C1 and matched controls)')
out['missing_records'] = ['run_meta.json for the production run', 'historical 100-run timing test outputs',
                          'importance weights (only pooled ln Z, replicate ln Z, SE and ESS are shipped)']
json.dump(out, open('results/production_meta.json', 'w'), indent=1)
print(json.dumps(out, indent=1))
