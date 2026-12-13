# FREEZE: the 18:25 to 18:28 log-on BTO/BFO, which hypotheses can the data tell apart?

Written 2026-12-13, before any hypothesis was fitted to the real 18:25 to 18:28 values. (The raw values in
Ashton Table 1 were already known to the analyst, and one sensitivity scan of the forward model against track
and vertical rate was run to choose prior ranges; no likelihood or Bayes factor on the real data was computed
before this file was written.)

Forward model: `../code/model.py` (bto_pred, bfo_pred), imported unchanged. It reproduces Ashton et al. 2015
(J. Navigation 68(1), DOI 10.1017/S037346331400068X) Tables 3 and 9 (`../code/test_c1.py`).

## Data

Ashton Table 1 (`../raw/web/ashton2015.txt` lines 102-113):

| time UTC | message | BFO Hz | BTO µs | primary use |
|---|---|---|---|---|
| 18:25:27 | 0x10 Log-on Request (R600) | 142 | 17120 → **12520** (minus 4600, Ashton §3.3) | BTO and BFO used |
| 18:25:34 | 0x15 Log-on/Log-off Ack | 273 | 51700 | **excluded** (see below) |
| 18:27:04 | Eleven-Octet User Data | 176 | 12560 | used |
| 18:27:04 | Four-Octet User Data | 175 | 12520 | used |
| 18:27:08 | 0x62 Acknowledge | 172 | 12520 | used |
| 18:28:06 | 0x22 Access Request | 144 | 12500 | used |
| 18:28:15 | 0x62 Acknowledge | 143 | 12480 | used |

Why 18:25:34 is excluded: its BTO (51,700 µs) is ~39,000 µs off any physical value. Ashton §3.3 attributes it to the
terminal switching channel and frequency during log-on and says to ignore it. Its BFO (273 Hz) needs a 130 Hz change in 7 s,
which no aircraft motion can produce (the full track sweep at 480 kt spans ~60 Hz; see the sensitivity scan). Any
kinematic hypothesis without a transient would fail on that point alone, so including it would settle the comparison by
construction. It is therefore left out of the Bayes factors and used only in a separate goodness-of-fit check of the
transient model (data set D2).

Data sets (all frozen now):
- **D1 (primary, Ashton reading).** Ashton §5.3: the Log-on Request BFO is "consistent and accurate", so the 18:25:27 BFO is used. 6 BFO + 6 BTO.
- **D2 (transient shape check only).** D1 plus the 18:25:34 BFO. Used only for the χ² / posterior-predictive check of H4. No Bayes factors.
- **D3 (Holland reading).** Holland 2017 (arXiv 1702.02432, §V-A, Table II): the 18:25:27 log-on request BFO was "deemed untrustworthy" (non-zero BER, low C/N0). Drop the 18:25:27 BFO, keep its BTO. 5 BFO + 6 BTO.
- **D4 (BFO only).** D1 without the 18:27-18:28 BTOs (Ashton §3.3 calls log-on-sequence delays unreliable, and §5.3 says to discount 18:25:34 to 18:28:15). 6 BFO + 1 BTO.
- **D5 (no log-on BTO).** D1 without the 18:25:27 corrected BTO (in case the 4600 µs correction is not exact). 6 BFO + 5 BTO.

## Noise

- σ_BTO = 31 µs (gate calibration, lane C1: 31.1 µs from Ashton Table 3). Sensitivity: 20 and 45 µs.
- σ_BFO = 7 Hz primary (Ashton §5.3 and §6.2: ±7 Hz "conservative"). Sensitivity: 4.3 Hz (Holland 2017 §III, the DSTG empirical value) and 5.5 Hz.
- Common-mode terms, marginalised analytically: a BFO offset shared by all messages, σ 2 Hz (bias drift and the linear interpolation of δf_sat+AFC between the 18:25:27 and 18:39:58 rows of Table 9); a BTO offset shared by all messages, σ 8 µs (31/√17, the gate-bias uncertainty).
- Extra error on the corrected 18:25:27 BTO (uncertainty in the 4600 µs log-on offset): 0 primary; sensitivity 30 µs, plus D5.
- Independent Gaussian errors per message, including the two 18:27:04 bursts.

## Baseline (shared nuisance) and hypotheses

Time origin t0 = 18:25:27. Altitude 10.7 km unless the hypothesis changes it. Local flat-earth ENU offsets around the
reference point, converted to lat/lon with the WGS-84 radii (error < 10 m over 60 km).

Shared nuisance θ0 (every hypothesis):
- position at t0 on the unmanoeuvred straight track: centre = last radar point extrapolated. Ashton §6.1 puts the last
  radar fix at 18:22 near MEKAR (6.50°N, 96.50°E); the Malaysian 2018 report (as quoted on Iannello's blog, p=167) gives
  18:22:12, 10 NM past MEKAR. Centre = MEKAR + 10 NM along 296° at 18:22:12, then 195 s along the prior-mean track and
  speed. Isotropic Gaussian, σ = 15 km (covers the disputed radar fix, the 0.1° rounding of Ashton Table 9's 6.9°N 95.8°E point, and radar range error at long range).
- track ψ0 ~ N(296°, 4°): airway N571 track (Iannello p=167: Lido slide 296°T; Ashton §6.1 best BFO fit 300°).
- ground speed V ~ N(490 kt, 20 kt): Lido slide ~495 kt (Iannello p=167); Ashton §6.1 480 kt.

Hypotheses (explicit kinematics; manoeuvre start times bounded below by the last radar fix, which shows the aircraft on track):
- **H0 STRAIGHT.** Constant ψ0, V, altitude.
- **H1 OFFSET.** Lateral offset to the right (Iannello, July 2015 proposal quoted on p=167: 12 NM right of N571, starting just after 18:25:27, done just before 18:28:06). Start t_s ~ U[18:22:12, 18:28:15]; bank φ ~ U[10°, 25°] (25° is the usual autopilot bank limit); intercept angle α ~ U[20°, 60°]; offset d ~ U[5, 20] NM (covers 12 and 15 NM). Turn rate ω = g tanφ / V. Right turn by α, straight leg, left turn back to ψ0; the leg ends when the cross-track distance reaches d; if d < 2R(1−cos α) the intercept angle is reduced so the two turns alone give d.
- **H2 TURN.** One coordinated turn at t_s ~ U[18:22:12, 18:28:15], heading change Δψ ~ U[−120°, +120°], bank φ ~ U[10°, 25°], then straight.
- **H3 DESCENT.** Straight track; from t_s ~ U[18:22:12, 18:28:15] a constant vertical rate v_z ~ U[−20, −1] m/s for a duration D ~ U[10, 360] s, then level. Altitude changes enter both BTO and BFO.
- **H3V VERTICAL (secondary).** As H3 but v_z ~ U[−20, +20] m/s (climb or descent). Added because the sensitivity scan shows that the sign matters: a descent lowers the BFO (−4.4 Hz per m/s here), while the 18:27 values are higher than 18:28.
- **H4 TRANSIENT.** H0 kinematics plus a BFO excess A·exp(−(t − t_L)/τ) for t ≥ t_L, with t_L = 18:25:34 (the first message after the log-on request; Ashton §5.3 says the request BFO itself is accurate). Priors from Holland 2017 §V-A (DSTG, seven 9M-MRO log-ons after SATCOM outages, Table II, Figs 7-8): the log-on BFO exceeds the settled value by 17 to 136 Hz, and settling takes "approximately 3 minutes" with "a simple decay". So A ~ U[17, 136] Hz and τ ~ log-uniform[20, 180] s. No BTO effect.
- **H4H TRANSIENT, Holland onset (secondary).** As H4 but t_L = 18:25:27, so the transient also raises the request BFO (Holland: the request and the acknowledgment differ by only 0 to 6 Hz on other log-ons). Evaluated on D1 and D3.
- **H5 TRANSIENT + OFFSET (secondary).** H4 BFO excess plus H1 kinematics.

Primary comparison set: {H0, H1, H2, H3, H4}. Secondary: H3V, H4H, H5.

## Statistic

Marginal likelihood Z_H by Monte Carlo over the prior (10^6 prior draws per hypothesis, the same bank reused for every data
set; Gaussian likelihood with the full covariance above). Report ln B_ij = ln Z_i − ln Z_j, the posterior probabilities under
equal prior odds, and the effective sample size of the prior bank (ESS = (Σw)²/Σw²). Stability check: a second independent
bank of 10^6 must give ln Z within ±0.3 on the real data; otherwise the bank is enlarged before reporting.

Language: |ln B| < 1 not worth more than a mention; 1-3 positive; 3-5 strong; > 5 very strong (Kass and Raftery scale, ln units).

## Controls (must pass before the real data count)

**C1 (confusion matrix).** For each generator H in the primary set, draw 500 parameter sets from H's prior and simulate D1
with the primary noise (common-mode terms included). Classify each realisation by the largest Z among the primary set.
Report the 5×5 confusion matrix (and a 8×8 including the secondaries). Frozen interpretation rule:
- a real-data ln B_ij counts as evidence between H_i and H_j only if, in the synthetic runs, sign(ln B_ij) is right for
  ≥ 80% of the H_i realisations **and** ≥ 80% of the H_j realisations. Pairs that fail are reported as "the data cannot
  tell these apart", whatever the real-data number is.
- C1 passes as a control if the classifier's overall accuracy is well above chance (≥ 40% against 20% chance) and the
  posterior is calibrated: in bins of posterior probability for the true hypothesis, the observed frequency is within ±0.1
  of the bin mean for bins with ≥ 50 realisations. If calibration fails, Bayes factors are reported as rankings only.
- Repeat the confusion matrix at σ_BFO = 4.3 Hz (500 per generator) to show the sensitivity.

**C2 (forward model at 18:25:27).** With Ashton Table 9's route values (6.9°N, 95.8°E, track 300°, 800 km/h, 10.7 km),
bfo_pred at 18:25:27 must give 141 ± 2 Hz, and the up_air, comp, down and up_sat terms must be within 3 Hz of 575, −556,
−37 and −1 Hz. The predicted BTO at that point must lie within 3σ_BTO (93 µs) of the corrected 12,520 µs (Table 9
rounds the position to 0.1°, i.e. about ±20 µs).

Order: C2, then C1, then the real data D1 to D5 with the sensitivity grid (σ_BFO ∈ {4.3, 5.5, 7}, σ_BTO ∈ {20, 31, 45},
transient prior variants A ∈ U[17,136] / U[17,272] (the "doubled" closed-loop amplitudes in Holland §V-A) / U[5,60],
τ ∈ logU[20,180] / logU[60,300]).

Amendments after this point go in STATUS.md, dated, with the reason, and never change a threshold after seeing the real data.
