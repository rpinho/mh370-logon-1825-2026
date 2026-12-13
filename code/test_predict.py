"""Check the analytic trajectory against the 1-s numerical integrator (lib.predict)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # works under python -I
import numpy as np, lib, time
rng = np.random.default_rng(3)
for h in lib.HYPS:
    p = lib.draw_prior(h, 3000, rng)
    a = lib.predict(p); t = time.time(); b = lib.predict_analytic(p); dt = time.time() - t
    d = np.abs(a - b)
    print(h, 'max |dBFO| %.3f Hz  max |dBTO| %.3f us  (%.3fs)' % (d[:, :7].max(), d[:, 7:].max(), dt))
    assert d[:, :7].max() <= 0.01 and d[:, 7:].max() <= 0.2, 'analytic integrator outside tolerance (0.01 Hz, 0.2 us)'
