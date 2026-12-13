> Archived pre-R1 version, superseded by RESULT.md. Kept for the record; some numbers and interpretations were corrected after referee R1.

# RESULT: what the 18:25 to 18:28 UTC log-on BTOs and BFOs can and cannot tell apart

2026-12-13. Pre-registration: `FREEZE.md`. Amendments are in `FREEZE_AMENDMENTS.md`; none changed a model, prior or threshold.
Code: `code/` (`bash code/run_all.sh`). Numbers: `results/*.json`.

## Short answer

- **Straight and level with no transient (H0)** is very strongly disfavoured: ln B ≈ −16 to −18 against both the offset and the transient model, in every data set and noise setting (−24 to −40 at σ_BFO ≤ 5.5 Hz). Across 500 synthetic straight-track data sets, no alternative ever beat H0 by more than 3.7 (σ_BFO 7 Hz) or 5.1 (4.3 Hz). So something did act on the 18:27 BFOs. This was already the consensus.
- **Descent (H3)** is very strongly disfavoured under the frozen calibration: ln B ≈ −17 against the transient and −19 against the offset. This pair passes the separability control (89 to 93% correct). That exclusion needs the absolute BFO level pinned; see the post-hoc correction below. The reason is the sign: a descent lowers the BFO (−4.4 Hz per m/s here), but the 18:27 values sit about 30 Hz above 18:28. The only vertical motion that fits is a climb (H3V): P(climb) > 0.9999, about +7 m/s (1,400 fpm) for about 76 s, ln B(H3V:H4) = −1.1.
- **A single turn (H2)** is disfavoured against the transient, ln B(H4:H2) = +4.4 (strong; this pair passes the control). Against the offset it is +6.0, but that pair fails the 80% rule.
- **Lateral offset (H1) against log-on transient (H4): not settled.** On the primary data (D1, σ_BFO 7 Hz, σ_BTO 31 µs), ln B(H1:H4) = +1.6, about 5:1 for the offset. That is "positive", well short of strong, and **this pair fails the frozen separability rule at σ_BFO = 7 Hz** (77% / 88% against the 80% bar). It passes at 4.3 Hz (85% / 93%), where ln B = +2.3. The lean towards the offset comes almost entirely from the 4,600 µs-corrected 18:25:27 BTO. Drop that BTO, or give it 30 µs of extra error, or widen σ_BTO to 45 µs, and ln B falls to −1.1, +0.4 and +0.1. With the BFOs alone (D4) the transient is mildly ahead (−1.7).
- **The best-scoring model is the combination (H5: transient + offset)**, +3.5 over the transient alone and +1.9 over the offset alone (D1). The H5 pairs fail the separability rule, so this is a ranking, not a finding.

**Post-hoc correction after reading the DSTG book (see the section below).** The 18:25:27 log-on request is an R600
message. DSTG's empirical BTO σ for R600 is 62 µs, not the 31 µs I froze, and Iannello also uses 62 µs and leaves it out. With
62 µs on that one BTO, ln B(offset : transient) = −0.3 (σ_BFO 7 Hz) and +0.4 (4.3 Hz), an even split. The descent
exclusion also depends on a calibration assumption: it holds while the absolute BFO level is known to a few Hz (2 Hz
common-mode σ, frozen) or the 18:25:27 BFO is kept. With DSTG's flight-wide 25 Hz bias prior and the 18:25:27 BFO dropped
(D3), descent comes back level with the transient (−0.2 to −1.2).

**Bottom line.** The data rule out "nothing happened" and "a descent". They disfavour a single turn. They cannot reliably tell a right lateral offset from an oscillator transient. The offset's small edge depends on one corrected log-on BTO whose correction has no published uncertainty.

## Controls

**C2, forward model at 18:25:27 (PASS).** With Ashton Table 9's route (6.9°N 95.8°E, 300°, 800 km/h), the model gives BFO 141.4 Hz (table: 141). Its terms are up_air 574.5 (575), comp −556.0 (−556), down −36.8 (−37) and up_sat −1.3 (−1). The predicted BTO at that rounded point is 12,478 µs against the corrected 12,520 µs (1.4σ, inside the 93 µs gate). `results/c2_result.json`.

**C1, confusion matrix (PASS at both noise levels).** 500 prior-drawn realisations per generator, classified by largest evidence. Rows are the truth, columns the call.

σ_BFO = 7 Hz, σ_BTO = 31 µs (accuracy 64.9%, chance 20%):

| truth \ called | straight | offset | turn | descent | transient |
|---|---|---|---|---|---|
| straight | **412** | 31 | 3 | 10 | 44 |
| offset | 102 | **316** | 21 | 3 | 58 |
| turn | 69 | 96 | **261** | 50 | 24 |
| descent | 98 | 16 | 51 | **328** | 7 |
| transient | 147 | 37 | 8 | 2 | **306** |

σ_BFO = 4.3 Hz (accuracy 69.9%): diagonal 430 / 350 / 280 / 338 / 350.

Calibration of the 5-way posterior (σ 7 Hz): in all ten probability bins the observed frequency is within 0.03 of the mean posterior. The confusions are mostly honest invisibility, not miscalibration. Manoeuvres drawn from the prior often finish before 18:25:27 or start after 18:28:15, and small or fast transients have decayed before 18:27, so those realisations look like straight flight. Because the posterior is calibrated, the real-data posterior probabilities below can be read at face value.

Pairwise separability (sign of ln B right in ≥ 80% of both generators' realisations; the frozen rule):

| pair | σ 7 Hz | σ 4.3 Hz |
|---|---|---|
| offset / transient | 77% / 88%, **fails** | 85% / 93%, passes |
| straight / offset | 92% / 75%, fails | 96% / 82%, passes |
| straight / transient | 90% / 67%, fails | 91% / 73%, fails |
| turn / transient | 85% / 93%, passes | 89% / 96%, passes |
| descent / transient | 86% / 93%, passes | 88% / 93%, passes |
| offset / descent | 89% / 90%, passes | 89% / 95%, passes |
| offset / turn | 90% / 69%, fails | 88% / 77%, fails |
| turn / descent | 79% / 84%, fails | 80% / 86%, fails |
| transient / transient+offset | 85% / 74%, fails | 91% / 77%, fails |

The straight/x pairs fail only on the manoeuvre side (invisible manoeuvres called "straight"). False alarms are rare and small: under H0 the largest ln B for any alternative was 3.7. A real ln B of −16 is therefore far outside what straight flight produces, even though the frozen rule formally labels those pairs "not interpretable".

Conditional check (post hoc, labelled as such): among synthetic data that show what the real data show, an 18:27 BFO more than 20 Hz above 18:28, offset and transient realisations separate well (82% and 95% correct at 7 Hz). Their typical |ln B| there is 4 to 17. The real |ln B| of 1.6 is small even for data with this feature. The real data sit between the two templates, and neither fits cleanly (see the residuals).

## Real data

Primary set D1 (6 BFO + 6 BTO; 18:25:34 excluded), σ_BFO 7 Hz, σ_BTO 31 µs. ln Z relative to the transient (H4):

| | straight | offset | turn | descent | transient | climb/descent (H3V) | transient from request (H4H) | transient + offset |
|---|---|---|---|---|---|---|---|---|
| D1 | −16.5 | **+1.6** | −4.4 | −17.3* | 0 | −1.1 | −16.8 | **+3.5** |
| D3 (Holland: drop 18:25:27 BFO) | −15.6 | +2.9 | −4.2 | −15.9* | 0 | −0.2 | −0.3 | +4.9 |
| D4 (BFOs + log-on BTO only) | −17.4 | −1.7 | −4.1 | −18.4 | 0 | −0.9 | −17.1 | +0.5 |
| D5 (no 18:25:27 BTO) | −17.2 | −1.1 | −7.8 | −18.2 | 0 | −1.0 | −17.0 | +1.1 |

\*H3 uses both 10^6 banks combined (2×10^6), because its two banks differed by 0.35 in D1 and 0.25 in D3; the freeze set ±0.3 as the bar. All other hypotheses agree across banks to ≤ 0.09. ESS ≥ 489 everywhere except H3 (57 to 613), which is ~17 units below the leaders, so this does not affect any conclusion.

Posterior over the five primary hypotheses (equal prior odds), D1: offset 0.83, transient 0.17, turn 0.002, straight and descent < 10^-6. In D3: 0.95 / 0.05.

**Sensitivity of ln B(offset : transient)** (D1; D3 in brackets):

| σ_BFO \ σ_BTO | 20 µs | 31 µs | 31 µs + 30 µs on log-on BTO | 45 µs |
|---|---|---|---|---|
| 4.3 Hz | +6.2 (+8.6) | +2.3 (+3.7) | +1.1 (+2.2) | +0.8 (+1.8) |
| 5.5 Hz | +5.7 (+7.8) | +1.7 (+3.2) | +0.6 (+1.7) | +0.2 (+1.3) |
| 7 Hz | +5.6 (+7.5) | +1.6 (+2.9) | +0.4 (+1.5) | +0.1 (+1.1) |

Transient-prior variants (ln Z(H4) − ln Z(H1), D1 at 7 Hz / 4.3 Hz): A ∈ U[17,272] Hz (Holland's "doubled" closed-loop amplitudes) gives −0.4 / +1.0. A ∈ U[5,60] gives −4.5 / −10.3. τ ∈ logU[60,300] s gives −1.5 / −2.2. The transient only competes if large amplitudes (≥ ~70 Hz at log-on) are allowed. Its posterior sits at A ≈ 113 Hz (90% 68 to 134), against the 136 Hz prior edge, with τ ≈ 68 s (53 to 99).

**Where each model misses** (D1, posterior-mean predictions; observed BFO 142 | 176 175 172 | 144 143 Hz; BTO 12520 | 12560 12520 12520 | 12500 12480 µs):
- Transient: BFO 141 | 171 171 169 | 154 153. A single exponential that is still 25 Hz up at 18:27 cannot be back down 10 Hz lower by 18:28. Its BTO at 18:25:27 is 12,595 µs, 75 µs (2.4σ) above the corrected value. Best χ² 10.8 for 12 points.
- Offset: BFO 145 | 165 165 165 | 147 144. At about 490 kt even a 50 to 60° intercept only lifts the BFO by about 21 Hz, so the 18:27 values are about 10 Hz short. The intercept angle piles against the 60° prior edge. BTO 12,554 | 12,520 | 12,494 12,487, which tracks the flat BTO between 18:25:27 and 18:27:04. Best χ² 5.2 / 12. Offset 11 NM (90% 7 to 15) in D1 and 15 NM (9 to 19) in D3. Start 18:24:55 to 18:26:01 (median 18:25:27); P(start before 18:25:27) = 0.50 in D1 and 0.86 in D3.
- Transient + offset: BFO 147 | 173 173 172 | 148 147, best χ² 2.5 / 12.
- Straight and descent: about 149 Hz throughout; χ² 36 to 38.

**D2 shape check** (adds the 273 Hz BFO at 18:25:34, transient models only). The single exponential from 18:25:34 reaches 272 Hz with A ≈ 131 Hz. Posterior-predictive p = 0.30 (χ² 11.0 / 13). Transient + offset: p = 0.76. A transient that also raises the 18:25:27 request BFO (H4H, Holland's onset) cannot fit when the request BFO of 142 Hz is kept: p = 0.00, ln B −17 in D1. If the 142 Hz value is dropped (Holland's reading, D3), H4H and H4 are equal (−0.3). So the Ashton-versus-Holland disagreement about the request BFO decides **where** the transient starts. It hardly moves the offset-versus-transient comparison (+1.6 in D1, +2.9 in D3).

## Post-hoc sensitivity from the DSTG book (not frozen; added after reading Davey et al. 2016, §5.2-5.3)

`code/posthoc.py` → `results/posthoc_dstg.json`. ln Z relative to the transient (H4):

| data, σ_BFO | variant | straight | offset | turn | descent | climb/descent | transient+offset |
|---|---|---|---|---|---|---|---|
| D1, 7 Hz | log-on (R600) BTO σ 62 µs | −17.0 | **−0.3** | −6.8 | −18.0 | −1.0 | +1.8 |
| D1, 4.3 Hz | log-on (R600) BTO σ 62 µs | −40.6 | **+0.4** | −7.9 | −35.7 | +2.3 | +4.4 |
| D1, 7 Hz | BFO common bias σ 25 Hz | −10.9 | +1.7 | −5.0 | −7.3 | −1.5 | +4.4 |
| D1, 7 Hz | both | −10.9 | 0.0 | −6.7 | −7.4 | −1.4 | +2.5 |
| D3, 7 Hz | log-on BTO σ 62 µs | −16.1 | +0.6 | −6.6 | −16.7 | −0.1 | +2.8 |
| D3, 7 Hz | BFO common bias σ 25 Hz | −9.1 | +2.4 | −1.5 | **−1.2** | −1.1 | +4.1 |
| D3, 4.3 Hz | both | −27.3 | −0.1 | −0.4 | **−0.2** | 0.0 | +3.1 |

What this changes. (1) With DSTG's published R600 noise on the one log-on BTO, the offset's lean over the transient disappears
(−0.3 to +1.3 across D1/D3 and both σ_BFO). The R600 value is better grounded than my frozen 31 µs, so the frozen +1.6 should
be read as an upper bound on the lean. (2) "Straight with no transient" stays very strongly disfavoured (≤ −9 in every
variant). (3) Descent stays excluded while the BFO's absolute level is pinned, either by the 18:25:27 request BFO (D1: −7 to
−36) or by a tight bias (frozen 2 Hz, supported by the lane's Table 9 test, where the model matches every cruise row to
≤ 1.35 Hz). If both are released (D3 with a 25 Hz bias), a descent that starts after 18:27 fits as well as the transient,
because only the 18:27-to-18:28 drop is left to explain. (4) Turn: −5 to −8 in D1, but only −0.4 to −1.5 in D3 with the free bias.

## What the data can and cannot distinguish

Can, with the stated models and noise:
1. "Nothing happened": excluded (ln B ≤ −15 everywhere; never seen under H0 in 1,000 synthetic sets).
2. A descent alone: excluded (−17 to −19; a separable pair) as long as the absolute BFO level is pinned by the 18:25:27 request BFO or a few-Hz bias calibration. Without both, it is not excluded (post-hoc table). A climb of about 7 m/s for about 1 to 2 minutes fits the BFOs about as well as the transient.
3. A single sustained turn: disfavoured (−4.4 against the transient; separable).

Cannot:
4. Right lateral offset against oscillator transient (with DSTG's 62 µs R600 BTO noise the Bayes factor is −0.3 to +1.3, an even split). The 18:25 to 18:28 messages do not separate them reliably at σ_BFO = 7 Hz, and the real Bayes factor (+1.6, about 5:1 for the offset) is within what the two models produce for each other's data (39 to 48% of synthetic offset or transient sets give |ln B| < 1.6). The sign depends on whether the 4,600 µs log-on correction is exact to better than ~30 µs. If it is, and σ_BTO is really 31 µs or better, the offset is modestly favoured (+1.6 to +6). If not, the two are a coin toss. Neither model fits cleanly alone; the combination fits best but cannot be separated from either part.
5. Offset against climb, transient against climb, offset against turn: within ~1 unit or failing the separability rule.

## How this differs from prior work

- Ashton et al. 2015 and Holland 2017 (DSTG) treat 18:25:34 to 18:28:15 as log-on artefacts and discount them. Holland documents the transient on seven 9M-MRO log-ons but does not test it against a manoeuvre, or use the BTOs, for this window.
- Iannello (2015 proposal, recalled on his blog in Feb 2017) showed that a well-timed ~12 NM right offset fits the BTOs and all BFOs except 273 Hz. He later dropped the offset and used only the 18:28:15 BFO. That work gives single best fits without evidence ratios or noise sensitivity.
- DSTG book (Davey et al. 2016, open access): Table 2.1 marks the 18:25 log-on BFO "available but cannot be used" (equipment not in steady state) and uses the 18:25 and 18:28 BTOs and the 18:28 BFO. §4 notes that the 18:25/18:28 BTO arcs sit closer to the 18:02 radar point than the filtered speed predicts, which suggests a slow-down between 18:02 and 18:22. It also says the 18:22 radar fix was not used numerically. Its particle filter samples generic turns, speed and altitude changes, but it does not compare a lateral offset with a transient, and it uses none of the 18:25:34-18:27:08 BFOs. §5.2 gives BTO σ 29 µs (R1200) and 62 µs (R600); §5.3 gives BFO σ 4.3 Hz empirical and 7 Hz used, with a 25 Hz bias prior.
- New here: all five hypotheses as explicit models with sourced priors, scored jointly on the BTOs and BFOs; a confusion-matrix and calibration control showing which pairs the seven messages can separate at all; and the finding that the offset's edge over the transient rests on the corrected 18:25:27 BTO. The posterior offset (11 to 15 NM, starting around 18:25:27) independently recovers the size and timing Iannello proposed. The DSTG book was read for this release (OAPEN copy).

**Novelty verdict: incremental, unchanged after reading DSTG.** The hypotheses and the noise values are prior art. DSTG and Iannello both already give the R600 log-on BTO 62 µs, and DSTG already treats the 18:25 BFO as unusable. What appears new in public is the explicit hypothesis comparison: a confusion-matrix and calibration control showing which pairs these seven messages can separate, and Bayes factors with their sensitivities. The headline is a well-characterised "cannot distinguish" for offset against transient (an even split at DSTG's noise), a robust exclusion of "no event", and an exclusion of "descent alone" that is conditional on BFO calibration. My frozen primary BTO noise for the R600 message was less conservative than DSTG's, and the post-hoc table corrects that.

## Caveats

- Flat-earth local kinematics, constant ground speed, no wind change over 6 minutes; turn rate uses ground speed for TAS.
- Independent Gaussian errors, including the two bursts at 18:27:04. If those two are correlated, the 18:27 BFO cluster counts for less and every |ln B| shrinks.
- The transient prior relies on Holland's seven log-ons. MH370's own outage (20 to 78 min) and SDU temperature may differ. The A ≤ 272 Hz variant shows the transient catching up.
- The offset model uses a fixed right offset with return to the original track; left offsets, speed changes and a heading-select manoeuvre were not modelled.
- The 18:27 to 18:28 BTOs are themselves inside the window Ashton §5.3 says to discount (D4 drops them).
