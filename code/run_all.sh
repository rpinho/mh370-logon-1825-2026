#!/usr/bin/env bash
# Reproduce everything from the repository root:   bash code/run_all.sh
# Env: PY (python with numpy, scipy), JOBS (parallel jobs), NREAL (C1 realisations per generator; frozen 500),
#      NREAL_MATCHED (matched-control realisations; 200 used), IS_R / IS_N (importance-sampling replicates x draws; 4 x 200000),
#      IS_JOBS (file of "SETTING HYP" lines to run; default all).
# Banks (prior draws, ~2.5 GB) are regenerated here, not shipped. Memory per job < 0.5 GB.
# Gates: the forward-model tests, C2 and the integrator check abort the run on failure; the C1 status
# (PASS / FAIL / insufficient samples) is recorded in results/control_*.json and results/run_meta.json.
set -euo pipefail
cd "$(dirname "$0")/.."
PY=${PY:-python3}
JOBS=${JOBS:-4}
export NREAL=${NREAL:-500}
export NREAL_MATCHED=${NREAL_MATCHED:-200}
IS_R=${IS_R:-4}; IS_N=${IS_N:-200000}
# FRESH=1 forces full recomputation: the shipped results/ (and any banks/) are moved aside, never deleted, and every stage
# starts from empty outputs. Without FRESH=1, stages skip outputs that already exist (including the shipped ones), so a
# plain run on a checkout REUSES the shipped importance-sampling, diagnostic-grid and matched-control files.
if [ "${FRESH:-0}" = 1 ]; then
  stamp=$(date +%Y%m%d%H%M%S)
  [ -d results ] && mv results "results_prev_$stamp"
  [ -d banks ] && mv banks "banks_prev_$stamp"
fi
mkdir -p banks results

$PY -I -c "
import json, platform, sys, datetime, numpy, scipy
json.dump(dict(started=datetime.datetime.now(datetime.timezone.utc).isoformat(), python=sys.version, numpy=numpy.__version__,
               scipy=scipy.__version__, platform=platform.platform(), NREAL=$NREAL, NREAL_MATCHED=$NREAL_MATCHED,
               IS_R=$IS_R, IS_N=$IS_N), open('results/run_meta.json', 'w'), indent=1)"

echo "== C1 forward-model tests (Ashton Tables 3 and 9), unchanged lane test"
$PY -I -c "import sys; sys.path.insert(0, 'code'); import test_c1 as t; t.test_gate_path(); t.test_bias(); t.test_table9(); print('C1 forward model PASS')"
echo "== C2 18:25:27 row";            $PY -I code/c2_check.py
echo "== analytic vs 1-s integrator"; $PY -I code/test_predict.py

# Each parallel stage skips finished outputs, so it is retried (RETRIES, default 3) when jobs on a shared machine are killed.
# RETRIES (default 3) and RETRY_SLEEP seconds (default 0) can be raised on a loaded machine.
retry() { local n=${RETRIES:-3} i; for ((i = 1; i <= n; i++)); do "$@" && return 0; echo "(stage retry $i/$n)"; sleep "${RETRY_SLEEP:-0}"; done; "$@"; }

banks_stage() {
{
  for h in H0 H1 H2 H3 H4 H3V H4H H5; do echo "$h 1 1000000"; echo "$h 2 1000000"; echo "$h 9 3000"; done
  for h in H4 H4H H5; do echo "$h 1 1000000 17 272 20 180"; echo "$h 1 1000000 5 60 20 180"; echo "$h 1 1000000 17 136 60 300"; done
} | while read -r a b c d e f g; do
  f1="banks/${a}_s${b}$( [ -n "${d:-}" ] && printf '_A%s-%s_t%s-%s' "$d" "$e" "$f" "$g" ).pred.npy"
  [ -f "$f1" ] || echo "$a $b $c ${d:-} ${e:-} ${f:-} ${g:-}"
done | sed 's/ *$//' | xargs -P "$JOBS" -L 1 $PY -I code/make_bank.py   # trailing blanks would make xargs -L join lines
}
echo "== prior banks"; retry banks_stage

echo "== confusion-matrix controls (NREAL=$NREAL per generator; cache keyed by NREAL and code hash)"
rm_locks() { $PY -I -c "import glob, os; [os.remove(f) for f in glob.glob('results/lock_*')]"; }
c1_stage() { rm_locks; for s in 7.0 4.3; do for g in H0 H1 H2 H3 H4 H3V H4H H5; do echo "gen:$s:$g"; done; done \
  | xargs -P "$JOBS" -I{} $PY -I code/analysis.py {}; }
retry c1_stage
retry $PY -I code/analysis.py c7
retry $PY -I code/analysis.py c43

echo "== real data (frozen grid, prior-bank evidence)"; retry $PY -I code/analysis.py real
echo "== extras"; retry $PY -I code/extra.py
echo "== post-hoc DSTG noise"; retry $PY -I code/posthoc.py
echo "== diagnostics"; retry $PY -I code/diag.py

echo "== replicated importance sampling (IS_R=$IS_R x IS_N=$IS_N)"
is_stage() {
if [ -n "${IS_JOBS:-}" ]; then cat "$IS_JOBS"; else
  $PY -I -c "import sys; sys.path.insert(0, 'code'); import isrep, lib
for s in isrep.SETTINGS:
    for h in lib.HYPS: print(s, h)"; fi | while read -r s h; do
  [ -f "results/isrep/${s}__${h}.json" ] || echo "$s $h"; done \
  | xargs -P "$JOBS" -L 1 sh -c '"$0" -I code/isrep.py "$1" "$2" '"$IS_R $IS_N" "$PY"
}
retry is_stage
retry $PY -I code/summ_isrep.py

echo "== matched separability controls (NREAL_MATCHED=$NREAL_MATCHED)"
m_stage() {
$PY -I -c "import sys; sys.path.insert(0, 'code'); import matched
for s in matched.SETTINGS:
    for g in matched.GENS: print(s, g)" | while read -r s g; do
  [ -f "results/matched/${s}__${g}__n${NREAL_MATCHED}.npy" ] || echo "$s $g"; done \
  | xargs -P "$JOBS" -L 1 sh -c '"$0" -I code/matched.py gen "$1" "$2"' "$PY"
}
retry m_stage
retry $PY -I code/matched.py combine
echo "== frozen pair decisions and quoted posterior summaries"
retry $PY -I code/pairs.py
retry $PY -I code/turn_climb.py
$PY -I -c "
import json
m = json.load(open('results/run_meta.json'))
for t in ('s7', 's43'):
    c = json.load(open('results/control_%s.json' % t)); m['C1_status_' + t] = c.get('C1_status'); m['codekey'] = c.get('codekey')
m['fresh'] = '${FRESH:-0}' == '1'
json.dump(m, open('results/run_meta.json', 'w'), indent=1)
print('C1 status:', m['C1_status_s7'], '(7 Hz)', m['C1_status_s43'], '(4.3 Hz)')"
echo "done: results/*.json"
