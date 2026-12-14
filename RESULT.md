# RESULT (revision R2): what the 18:25 to 18:28 UTC log-on BTOs and BFOs can and cannot tell apart

2026-12-13. Revised after blind referees R1 (REVISE) and R2 (REVISE, no fatal items; this version makes its non-fatal fixes). The pre-registration is FREEZE.md (unchanged), and every change
since is listed in FREEZE_AMENDMENTS.md with its date and reason. The previous version is kept as `archive/RESULT_v1_pre_R1.md`.
Not yet refereed in this exact form.

## Summary

**Registration limits.** This is an author-reported internal freeze. There is no independently dated registration: the
timeline rests on file-system times only (TIMELINE.md). Before the freeze, the raw values were known and one model sensitivity
scan had been run. The order the freeze required was not fully kept. Two real-data ln Z values (H0 and H1 on D1) were seen
during timing tests before C1 finished. The 7 Hz C1 finished 15 s before the real-data run started (10:12:43 vs 10:12:58), and the
4.3 Hz repeat finished 276 s after it started. The importance-sampling estimator behind the headline numbers was adopted after R1 (post hoc);
the hypotheses, likelihood and decision rule are the frozen elements.

**Frozen decisions** (the FREEZE rule: a pair counts only if synthetic data from each side are classified correctly at least 80% of the time, at σ_BFO 7 Hz, D1).
D1 uses six of the seven bursts: the 18:25:34 acknowledgement is excluded.
Of the primary pairs, only three pass: offset vs descent, turn vs transient, and descent vs transient. On the real data,
with the frozen noise, the transient beats descent by ln B = 17.3 and beats a single turn by 4.5, and the offset beats
descent by 19.0. These are model-conditional odds, not physical exclusions. They hold while the absolute BFO level is
pinned by the 18:25:27 request BFO. With that BFO dropped, the request BTO at 62 µs and a 25 Hz BFO bias (DSTG's prior width),
descent vs transient falls to −1.2 and turn vs transient to −1.3. In the matched control for that setting, both pairs then fail
the empirical rule (descent/transient 76.0% / 83.5%, turn/transient 78.0% / 84.5%).

**Not decidable under the frozen rule:**
- every comparison of straight flight (H0) with a primary alternative;
- offset vs transient (77.2% / 88.2% at 7 Hz; ln B +1.6);
- offset vs turn;
- turn vs descent.

The straight-flight result below (ln B ≈ −16.5 against the transient and −18.2 against the offset) is **exploratory**. It rests on a
one-sided false-alarm argument that the frozen rule does not allow.

**Offset vs transient.** The frozen estimate is +1.6. With DSTG's R600 noise of 62 µs on the request BTO (σ value only; DSTG does not fit this delay) it is −0.3, and a matched
control at 62 µs also fails the empirical rule (75.5% / 85.0%, n = 200 per generator; 151/200 has a 95% Wilson interval of about 69 to 81%,
so this is the realised decision of that run, not a population claim). This is a statement about the six retained bursts under the stated models and priors. It does not mean the two hypotheses can never be distinguished.

## 1. Literal frozen pair decisions

ln Z comes from the replicated importance sampling (§3; standard errors are integration error only). "C1 sign rate" is the
fraction of 500 synthetic data sets per side, at σ_BFO 7 Hz, where the sign of ln B is right (shown to 0.1% near the 80% bar). Pairs that fail the rule are
listed with their numbers, but they are not read as evidence. The full 28-pair table, with the 62 µs values and matched
controls, is in `results/pair_decisions.md`.

| pair | ln B(A:B), D1, frozen noise | C1 sign rate A / B | frozen decision | ln B at 62 µs request | matched control at 62 µs |
|---|---|---|---|---|---|
| offset vs descent | +19.0 ± 0.02 | 89.4% / 90.0% | interpretable | +17.6 | 92.5% / 92.5%, passes |
| turn vs transient | −4.5 ± 0.02 | 85.4% / 93.0% | interpretable | −6.8 | 88.0% / 92.5%, passes |
| descent vs transient | −17.3 ± 0.01 | 86.0% / 93.2% | interpretable | −17.9 | 89.0% / 94.5%, passes |
| offset vs climb-or-descent (H3V) | +2.7 ± 0.04 | 84.8% / 84.2% | interpretable | +0.6 | 88.5% / 79.5%, fails |
| transient vs H3V | +1.0 ± 0.04 | 90.6% / 82.2% | interpretable | +1.0 | 90.5% / 81.5%, passes |
| turn vs H3V | −3.4 ± 0.04 | 83.8% / 82.4% | interpretable | −5.8 | 82.0% / 82.5%, passes |
| transient vs transient-from-request (H4H) | +16.8 ± 0.03 | 98.8% / 97.8% | interpretable | +16.9 | not run |
| straight vs transient+offset (H5) | −20.0 ± 0.01 | 94.6% / 89.4% | interpretable | −18.8 | not run |
| straight vs offset | −18.2 ± 0.02 | 92.4% / 75.4% | **not interpretable** | −16.7 | 87.5% / 77.5%, fails |
| straight vs transient | −16.5 ± 0.01 | 90.2% / 67.4% | **not interpretable** | −17.0 | 92.0% / 66.5%, fails |
| straight vs turn | −12.1 ± 0.02 | 97.4% / 79.8% | **not interpretable** | −10.2 | 97.5% / 79.5%, fails |
| straight vs descent | +0.8 ± 0.01 | 97.6% / 76.2% | **not interpretable** | +0.9 | 99.0% / 77.0%, fails |
| offset vs transient | +1.6 ± 0.02 | 77.2% / 88.2% | **not interpretable** | −0.3 | 75.5% / 85.0%, fails |
| offset vs turn | +6.1 ± 0.02 | 89.8% / 69.4% | **not interpretable** | +6.4 | 93.5% / 73.0%, fails |
| turn vs descent | +12.9 ± 0.02 | 78.8% / 83.6% | **not interpretable** | +11.1 | 74.5% / 89.0%, fails |
| offset vs transient+offset | −1.9 ± 0.02 | 84.8% / 62.2% | **not interpretable** | −2.1 | not run |
| transient vs transient+offset | −3.5 ± 0.01 | 85.2% / 73.8% | **not interpretable** | −1.8 | not run |

The 7 Hz H1/H4 rate of 386/500 has a rough 95% interval of 73 to 81%, so it straddles the bar. At σ_BFO 4.3 Hz the pair
passes (85.0% / 93.4%). The frozen rule is applied at 7 Hz.

Reading of the passing pairs, conditional on the models and the frozen calibration:
- Descent alone fits worse than the transient (−17.3) and worse than the offset (−19.0). The cause is the sign: a descent lowers the BFO by about 4.4 Hz per m/s, but the 18:27 values sit about 30 Hz above 18:28. Variants with the request BFO kept: −7.4 (25 Hz bias, 62 µs), −8.5 (time-correlated errors, ρ = 0.75, 31 µs), −9.8 (broad radar prior, 31 µs). With the request BFO dropped, 62 µs and a 25 Hz bias (D3), it is −1.2, and the pair fails the empirical rule in that matched control (76.0% / 83.5%).
- A single turn fits worse than the transient (−4.5; −2.8 with correlated errors at 31 µs; −1.3 in D3 at 62 µs with a 25 Hz bias, where the matched control fails, 78.0% / 84.5%). The fitted target heading change of H2 is to the right, 114° (90% 94 to 119°), piled against the ±120° prior bound (`results/turn_climb.json`). It is the template's target change, not the heading at the final burst. A wider turn prior was not run.
- The offset beats H3V by +2.7 under the frozen noise. That pair fails the matched control at 62 µs (88.5% / 79.5%), where the value is +0.6. H3V allows both climbs and descents; its fitted solution is a climb of 7.1 m/s (90% 5.3 to 8.9) for 76 s (24 to 133), with P(climb | H3V) > 0.9999. That is not climb-only evidence, and a sustained climb at the upper rates would leave the cruise envelope.

## 2. Exploratory results (not covered by the frozen rule)

**Straight flight, one-sided argument.** The empirical rule fails for every pair of straight flight with a primary alternative at 7 Hz
(straight vs H4H and straight vs H5 pass), because many prior-drawn manoeuvres and transients are nearly invisible. That is low sensitivity, not false alarms. Under H0, across 500 synthetic
data sets per noise level, the largest ln B over H0 was 3.7 at 7 Hz and 5.1 at 4.3 Hz for the four primary alternatives, and
3.8 and 5.1 over all seven alternatives (`results/diag.json`). The same 500 latent H0 tracks are reused at both noise levels. Zero exceedances in 500 give a one-sided 95% upper bound of about
0.006 on the rate of exceeding a fixed threshold above those maxima, under that generator and noise. It does not transfer to the variants below, which use different data and covariance. The real values are −16.5 (vs the transient) and −18.2 (vs the
offset), but they depend materially on the covariance:
- −7.1 against the transient with time-correlated BFO errors (ρ = 0.75, 31 µs);
- −9.1 in D3 (request BFO dropped) with the request BTO at 62 µs and a 25 Hz bias;
- −4.1 with the same D3, 62 µs and 25 Hz settings plus ρ = 0.75;
- −11.4 with the broad radar prior.

This argument suggests that something acted on the 18:27 BFOs. It does not satisfy the frozen rule, and it calibrates nothing beyond this generator.

**Post-hoc noise and prior variants** (all ln Z relative to the transient; replicated IS, contrast SE < 0.07 in every cell; full table in §3):

| variant | straight | offset | turn | descent | H3V | transient+offset |
|---|---|---|---|---|---|---|
| frozen (D1, 7 Hz, 31 µs) | −16.5 | +1.6 | −4.5 | −17.3 | −1.0 | +3.5 |
| request BTO 62 µs (DSTG R600; σ value only, DSTG does not fit this delay) | −17.0 | −0.3 | −6.8 | −17.9 | −1.0 | +1.8 |
| 62 µs + 25 Hz BFO bias | −10.9 | 0.0 | −6.7 | −7.4 | −1.3 | +2.5 |
| D3 (request BFO dropped), 62 µs + 25 Hz | −9.1 | +0.4 | −1.3 | −1.2 | −1.0 | +2.1 |
| time-correlated BFO errors ρ = 0.75 (31 µs) | −7.1 | +1.5 | −2.8 | −8.5 | −2.5 | +2.4 |
| ρ = 0.75, 62 µs | −7.4 | −0.3 | −4.7 | −8.8 | −2.4 | +0.7 |
| D3, ρ = 0.75, 62 µs + 25 Hz | −4.1 | +0.4 | −1.9 | −1.9 | −1.8 | +1.6 |
| broad radar prior (pos 30 km, track 10°, speed 40 kt) | −11.4 | +1.0 | −4.9 | −9.8 | −0.9 | +2.9 |
| broad radar prior, 62 µs | −12.4 | −0.7 | −7.2 | −11.2 | −1.1 | +1.4 |
| + recovered ack BTO 12,600 µs (σ 43), 31 µs | −16.6 | +1.0 | −5.5 | −17.4 | −1.1 | +3.0 |
| + recovered ack BTO, 62 µs | −17.0 | −0.8 | −7.7 | −17.9 | −1.0 | +1.5 |

The 18:25:34 BTO recovery (51,700 − 5 × 7,820 µs, following DSTG §5.2) is my choice of integer, and the BFO of 273 Hz
stays excluded.
The time-correlated sensitivity is illustrative: ρ = 0.75 inside each burst cluster is not an estimate. It shows that the
straight-flight magnitude depends strongly on covariance, while the offset/transient difference barely moves.

**Offset/transient fragility.** Source: prior-bank evidence (seed-1 bank), not IS, except where marked. On the 24-cell frozen
noise grid the two independent banks agree for H1 and H4 to ≤ 0.06 with ESS ≥ 254, so those rows are numerically resolved. That
check does not cover the transient-prior variants, D4/D5 or the post-hoc rows, which are single-bank values reported to 0.1 only:

| variant | D1 | D3 |
|---|---|---|
| frozen: σ_BFO 7 Hz, σ_BTO 31 µs | +1.6 | +2.9 |
| σ_BFO 4.3 Hz | +2.3 (IS: +2.4) | +3.7 (IS: +3.7) |
| σ_BTO 20 µs | +5.6 | +7.5 |
| σ_BTO 45 µs | +0.1 | +1.1 |
| request BTO σ 43 µs (31 µs plus 30 µs in quadrature) | +0.4 | +1.5 |
| request BTO σ 62 µs (post hoc) | −0.3, IS −0.3 (4.3 Hz: +0.4, IS +0.4) | +0.6 (4.3 Hz: +1.3, bank only) |
| request BTO dropped (D5) | −1.1 | |
| BFOs plus request BTO only (D4) | −1.7 | |
| transient amplitude up to 272 Hz | +0.4 (4.3 Hz: −1.0) | +1.7 (4.3 Hz: +0.5) |
| transient amplitude 5 to 60 Hz | +4.5 | +5.8 |
| transient τ 60 to 300 s | +1.5 | +2.8 |

Almost all of the offset's lead comes from the corrected request BTO. The sign follows the noise assumed for that one
message, and also the transient amplitude prior. The frozen +1.6 is not an upper bound across priors (the 5 to 60 Hz
amplitude prior gives +4.5). The +4.5, +5.6 and +7.5 cells are large numerical sensitivities under alternative priors or noise,
with no matched control behind them. Under the frozen priors the pair fails the empirical rule at 7 Hz and at 62 µs.

**Conditional separability (post hoc; `results/diag.json`).** Selection rule: synthetic data whose 18:27 burst mean is more than 20 Hz above the
18:28 mean. Among those, H1 and H4 data were classified correctly in 23 of 28 and 58 of 61 cases, with median |ln B| 4.15 and
16.65. The denominators are small.

## 3. Numerical stability (response to R1 FATAL 3)

The prior-bank Monte Carlo (10^6 draws) is unstable for descent (H3) at every σ_BFO, and at 4.3 Hz also for straight,
turn and H3V. Over the 24-cell grid, H3 is flagged in 21 cells (at every σ_BFO), the two independent banks disagree by up to
2.4 in ln Z (H3, D3, 4.3 Hz, σ_BTO 20 µs), and the bank ESS falls to 2 to 6 (`results/diag.json`,
`bank_stability_grid`, where unresolved entries are listed per grid point). All headline numbers now come from replicated, adaptive,
defensive importance sampling (`code/isrep.py`):
- proposal = 0.5 prior + 0.5 Gaussian on the shared nuisance parameters, fitted to the posterior and refitted once from a 2×10^5 pilot;
- manoeuvre parameters always drawn from their prior;
- 4 replicates × 2×10^5 draws.

Table: ln Z relative to the transient (the reference, 0) ± the SE of that contrast (4 replicates, so 3 degrees of freedom each), with the
minimum pooled ESS per setting. Brackets mark contrasts with SE > 0.1 or an ESS < 200; those are reported to the nearest unit only.
SEs below 0.005 are printed as < 0.005.

| setting | straight | offset | turn | descent | transient | H3V | H4H | trans.+offset | min ESS |
|---|---|---|---|---|---|---|---|---|---|
| D1, 7 Hz, 31 µs | −16.5 ± 0.01 | +1.6 ± 0.02 | −4.5 ± 0.02 | −17.3 ± 0.01 | 0 | −1.0 ± 0.04 | −16.8 ± 0.03 | +3.5 ± 0.01 | 518 |
| D3, 7 Hz, 31 µs | −15.6 ± 0.01 | +2.9 ± 0.02 | −4.2 ± 0.04 | −15.9 ± 0.02 | 0 | −0.2 ± 0.02 | −0.3 ± 0.01 | +4.8 ± 0.01 | 943 |
| D1, 4.3 Hz, 31 µs | −39.9 ± 0.05 | +2.4 ± 0.05 | [−6] | −33.2 ± 0.07 | 0 | +2.3 ± 0.07 | −41.6 ± 0.06 | +6.2 ± 0.05 | 103 |
| D3, 4.3 Hz, 31 µs | −35.3 ± < 0.005 | +3.7 ± 0.02 | [−5] | −24.2 ± 0.02 | 0 | +3.0 ± 0.06 | −0.8 ± 0.01 | +7.7 ± 0.02 | 73 |
| D1, 7 Hz, 62 µs | −17.0 ± 0.01 | −0.3 ± 0.01 | −6.8 ± 0.03 | −17.9 ± 0.01 | 0 | −1.0 ± 0.04 | −16.9 ± 0.01 | +1.8 ± 0.01 | 530 |
| D1, 4.3 Hz, 62 µs | −40.5 ± 0.01 | +0.4 ± 0.01 | [−8] | −34.1 ± 0.02 | 0 | +2.3 ± 0.06 | −41.8 ± 0.08 | +4.5 ± 0.02 | 97 |

The full 16-setting table is `results/isrep_table.md` / `results/isrep_summary.json`. Compared with the single-bank values
reported before, descent at 4.3 Hz moves from −34.8 to −33.2 (D1, 31 µs), from −28.2 to −24.2 (D3, 31 µs) and from −35.7 to −34.1
(D1, 62 µs). Every other headline cell agrees with the bank value to within about 0.2. Both referees' independent Sobol calculations agree
substantively with these values, though not always within one quoted SE. R1: D1 7 Hz 62 µs offset −0.368 ± 0.020 vs −0.319 ± 0.007 here
(about 2.3 combined SEs). R2: the largest discrepancy across its six settings is 0.060, for the frozen turn (−4.413 ± 0.018 vs −4.473).
A last digit can change; the tenths-level conclusions do not.

## 4. Controls

**C2** (forward model at 18:25:27, Ashton Table 9 route): 141.4 Hz vs 141, every term within 1.3 Hz. PASS.

**C1** (500 prior-drawn data sets per generator). The 5-way accuracy is 64.9% at 7 Hz and 69.9% at 4.3 Hz (chance 20%).
The pooled reliability diagram is within about ±0.03 of the diagonal in every bin at 7 Hz (max 0.029) and about ±0.045 at 4.3 Hz (max 0.045, the
0.7 to 0.8 bin), so it passes the frozen ±0.1. This is calibration under the same joint model that generated the data. It
validates the inference machinery, not the real bias law, the oscillator dynamics, the completeness of the hypothesis set or
equal prior odds. The posterior probabilities are model-conditional, not probabilities of real flight histories.

7 Hz confusion matrix (rows: truth; columns: call): straight 412 / 31 / 3 / 10 / 44; offset 102 / 316 / 21 / 3 / 58; turn 69 / 96 / 261 / 50 / 24;
descent 98 / 16 / 51 / 328 / 7; transient 147 / 37 / 8 / 2 / 306. The 4.3 Hz matrix is in `results/control_s43.json`.

**Matched controls at the revised noise** (amendment A7; 200 data sets per generator, same draws, `results/matched_controls.json`):

| setting | 5-way accuracy | offset/transient | descent/transient | turn/transient |
|---|---|---|---|---|
| D1, 7 Hz, 62 µs | 64.0% | 75.5% / 85.0%, fails | 89.0% / 94.5%, passes | 88.0% / 92.5%, passes |
| D1, 7 Hz, 62 µs, ρ = 0.75 | 60.3% | 76.5% / 82.5%, fails | 80.5% / 92.5%, passes | 80.0% / 90.5%, passes |
| D3, 7 Hz, 62 µs, 25 Hz bias | 47.9% | 74.0% / 75.5%, fails | 76.0% / 83.5%, fails | 78.0% / 84.5%, fails |

In the D3 setting offset/descent also fails (82.0% / 79.5%). One classification can move a 159/200 failure to a pass, so these are realised
decisions of these runs. These matched controls use the prior-bank evidence. For H3 at 7 Hz the per-data-set integration error is larger than for
the other hypotheses (§3), which mainly adds noise to individual classifications.

## 5. Physical scope and prior provenance

- **Transient prior.** Holland's seven log-ons include this very event (log-on 7). The other six were on the ground, and
  their excursions were halved for the Doppler-compensation mode. The 17 to 136 Hz range is Holland's bound for the excess at the 00:19 request (17 to 130 Hz
  for the acknowledgement). The uniform amplitude, the log-uniform 20 to 180 s time constant and the onset at the acknowledgement are my choices, not
  Holland's. So the prior is partly informed by the event under study. I did not build a six-event-only prior: it would need the
  figures digitised. The amplitude and τ variants illustrate sensitivity but cannot bound the effect of omitting this flight. A rise-then-decay onset was not modelled.
- **Offset, target vs achieved.** Under H1 (D1, frozen noise), the posterior probability that the offset is complete by 18:28:15 is 0.64, and the mean
  manoeuvre time is 164 s. The cross-track distance reached by 18:28:15 is 11.1 NM (90% 7.1 to 15.3); the target is 11.2 NM
  (7.1 to 15.5). The intercept angle actually flown (the design peak after clipping, with no time cutoff) is 52° (39 to 59),
  piling against the 60° prior bound; it is not the heading at the final burst. In D3: P(complete) 0.70,
  reached 15.1 NM (8.7 to 19.4). These are fits to the same data that motivated the proposal, so their agreement with
  Iannello's 12 NM is weak corroboration.
- **Residuals.** The fitted transient (posterior mean) gives 171 Hz at 18:27:04 and 153 Hz at 18:28:15. Its cluster means are 170.1 and
  153.5 Hz against observed means of 174.3 and 143.5. A single exponential that is still about 25 Hz up at 18:27 has to lose nearly all of it by 18:28.
  The fitted offset reaches about 165 Hz at 18:27. These are posterior fits including the observations, not held-out predictions. Neither the best
  χ² nor the D2 predictive p-value (0.30) supports a formal poor-fit conclusion.
- **D2 shape check** (adds the 273 Hz BFO; transient models only; full posterior weights). Fitted amplitude A = 129 Hz (90% 119 to 135; the best
  sampled draw is 127.5). The posterior predictive p-value of 0.30 is internal to the fit, and the bound at the 136 Hz prior edge is close.
- **Modelling limits.** Constant ground speed instead of airspeed, no wind, instantaneous roll, right-only offsets, abrupt
  vertical episodes up to 20 m/s, independent Gaussian errors except in the ρ sensitivity, and an N571-anchored baseline (the
  broad-prior variant widens its dispersion but keeps it centred on N571). Ashton §5.3 retains the 18:25:27 request BFO and cautions about the BFOs from
  18:25:34 to 18:28:15. D1 deliberately uses the later BFOs; DSTG (Table 2.1) excludes the log-on BFO and uses the 18:28 BTO and BFO.

## 6. Prior art and novelty

See PRIOR_ART.md. In short:
- Ashton 2015 (§5.3, Table 6) retains the 18:25:27 request BFO and cautions about the BFOs that follow, through 18:28:15.
- DSTG (2016, Tables 2.1 and 10.1) excludes the log-on BFO and uses the 18:25:34 BTO (anomalous R1200, σ 43 µs), the 18:28 BTOs and the 18:28 BFO,
  within its own Bayesian trajectory inference. It does not fit the 18:25:27 request delay.
- Holland (2017) documents the transient and questions the reception quality of the first (request) burst.
- Iannello (2015 proposal with others, recalled in 2017) proposed a 12 NM right offset. In March 2017 he still entertained a timed offset.
- Godfrey's July 2015 model on Duncan Steel's site discussed a 10 NM offset north of N571 and compatibility with the 18:28 BFO.
- The Malaysian safety report (2018) discusses a rising oscillator and poor reception of the request.

**Novelty: incremental.** Within the search performed, I found no published five-hypothesis evidence comparison with a separability control.
Joint BTO/BFO Bayesian inference itself is not new (DSTG). The defensible
contribution is a quantified sensitivity of the offset/transient comparison to a single timing measurement and its noise, and a
worked example of how absolute BFO calibration changes what can be said about descent.

## 7. Comparison with an independent blind analysis

After this release's results were computed and refereed, we read an independent blind analysis of the same 18:25 log-on window by another AI harness (Antigravity; unpublished, private workspace). It fits an exponential BFO transient to the six 18:25-18:28 BFOs and reports amplitude 161 +/- 14 Hz, time constant 97 +/- 17 s, settled level 112 +/- 14 Hz, and ln BF about +304 against a model with no transient.

- Agreement: both analyses find that straight flight with nothing happening fits these BFOs poorly.
- Difference: that analysis compares the transient only with a constant (no-event) model, not with a lateral offset, a turn or a descent, so it does not address the offset-versus-transient question that our frozen rule cannot decide. Its much larger ln BF follows from independent 4.3 Hz Gaussian noise on six closely spaced values; this release uses 7 Hz with correlated-error sensitivities, under which the straight-flight result is exploratory and covariance-dependent (section 2).
- Neither analysis is peer-reviewed. The comparison was made after our numbers were final and changed none of them.
