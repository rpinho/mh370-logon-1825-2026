# MH370 18:25 to 18:28 UTC SATCOM log-on: what the BTOs and BFOs can and cannot tell apart

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25210421.svg)](https://doi.org/10.5281/zenodo.25210421)

Latest version: [10.5281/zenodo.25210421](https://doi.org/10.5281/zenodo.25210421) · all versions: [10.5281/zenodo.25162533](https://doi.org/10.5281/zenodo.25162533)

## Corrections (v1.1, 2026-12-14)

An independent citation audit found errors in how this release described two sources. I checked them and fixed them:

- PRIOR_ART.md said DSTG assigns 62 µs to the 18:25:27 R600 request BTO and keeps that delay in its fit, in contrast with
  Iannello. That is wrong. DSTG Table 10.1 (Davey et al. 2016, p. 88) has no 18:25:27 entry. For 18:25 it fits the 18:25:34
  anomalous R1200 BTO with σ 43 µs. The 62 µs is DSTG's general σ for R600 messages (§5.2, p. 27). Neither DSTG nor Iannello
  fits the request delay, so our 62 µs row is a sensitivity of ours, not a reproduction of DSTG. PRIOR_ART.md, the prior-art
  paragraph below and RESULT.md section 6 now say this. `referee/RESPONSE.md` keeps the old wording as part of the review record.
- The Malaysian Safety Investigation Report entry in PRIOR_ART.md is now read directly (§2.5.3, Figs 2.5B and 2.5C), not
  only cited through the referee.
- PRIOR_ART.md put Iannello's view that the offset is unnecessary without N571 in his 21 Feb 2017 article. It is in his
  comment on that post of 23 Feb 2017 ("Without the N571 assumption, the need for the lateral offset disappears."), and
  the entry now says so.
- After a blind review of these corrections, rows and sentences that cite "DSTG R600" for the 62 µs case now add
  "σ value only; DSTG does not fit this delay" (README results table, the RESULT.md summary and its post-hoc table).

The audit also said the "about 3 minutes" settling time comes from the Safety Investigation Report and not from Holland.
Holland 2017 §V-A does say log-ons 6 and 7 "suggest a settling behavior of approximately 3 minutes duration", so that
attribution stays. The report gives three minutes too.

No code, data or result changed.

Status: two rounds of blind clean-room AI referee review (`referee/R1_REFEREE_REPORT.md`, `referee/R2_REFEREE_REPORT.md`,
`referee/RESPONSE.md`): R1 REVISE with 3 fatal items, all addressed; R2 REVISE with no fatal items. R2's non-fatal fixes are applied
here and were not re-reviewed. Not peer-reviewed. The pre-registration is FREEZE.md, which is unchanged and is an author-reported internal freeze with
no independent date stamp. Every later change is in the dated ledger FREEZE_AMENDMENTS.md.

Deviations from the registered order: two real-data ln Z values were seen during timing tests before the controls
finished. The 7 Hz control finished 15 s before the real-data run started, and the 4.3 Hz repeat 276 s after it started
(FREEZE_AMENDMENTS.md D1, D2; TIMELINE.md). The importance-sampling estimator used for the headline numbers was adopted after R1.

## Question

After the roughly one-hour SATCOM outage, MH370's terminal logged on at 18:25:27 and sent seven messages up to 18:28:15
(Ashton et al. 2015, Table 1). Their BFOs were 142, 273, 176, 175, 172, 144 and 143 Hz. Their BTOs were 12,520 µs (the log-on
request, 17,120 µs minus the 4,600 µs log-on offset), 51,700, 12,560, 12,520, 12,520, 12,500 and 12,480 µs. Public analyses
have read the 18:27 to 18:28 BFO pattern as an oscillator warm-up transient, a lateral offset (about 12 NM right of N571), or
a turn or descent. Taken together with honest noise, which of these do the data distinguish?

## Method in brief

There are five hypotheses on a shared straight-track baseline (radar-informed priors along N571): straight (H0), right lateral
offset (H1), single turn (H2), descent (H3), and a decaying BFO transient (H4). The transient's amplitude range uses Holland's
2017 bounds for the 00:19 log-on (17 to 136 Hz); the uniform amplitude, log-uniform 20 to 180 s time constant and onset are my choices.
Holland's seven log-ons include this event, so the prior is partly informed by it. The secondaries are climb-or-descent (H3V), a transient from the
request (H4H), and transient plus offset (H5). The forward model reproduces Ashton Tables 3 and 9. The Gaussian likelihood
uses σ_BTO 31 µs, σ_BFO 7 Hz, and common-mode BTO and BFO terms. The 18:25:34 message is excluded from the Bayes factors, so the main data set (D1) uses six of the seven bursts. The
evidence comes from replicated adaptive importance sampling, with SE and ESS reported. A frozen interpretation rule applies:
a pair counts only if synthetic data from each side are classified correctly at least 80% of the time (σ_BFO 7 Hz, 500 per
generator).

## Result

**Frozen pair decisions** (D1, frozen noise; ± is integration error):

| pair | ln B | separable (C1, 7 Hz) | reading |
|---|---|---|---|
| descent vs transient | −17.3 ± 0.01 | yes, 86.0% / 93.2% | transient favoured, conditional on the request BFO pinning the absolute level |
| offset vs descent | +19.0 ± 0.02 | yes, 89.4% / 90.0% | offset favoured, same condition |
| turn vs transient | −4.5 ± 0.02 | yes, 85.4% / 93.0% | transient favoured, same condition |
| offset vs climb-or-descent (H3V) | +2.7 ± 0.04 | yes, 84.8% / 84.2% | offset favoured; fails the matched control at 62 µs (+0.6; 88.5% / 79.5%) |
| offset vs transient | +1.6 ± 0.02 | **no**, 77.2% / 88.2% | not decidable |
| straight vs each primary alternative | −12.1 to −18.2 (vs descent +0.8) | **no** | not decidable under the rule; exploratory below (straight vs H4H and vs H5, secondary, pass) |
| offset vs turn, turn vs descent | +6.1, +12.9 | **no** | not decidable |

These are model-conditional odds, not physical exclusions. Drop the 18:25:27 request BFO, put 62 µs on the request BTO and allow
a 25 Hz BFO bias (DSTG's prior width), and descent vs transient becomes −1.2 and turn vs transient −1.3. In the matched control for
that setting both pairs then fail the empirical rule (76.0% / 83.5% and 78.0% / 84.5%).

### Fragility of the offset-versus-transient Bayes factor, ln B(H1 : H4)

Prior-bank values except the rows marked IS (replicated importance sampling). Bank values outside the frozen noise grid are single-bank, to 0.1 only.

| variant | D1 | D3 (request BFO dropped) |
|---|---|---|
| frozen: σ_BFO 7 Hz, σ_BTO 31 µs | +1.6 | +2.9 |
| σ_BFO 4.3 Hz | +2.3 (IS +2.4) | +3.7 |
| σ_BTO 20 µs | +5.6 | +7.5 |
| σ_BTO 45 µs | +0.1 | +1.1 |
| request BTO σ 43 µs | +0.4 | +1.5 |
| **request BTO σ 62 µs (DSTG R600; σ value only, DSTG does not fit this delay; post hoc)** | **−0.3** (4.3 Hz: +0.4) | **+0.6** (4.3 Hz: +1.3, bank only) |
| request BTO dropped | −1.1 | |
| BFOs plus request BTO only | −1.7 | |
| time-correlated BFO errors ρ 0.75 (31 / 62 µs), IS | +1.5 / −0.3 | |
| broad radar prior (31 / 62 µs), IS | +1.0 / −0.7 | |
| recovered 18:25:34 BTO 12,600 µs (31 / 62 µs), IS | +1.0 / −0.8 | |
| transient amplitude up to 272 Hz | +0.4 (4.3 Hz: −1.0) | +1.7 (4.3 Hz: +0.5) |
| transient amplitude 5 to 60 Hz | +4.5 | +5.8 |
| transient τ 60 to 300 s | +1.5 | +2.8 |

The offset's lead rests on the corrected request BTO and the noise assumed for it, and on the transient amplitude prior. A
matched control at 62 µs shows that offset and transient are not separable from these messages there (76% / 85%, 200 per
generator). The real-data value at 62 µs is −0.3. Both fits leave residuals in the 18:27 cluster (the transient's mean there is
170.1 Hz against 174.3 observed, and the offset reaches about 165 Hz), but no formal poor-fit conclusion follows. If H1 is assumed, the offset reached by 18:28:15 is 11.1 NM (90% 7.1 to 15.3),
and the probability that the manoeuvre is complete by then is 0.64.

### Exploratory: straight flight

The empirical rule fails for every pair of straight flight with a primary alternative, because many prior-drawn manoeuvres are nearly invisible. Under H0, no
alternative exceeded ln B 5.1 over H0 in 500 synthetic data sets per noise level. On the real data straight flight scores
−16.5 against the transient, but this depends on the covariance: −7.1 with time-correlated errors (31 µs), −9.1 with the request BFO
dropped, 62 µs on the request BTO and a 25 Hz bias, and −4.1 with those settings plus correlated errors. This suggests that something acted on the 18:27 BFOs. It is not a frozen decision.

## Controls and numerical checks

- C2: 141.4 Hz at 18:25:27 against Table 9's 141 (every term within 1.3 Hz). PASS.
- C1: 5-way accuracy 64.9% at 7 Hz and 69.9% at 4.3 Hz (chance 20%). The pooled reliability diagram is within about ±0.03 of the
  diagonal (7 Hz) and about ±0.045 (4.3 Hz). PASS. This is calibration within the generating model, not of real flight histories.
- Matched controls at 62 µs, with ρ 0.75, and in D3 with a 25 Hz bias: `results/matched_controls.json`.
- Numerical stability: the prior-bank evidence is unstable for descent (two banks differ by up to 2.4, ESS down to 2). All
  headline values now come from replicated importance sampling, where every primary entry has SE ≤ 0.07 except the
  turn hypothesis at 4.3 Hz, which is bracketed (`results/isrep_table.md`).

## Prior art and novelty

Ashton et al. 2015 retain the 18:25:27 request BFO and caution about the BFOs that follow, through 18:28:15. The DSTG book (Davey et
al. 2016, Tables 2.1 and 10.1) excludes the log-on BFO and uses the 18:25:34 BTO (anomalous R1200, σ 43 µs), the 18:28 BTOs and the 18:28 BFO; it
does not fit the 18:25:27 request delay. Holland 2017 documents the transient
and questions the reception quality of the request burst. Iannello (2015 proposal with others, recalled in 2017) and
Godfrey (2015) discussed 10 to 12 NM offsets right of or north of N571. Details: PRIOR_ART.md. **Novelty: incremental.** Within the search
performed, I found no published five-hypothesis evidence comparison with a separability control; joint BTO/BFO Bayesian inference is not new. The contribution is the quantified dependence of
offset-vs-transient on one timing measurement, and of descent on absolute BFO calibration.

An independent blind analysis by another AI harness (Antigravity, unpublished), read after these results were final, also finds that straight flight with nothing happening fits poorly; it tests a transient only against a no-event model, not against an offset. See RESULT.md section 7.

## Reproduce

Full recomputation from empty outputs (the shipped `results/` is moved aside to `results_prev_<time>/`, not deleted):

    FRESH=1 PY=python3 JOBS=6 bash code/run_all.sh

Reduced demonstration, as run for this revision (`results/fresh_rerun_check/`):

    FRESH=1 NREAL=100 NREAL_MATCHED=20 IS_JOBS=results_prev_<time>/fresh_rerun_check/is_jobs.txt PY=python3 JOBS=6 bash code/run_all.sh

Without `FRESH=1`, every stage skips outputs that already exist. On a fresh checkout it therefore **reuses** the shipped
importance-sampling files, diagnostic grid and matched controls instead of recomputing them, and `summ_isrep.py` summarises
every file present. Use `FRESH=1` whenever counts, settings or code change. On a loaded machine, raise `RETRIES` and `RETRY_SLEEP` (for example 30 and 60): stages that are killed then resume from their finished outputs. The prior banks (about 2.5 GB) are not shipped. They are
regenerated with fixed seeds and are not keyed by code version, so `FRESH=1` also moves any existing `banks/` aside.

This needs numpy and scipy. The runner writes `results/run_meta.json` (versions, counts, C1 status, code hash). The shipped results
predate that manifest. `results/production_meta.json` (from `code/production_meta.py`) records what is and is not on record for them:
counts, the C1 status reconstructed from the shipped calibration (PASS at both noise levels), the estimators, and the missing records.
`real.json` holds prior-bank values, including its posterior summaries; the headline ln B values come from the IS files.
Results are deterministic for given seeds and counts; bitwise identity across platforms and library versions is not guaranteed.
A reduced NREAL uses the first NREAL synthetic data sets. At NREAL=100 the 4.3 Hz calibration failed in one bin (0.110), and the
pair table then marks its decisions as provisional.

## Reuse and licence

CC BY 4.0 for the original text, code and results (LICENSE). Third-party data transcribed from Ashton et al. 2015 (open access,
CC BY 3.0, https://creativecommons.org/licenses/by/3.0/) remain under that licence with credit to the authors: the Table 1 message
values (in `code/lib.py` and `code/model.py`), satellite positions and velocities and the AES ground position (Tables 2 and 4, in
`code/model.py` and `code/test_c1.py`), the BTO calibration and bias (Table 3), the BFO bias (Table 5) and the Table 9 BFO terms
(`code/model.py`, `code/test_c1.py`, `code/c2_check.py`). Noise values and priors are cited from Davey et al. 2016 (CC BY-NC 4.0),
Holland 2017 and Iannello 2017; no text or figures from these are reproduced. This is a provenance statement, not a rights determination.
