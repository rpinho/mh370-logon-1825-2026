"""C1: forward-model unit tests against Ashton et al. 2015 Tables 3 and 9 (permanent tests)."""
import numpy as np
import model as M

GATE = (2.7457, 101.7099)  # KLIA gate approx; Ashton Table 2 gives AES(KLIA) ECEF (-1293.0, 6238.3, 303.5)
T3 = [("16:00:13",14820,153037),("16:00:17",14740,153037),("16:00:18",14780,153037),("16:00:18",14820,153037),
      ("16:00:23",14740,153037),("16:00:23",14820,153037),("16:00:32",14820,153037),("16:09:37",14840,153048),
      ("16:09:47",14840,153048),("16:11:04",14840,153048),("16:11:13",14860,153048),("16:27:59",14920,153068),
      ("16:28:16",14860,153068),("16:29:17",14860,153068),("16:29:42",14920,153068),("16:29:50",14940,153068),
      ("16:29:52",14920,153068)]
AES = np.array([-1293.0, 6238.3, 303.5])

def sec(s):
    h, m, x = map(int, s.split(':')); return M.hms(h, m, x)

def gate_paths():
    t = np.array([sec(r[0]) for r in T3], float)
    ps, _ = M.sat_state(t)
    path = 2 * (np.linalg.norm(ps - AES, axis=1) + np.linalg.norm(ps - M.GES, axis=1))
    return t, path

def test_gate_path():
    # Ashton's Table 3 path column uses the satellite at the 10-minute epochs 16:00, 16:10, 16:30 (Table 2 rows);
    # the model reproduces it there. gate_paths() (used for sigma) uses the exact message times.
    t = np.array([M.hms(16, 0) if r[0] < "16:05" else M.hms(16, 10) if r[0] < "16:20" else M.hms(16, 30) for r in T3], float)
    ps, _ = M.sat_state(t)
    path = 2 * (np.linalg.norm(ps - AES, axis=1) + np.linalg.norm(ps - M.GES, axis=1))
    ref = np.array([r[2] for r in T3], float)
    err = path - ref
    print('gate path error km: max |%.2f|' % np.abs(err).max())
    assert np.abs(err).max() < 1.0

def sigma_bto():
    t, path = gate_paths()
    bto = np.array([r[1] for r in T3], float)
    bias = bto - path / M.C_KMS * 1e6
    return bias.mean(), bias.std(ddof=1)

def test_bias():
    b, s = sigma_bto()
    print('gate bias %.1f us (Ashton -495679), sigma %.1f us' % (b, s))
    assert abs(b - M.BTO_BIAS) < 5

# Table 9 rows: time, lat, lon, track, speed kph, predicted, up_air, up_sat, down, comp
T9 = [("16:30:00",2.7,101.7,0,0,88,0,-6,-85,0),("16:42:31",2.8,101.7,333,435,105,194,-6,-79,-180),
      ("16:55:53",4.0,102.2,25,848,125,-424,-4,-76,453),("17:07:19",5.3,102.8,25,867,130,-460,-3,-72,490),
      ("18:25:27",6.9,95.8,300,800,141,575,-1,-37,-556),("18:39:58",7.5,94.4,200,800,91,353,-1,-30,-389),
      ("19:41:03",0.0,93.7,186,800,108,32,-1,0,-72),("20:41:05",-7.5,92.9,182,829,143,-182,5,29,143),
      ("21:41:27",-15.0,92.7,180,829,170,-365,16,55,331),("22:41:22",-22.5,92.9,179,829,203,-522,29,78,497),
      ("23:14:00",-26.6,93.0,179,829,222,-595,37,88,575),("00:11:00",-33.7,93.0,180,829,252,-702,50,101,691)]

def table9_errors(verbose=True):
    errs = []
    for r in T9:
        t = sec(r[0]) + (86400 if r[0].startswith('00') else 0)
        v = r[4] / 3600.0
        h = 0.0 if r[4] == 0 else M.ALT_KM
        p = M.bfo_pred(np.array(float(t)), np.array(r[1]), np.array(r[2]), np.array(v*np.sin(np.radians(r[3]))),
                       np.array(v*np.cos(np.radians(r[3]))), h=h, parts=True)
        e = float(p['total']) - r[5]
        errs.append(e)
        if verbose:
            print('%s pred %.1f table %d err %+.1f | up_air %.0f/%d up_sat %.1f/%d down %.1f/%d comp %.0f/%d' % (
                r[0], p['total'], r[5], e, p['up_air'], r[6], p['up_sat'], r[7], p['down'], r[8], p['comp'], r[9]))
    return np.array(errs)

def test_table9():
    e = table9_errors()
    cruise = e[4:]
    print('max |err| cruise rows (18:25-00:11): %.2f Hz' % np.abs(cruise).max())
    assert np.abs(cruise).max() < 3.0

if __name__ == '__main__':
    test_gate_path(); test_bias(); test_table9(); print('C1 PASS')
