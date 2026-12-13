"""MH370 BTO/BFO forward model and five autopilot-mode propagators (vectorised).

All inputs are public: Ashton et al. 2015, J. Navigation 68(1), DOI 10.1017/S037346331400068X
(Tables 2, 3, 4, 6, 9); NCEP/NCAR R1 250 hPa winds (NOAA PSL); IGRF-13 declination (ppigrf).
Times are seconds since 2014-03-07 00:00:00 UTC.
"""
import os
import numpy as np
from scipy.interpolate import CubicSpline, RegularGridInterpolator

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

C_KMS = 299792.458
A_WGS = 6378.137
F_WGS = 1 / 298.257223563
E2 = F_WGS * (2 - F_WGS)
F_UP = 1646.6525e6
F_DOWN = 3615.1525e6
KT = 1.852 / 3600.0  # km/s per knot
ALT_KM = 10.7


def hms(h, m, s=0, day=0):
    return day * 86400 + h * 3600 + m * 60 + s


# ---------------- satellite (Ashton Tables 2 and 4) ----------------
_T4 = np.array([
    # time, x, y, z (km), vx, vy, vz (km/s)
    [hms(16, 30), 18122.9, 38080.0, 828.5, 0.00216, -0.00107, 0.06390],
    [hms(16, 45), 18124.8, 38079.0, 884.2, 0.00212, -0.00114, 0.05980],
    [hms(16, 55), 18126.1, 38078.3, 919.2, 0.00209, -0.00118, 0.05693],
    [hms(17, 5), 18127.3, 38077.6, 952.5, 0.00206, -0.00120, 0.05395],
    [hms(18, 25), 18136.7, 38071.8, 1148.5, 0.00188, -0.00117, 0.02690],
    [hms(19, 40), 18145.1, 38067.0, 1206.3, 0.00189, -0.00092, -0.00148],
    [hms(20, 40), 18152.1, 38064.0, 1159.7, 0.00200, -0.00077, -0.02422],
    [hms(21, 40), 18159.5, 38061.3, 1033.8, 0.00212, -0.00076, -0.04531],
    [hms(22, 40), 18167.2, 38058.3, 837.2, 0.00211, -0.00096, -0.06331],
    [hms(0, 10, day=1), 18177.5, 38051.7, 440.0, 0.00160, -0.00151, -0.08188],
    [hms(0, 20, day=1), 18178.4, 38050.8, 390.5, 0.00150, -0.00158, -0.08321],
])
_T2 = np.array([  # gate-period satellite positions (no velocities)
    [hms(16, 0), 18118.9, 38081.8, 706.7],
    [hms(16, 5), 18119.6, 38081.5, 727.9],
    [hms(16, 10), 18120.3, 38081.2, 748.7],
    [hms(16, 15), 18120.9, 38080.9, 769.2],
    [hms(16, 20), 18121.6, 38080.6, 789.4],
    [hms(16, 25), 18122.2, 38080.3, 809.1],
])
_tp = np.concatenate([_T2[:, 0], _T4[:, 0]])
_xp = np.vstack([_T2[:, 1:4], _T4[:, 1:4]])
_pos_spl = CubicSpline(_tp, _xp, axis=0)
# Velocity: Hermite-consistent spline through the tabulated velocities (more faithful than differentiating positions).
_vel_spl = CubicSpline(_T4[:, 0], _T4[:, 4:7], axis=0)

GES = np.array([-2368.8, 4881.1, -3342.0])
BTO_BIAS = -495679.0  # µs, Table 3
BFO_BIAS = 150.0      # Hz, Table 5


def sat_state(t):
    t = np.asarray(t, float)
    p = _pos_spl(t)
    v = _vel_spl(np.clip(t, _T4[0, 0], _T4[-1, 0]))
    return p, v


# δf_sat + δf_AFC from Table 9 (Hz), linear interpolation between published handshake rows
_DSAT_T = np.array([hms(16, 30), hms(16, 42, 31), hms(16, 55, 53), hms(17, 7, 19), hms(18, 25, 27), hms(18, 39, 58),
                    hms(19, 41, 3), hms(20, 41, 5), hms(21, 41, 27), hms(22, 41, 22), hms(23, 14, 0),
                    hms(0, 11, 0, day=1), hms(0, 19, 29, day=1)])
_DSAT_V = np.array([29, 27, 26, 24, 11, 8, -1, -1, -18, -29, -33, -38, -38], float)


def dsat_afc(t):
    return np.interp(t, _DSAT_T, _DSAT_V)


# ---------------- geodesy ----------------
def geodetic_to_ecef(lat, lon, h):
    la, lo = np.radians(lat), np.radians(lon)
    N = A_WGS / np.sqrt(1 - E2 * np.sin(la) ** 2)
    x = (N + h) * np.cos(la) * np.cos(lo)
    y = (N + h) * np.cos(la) * np.sin(lo)
    z = (N * (1 - E2) + h) * np.sin(la)
    return np.stack([x, y, z], axis=-1)


def enu_to_ecef_vel(lat, lon, ve, vn, vu=0.0):
    la, lo = np.radians(lat), np.radians(lon)
    e = np.stack([-np.sin(lo), np.cos(lo), np.zeros_like(lo)], -1)
    n = np.stack([-np.sin(la) * np.cos(lo), -np.sin(la) * np.sin(lo), np.cos(la)], -1)
    u = np.stack([np.cos(la) * np.cos(lo), np.cos(la) * np.sin(lo), np.sin(la)], -1)
    return ve[..., None] * e + vn[..., None] * n + np.asarray(vu)[..., None] * u


def radii(lat):
    s2 = np.sin(np.radians(lat)) ** 2
    N = A_WGS / np.sqrt(1 - E2 * s2)
    M = A_WGS * (1 - E2) / (1 - E2 * s2) ** 1.5
    return M, N


R_NOM = geodetic_to_ecef(np.array(0.0), np.array(64.5), np.array(42164.0 - A_WGS))


# ---------------- measurement models ----------------
def bto_pred(t, lat, lon, h=ALT_KM):
    ps, _ = sat_state(t)
    ra = geodetic_to_ecef(lat, lon, h)
    R_sa = np.linalg.norm(ra - ps, axis=-1)
    R_sg = np.linalg.norm(ps - GES, axis=-1)
    return BTO_BIAS + 2 * (R_sa + R_sg) / C_KMS * 1e6


def bfo_pred(t, lat, lon, ve, vn, vu=0.0, h=ALT_KM, parts=False):
    """ve, vn, vu in km/s (ground velocity)."""
    ps, vs = sat_state(t)
    ra = geodetic_to_ecef(lat, lon, h)
    va = enu_to_ecef_vel(lat, lon, np.asarray(ve, float), np.asarray(vn, float), vu)
    d = ra - ps
    R = np.linalg.norm(d, axis=-1)
    up_air = -(F_UP / C_KMS) * np.sum(d * va, -1) / R
    up_sat = -(F_UP / C_KMS) * np.sum(d * (-vs), -1) / R
    dg = ps - GES
    down = -(F_DOWN / C_KMS) * np.sum(dg * vs, -1) / np.linalg.norm(dg, axis=-1)
    vah = enu_to_ecef_vel(lat, lon, np.asarray(ve, float), np.asarray(vn, float), 0.0)
    dn = ra - R_NOM
    comp = (F_UP / C_KMS) * np.sum(dn * vah, -1) / np.linalg.norm(dn, axis=-1)
    tot = up_air + up_sat + down + comp + dsat_afc(t) + BFO_BIAS
    if parts:
        return dict(up_air=up_air, up_sat=up_sat, down=down, comp=comp, dsat=dsat_afc(t), total=tot)
    return tot


# ---------------- environment ----------------
class RegGrid:
    """Fast multilinear interpolation on a uniform grid (axes must be evenly spaced, ascending); clamps at edges."""
    def __init__(self, axes, values):
        self.o = np.array([a[0] for a in axes], float)
        self.d = np.array([a[1] - a[0] for a in axes], float)
        self.n = np.array([len(a) for a in axes])
        for a in axes:
            assert np.allclose(np.diff(a), a[1] - a[0])
        self.v = np.asarray(values, float)

    def __call__(self, *x):
        idx, fr = [], []
        for k, xk in enumerate(x):
            u = np.clip((np.asarray(xk, float) - self.o[k]) / self.d[k], 0, self.n[k] - 1 - 1e-9)
            i = np.floor(u).astype(int)
            idx.append(i); fr.append(u - i)
        out = 0.0
        D = len(x)
        for corner in range(2 ** D):
            w = 1.0
            ii = []
            for k in range(D):
                b = (corner >> k) & 1
                w = w * (fr[k] if b else 1 - fr[k])
                ii.append(idx[k] + b)
            out = out + w * self.v[tuple(ii)]
        return out


class Winds:
    def __init__(self, scale=1.0, zero=False, perturb=None):
        import netCDF4 as nc
        self.zero = zero
        if zero:
            return
        du = nc.Dataset(os.path.join(ROOT, 'raw/ncep/uwnd.nc'))
        dv = nc.Dataset(os.path.join(ROOT, 'raw/ncep/vwnd.nc'))
        t = du.variables['time'][:] - du.variables['time'][0]
        t0 = hms(12, 0)  # first time is 2014-03-07 12:00
        tt = t0 + np.asarray(t) * 3600.0
        lat = np.asarray(du.variables['lat'][:])[::-1]
        lon = np.asarray(du.variables['lon'][:])
        u = np.asarray(du.variables['uwnd'][:, 0])[:, ::-1, :] * scale
        v = np.asarray(dv.variables['vwnd'][:, 0])[:, ::-1, :] * scale
        if perturb is not None:
            u = u + perturb[0]
            v = v + perturb[1]
        self.fu = RegGrid((tt, lat, lon), u / 1000.0)  # km/s
        self.fv = RegGrid((tt, lat, lon), v / 1000.0)
        self.shape = u.shape

    def __call__(self, t, lat, lon):
        if self.zero:
            z = np.zeros_like(lat)
            return z, z
        tt = np.full_like(lat, t)
        return self.fu(tt, lat, lon), self.fv(tt, lat, lon)


class Declination:
    def __init__(self):
        cache = os.path.join(ROOT, 'raw/igrf_decl_2014-03-08.npz')
        if os.path.exists(cache):
            z = np.load(cache)
            la, lo, D = z['lat'], z['lon'], z['D']
        else:
            import ppigrf, datetime
            la = np.arange(-60, 31, 1.0)
            lo = np.arange(60, 131, 1.0)
            LO, LA = np.meshgrid(lo, la)
            Be, Bn, Bu = ppigrf.igrf(LO, LA, ALT_KM, datetime.datetime(2014, 3, 8))
            D = np.degrees(np.arctan2(np.squeeze(Be), np.squeeze(Bn)))
            np.savez(cache, lat=la, lon=lo, D=D)
        self.f = RegGrid((la, lo), D)

    def __call__(self, lat, lon):
        return self.f(lat, lon)


# ---------------- propagation ----------------
MODES = ['LNAV', 'CTT', 'CMT', 'CTH', 'CMH']
T0 = hms(19, 41, 3)
T_END = hms(0, 19, 29, day=1)
BTO_TIMES = np.array([hms(19, 41, 3), hms(20, 41, 5), hms(21, 41, 27), hms(22, 41, 22), hms(0, 11, 0, day=1), T_END], float)
BFO_TIMES = np.array([hms(19, 41, 3), hms(20, 41, 5), hms(21, 41, 27), hms(22, 41, 22), hms(23, 14, 3), hms(0, 11, 0, day=1)], float)
BTO_OBS = np.array([11500, 11740, 12780, 14540, 18040, 18400], float)
BFO_OBS = np.array([111, 141, 168, 204, 217, 252], float)


def _ground_vel(mode, ang, tas, lat, lon, t, winds, decl):
    """Return (ve, vn) km/s and the true course used. ang: course (track modes) or heading (heading modes), deg."""
    we, wn = winds(t, lat, lon)
    if mode in ('CMT', 'CMH'):
        true_ang = ang + decl(lat, lon)
    else:
        true_ang = ang
    a = np.radians(true_ang)
    if mode in ('CTH', 'CMH'):
        ve = tas * np.sin(a) + we
        vn = tas * np.cos(a) + wn
    else:
        ue, un = np.sin(a), np.cos(a)
        w_al = we * ue + wn * un
        w_cr = -we * un + wn * ue
        gs = w_al + np.sqrt(np.maximum(tas ** 2 - w_cr ** 2, 1e-12))
        ve, vn = gs * ue, gs * un
    return ve, vn


def propagate(mode, lat0, lon0, ang0, tas_kt, winds, decl, dt=60.0, speed_step=None):
    """Propagate N aircraft from T0. Returns dict of lat, lon, ve, vn at BTO_TIMES and BFO_TIMES, and the end point.
    speed_step: optional (t_step array, dtas_kt array) for misspecification tests."""
    lat = np.array(lat0, float).copy()
    lon = np.array(lon0, float).copy()
    ang = np.array(ang0, float).copy()
    tas0 = np.array(tas_kt, float) * KT
    req = np.unique(np.concatenate([BTO_TIMES, BFO_TIMES]))
    grid = [T0]
    for tr in req[1:]:
        n = int(np.ceil((tr - grid[-1]) / dt))
        grid.extend(list(np.linspace(grid[-1], tr, n + 1)[1:]))
    grid = np.array(grid)
    out = {}

    def tas_at(t):
        if speed_step is None:
            return tas0
        ts, dv = speed_step
        return tas0 + np.where(t >= ts, dv * KT, 0.0)

    def deriv(t, la, lo, an):
        ve, vn = _ground_vel(mode, an, tas_at(t), la, lo, t, winds, decl)
        M, N = radii(la)
        dla = np.degrees(vn / (M + ALT_KM))
        dlo = np.degrees(ve / ((N + ALT_KM) * np.cos(np.radians(la))))
        if mode == 'LNAV':
            # great circle on a sphere: d(course)/dt = v_e * tan(lat) / R  (course measured from north)
            dan = np.degrees(ve * np.tan(np.radians(la)) / (N + ALT_KM))
        else:
            dan = np.zeros_like(la)
        return dla, dlo, dan, ve, vn

    def record(t, la, lo, an):
        ve, vn = _ground_vel(mode, an, tas_at(t), la, lo, t, winds, decl)
        out[float(t)] = (la.copy(), lo.copy(), ve, vn)

    reqset = set(map(float, req))
    record(grid[0], lat, lon, ang)
    for i in range(1, len(grid)):
        t, h = grid[i - 1], grid[i] - grid[i - 1]
        k1 = deriv(t, lat, lon, ang)
        la2 = lat + 0.5 * h * k1[0]
        lo2 = lon + 0.5 * h * k1[1]
        an2 = ang + 0.5 * h * k1[2]
        k2 = deriv(t + 0.5 * h, la2, lo2, an2)
        lat = lat + h * k2[0]
        lon = lon + h * k2[1]
        ang = ang + h * k2[2]
        if float(grid[i]) in reqset or i == len(grid) - 1:
            record(grid[i], lat, lon, ang)
    return out


def predict(mode, theta, winds, decl, dt=60.0, speed_step=None):
    """theta: (N,4) lat0, lon0, ang0, tas_kt -> (bto_pred (N,6), bfo_pred (N,6), end_lat, end_lon)"""
    st = propagate(mode, theta[:, 0], theta[:, 1], theta[:, 2], theta[:, 3], winds, decl, dt, speed_step)
    bto = np.stack([bto_pred(t, st[float(t)][0], st[float(t)][1]) for t in BTO_TIMES], -1)
    bfo = np.stack([bfo_pred(t, st[float(t)][0], st[float(t)][1], st[float(t)][2], st[float(t)][3]) for t in BFO_TIMES], -1)
    e = st[float(T_END)]
    return bto, bfo, e[0], e[1]


# ---------------- 7th arc coordinate ----------------
def arc7(lat_grid=None):
    """Points on the 00:19:29 BTO arc (BTO 18400) at altitude ALT_KM, for lat in the grid; lon solved by bisection in [80, 115]."""
    if lat_grid is None:
        lat_grid = np.arange(-45.0, -10.0, 0.05)
    lo_a = np.full_like(lat_grid, 80.0)
    lo_b = np.full_like(lat_grid, 115.0)
    f = lambda lo: bto_pred(T_END, lat_grid, lo) - 18400.0
    fa = f(lo_a)
    for _ in range(60):
        m = 0.5 * (lo_a + lo_b)
        fm = f(m)
        left = np.sign(fm) == np.sign(fa)
        lo_a = np.where(left, m, lo_a)
        fa = np.where(left, fm, fa)
        lo_b = np.where(left, lo_b, m)
    lon = 0.5 * (lo_a + lo_b)
    p = geodetic_to_ecef(lat_grid, lon, 0.0)
    seg = np.linalg.norm(np.diff(p, axis=0), axis=1)
    s = np.concatenate([[0], np.cumsum(seg)])
    i35 = np.argmin(np.abs(lat_grid + 35.0))
    s = s - s[i35]
    return lat_grid, lon, s  # s: km along arc, positive northward from the 35°S point


_ARC = None


def along_arc_km(end_lat):
    global _ARC
    if _ARC is None:
        _ARC = arc7()
    return np.interp(end_lat, _ARC[0], _ARC[2])
