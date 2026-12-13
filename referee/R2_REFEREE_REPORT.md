# Round 2 referee report on the MH370 log-on comparison

## 1. Executive assessment

**Minor revision.** The main numerical result survives. With the frozen D1 likelihood and the empirical 80% rule applied in both directions, exactly three of ten primary pairs qualify. My independent log Bayes factors are +18.98 for offset over descent, +17.36 for transient over descent and +4.41 for transient over turn. The authors obtain +18.96, +17.33 and +4.47. None identifies the actual manoeuvre or oscillator history. Straight flight against each primary alternative fails the rule. Its separate exploratory treatment is appropriate.

The most informative finding is how much the interpretation depends on one burst. Raising the request timing SD from 31 to 62 µs changes my offset/transient result from +1.63 to −0.32. Discarding its frequency and widening the common bias at 62 µs leaves only about 1.2 to 1.3 log units against descent and turn relative to the transient. The matched controls then fail for both. These statements concern the six retained bursts and the specified priors.

I would keep the main analysis. The remaining work concerns inaccurate summaries of the literature, precision and scope of numerical claims, and the distinction between regenerating results and reusing supplied files. I see no fatal defect in the revised primary comparison.

## 2. Round-one disposition

| R1 required item | Status | Basis |
|---|---|---|
| 1. Frozen interpretation | Fixed | Both leads respect all ten primary decisions. H1/H3V is correctly secondary and interpretable. The timing deviations and conditional scope are prominent. A later overgeneralisation about H0 needs a qualifier. |
| 2. Calibration and separation | Fixed | Three matched settings now exist. The correlation sensitivity and model-conditional calibration language address the issue. Treat a failed empirical threshold as a decision for that run. |
| 3. Evidence stability | Fixed for the headline | Replicated IS supersedes the unreliable bank estimates. All primary 7 Hz comparisons checked here are stable enough for the conclusions. The three low-ESS H2 entries at 4.3 Hz are marked. See (h) for remaining reporting discrepancies. |
| 4. Priors and physics | Partly fixed | Broader dispersions, recovered delay and achieved displacement are supplied. RESULT §5 discloses data reuse. No event-independent prior was built. Explicit limits suffice here. README still misattributes the distributions. |
| 5. Numerical and source reconciliation | Partly fixed | Most tables and diagnostics check out. See (g) and (h) for exceptions. |
| 6. Reproduction | Partly fixed | Assertions, dated ledger, improved C1 status and keyed C1 arrays are in the code. The release lacks promised metadata and other caches bypass recomputation. |

For the nine separately answered R1(h) points, **h1 partly fixed** (correct scope, tiny rounding issue), **h2 fixed** (tested H0 values), **h3 fixed** (rates, signs and secondary decisions), **h4 partly fixed** (corrected sensitivities, remaining blanket strength statement), **h5 partly fixed** (fit language improved in RESULT, residual claim in README), **h6 fixed** (offset completion and displacement), **h7 partly fixed** (amplitude stored, omitted-mass claim too broad), **h8 fixed** (selection and counts), **h9 partly fixed** (leaf counts removed, a reduced-run assertion still lacks a record). The R1(i) wind and magnetic scope and reuse notice are addressed in LICENSE. Cache handling and metadata remain partial. The cross-platform caveat is adequate.

## 3. Detailed audit

### (a) Freeze and chronology

I read the six current narratives, archival result, both referee documents, all 16 code files, licence, citation file and result tables. I parsed all 12 top-level JSON files and 128 individual IS records. There is no independent timestamp or execution history that can establish the freeze order. The stated 09:41:17 freeze precedes the listed 09:42:21 C2 result. The analyst knew the observations and had scanned track and vertical rate. The timing prints at about 09:57 already gave ln B(H1/H0) about +18.1. The 7 Hz control reportedly finished 15 seconds before the main run began at 10:12:58, the 4.3 Hz repeat 276 seconds after it began. Thus the internal freeze is plausible, the full controls-first sequence was broken, and the summaries disclose this. I found no evidence that the decision threshold was tuned.

B4 is a justified post-hoc sensitivity. A5–A8 are subsequent checks or estimator changes. “Frozen” properly describes the main hypotheses, likelihood and decision rule. The estimator now used on real data is post hoc. C1 still tests the bank classifier. The ledger should say only D1 exceeded 0.3 in B3 (0.348 versus 0.250), and distinguish pooling from a successful independent recheck. The reported pair table time precedes the final IS summary write. Recalculation confirms consistency, though these times alone cannot establish lineage. The response overstates the detail of the opening disclosures, which omit the exact 15 s interval.

### (b) Forward model

I extracted the local Ashton PDF and read Tables 1–4, 6 and 9. My independent implementation in `_referee_audit/ind.py` rotates the satellite into the aircraft meridian, projects the line of sight onto local velocity components, and subtracts horizontal compensation for a stationary equatorial satellite at 64.5° E. I used WGS-84, c = 299792.458 km/s and 1646.6525/3615.1525 MHz. The round-trip delay in µs is twice the sum of the aircraft and Perth slant ranges in km times 10⁶/c, with −495679 added. The 17 gate bursts give −495679.071 µs mean bias and 31.090 µs sample SD. The separate log-on correction is 17120 − 4600 = 12520 µs (§3.3 and Table 6).

| 18:25:27, 6.9° N, 95.8° E, 300°, 800 km/h, 10.7 km | Aircraft | Sat. uplink | Downlink | Compensation | Satellite + AFC | Bias | Total Hz |
|---|---:|---:|---:|---:|---:|---:|---:|
| Ashton Table 9 | 575 | −1 | −37 | −556 | 11 | 150 | 141 |
| Independent | 574.462 | −1.266 | −36.791 | −556.009 | 11 | 150 | 141.396 |

Measured BFO is 142 Hz. Predicted BTO is 12477.573 µs, low by 42.427 µs, inside the 93 µs gate. C2 passes. The wider test asserts cruise totals, with maximum error 1.35 Hz. Agreement given the tabulated AFC contribution cannot establish a 2 Hz bias SD.

Table 4 brackets the interval with 18:25 and 19:40. Separate position and velocity splines give ECEF km (18136.752, 38071.768, 1149.224) at the request and (18137.071, 38071.571, 1153.628) at the end. Despite the comment, velocity is fitted separately from the position derivative. A local cubic Hermite interpolant constrained by both endpoint velocities changes position by at most 5.48 m and the fixed Table 9 aircraft calculation by less than 0.049 Hz and 0.018 µs at the five D1 epochs. This supports numerical adequacy between knots. Actual orbit error and the assumed linear AFC change from 11 to 10.42 Hz remain unmeasured.

### (c) Messages and stochastic assumptions

| UTC | Channel and event | BFO Hz | Raw BTO µs | Treatment |
|---|---|---:|---:|---|
| 18:25:27 | R600 request | 142 | 17120 | Corrected delay and frequency in D1 |
| 18:25:34 | R1200 log-on/off ack | 273 | 51700 | D2 adds frequency only, D1ack adds recovered delay only |
| 18:27:04 | R1200 eleven octets | 176 | 12560 | D1 |
| 18:27:04 | R1200 four octets | 175 | 12520 | D1 |
| 18:27:08 | R1200 ack | 172 | 12520 | D1 |
| 18:28:06 | R1200 access request | 144 | 12500 | D1 |
| 18:28:15 | R1200 ack | 143 | 12480 | D1 |

All six later messages are IOR-R1200-0-36ED. D3 drops the request frequency, D4 retains six frequencies and the request delay, D5 drops only that delay. The raw acknowledgement delay is unusable as an ordinary range. Five is the unique plausible integer near 12.5 ms in 51700 − N × 7820, yielding 12600 µs. Using 43 µs there changes H1/H4 to +0.977 or −0.767. Omitting the 131 Hz rise in seven seconds avoids an automatic loss for the specified pure motion models. It also removes a strong startup clue. D2 reuses that frequency in the fit, so its predictive check is internal.

Davey et al. §§5.2–5.3 and Table 5.1 give 29 µs ordinary R1200, 62 µs R600, 43 µs anomalous R1200, 4.3177 Hz trimmed and 5.4840 Hz untrimmed in-flight BFO dispersion, conservative 7 Hz and 25 Hz SD about a tarmac bias. The book pools frequency statistics across channels. The release uses 31 µs later, even in the 62 µs test. Each timing variance also receives 8² in the common component, giving 62.51 µs marginal at the request. Adding 30 µs in quadrature to 31 gives 43.14 µs. None simulates a signed shift of the correction. The 25 Hz sensitivity around 150 Hz borrows a prior width without conditioning on earlier flight data. The book's rationale for neglecting correlations assumes typical hour-long gaps, unlike this window. The illustrative ρ applies to the independent variance within each cluster, with the common term added separately.

### (d) Physical models

The nominal extrapolation advances 10 NM past MEKAR then 195 s at 490 kt along 296°. The broader Gaussian doubles position and speed SD and changes track SD from 4° to 10° while keeping the same centre. It remains N571-centred. DSTG Ch. 4 avoided quantitative reliance on the isolated last fix. The local mapping is serviceable for these templates, though the archival 10 m bound is unsupported. A 42 km north displacement changes the east scale by roughly 0.075% at 6.5°, about 31 m per 42 km east.

At 490 kt the 10–25° banks give rates of about 0.39–1.04°/s and radii 37–14 km. A 60° turn takes 153–58 s. Two 25°-bank arcs and the intervening leg for 12 NM at 60° take about 153 s. H1 subtracts both arc widths and clips the angle correctly. A return to parallel flight in this window is feasible but restrictive. Displacement is relative to the draw's own baseline. The variable called achieved angle is the clipped design peak, without a time cutoff. H2's +114° is also the fitted target change. Neither statistic directly measures heading at the final burst. Instantaneous roll, constant ground speed and zero wind limit physical inference.

Vertical sensitivity is +4.396 Hz per m/s upward. A descent during the high cluster lowers the prediction, whereas a later descent can produce the drop with a floating level. H3/H3V change altitude consistently. Abrupt endpoints and up to 7.2 km of climb from 10.7 km make these broad templates. H3V includes both signs.

Holland §V, Table II and Figs. 7–8 support a positive excess and decay over minutes. Log-on 7 is this event. The other six were on the ground with excursions halved to account for compensation. The 00:19 bounds are 17–136 Hz for the request and 17–130 for the acknowledgement. The adopted uniform 17–136 at the acknowledgement, independent log-uniform 20–180 s time constant and exact onset are analyst choices. A 180 s time constant retains 37% after three minutes. H4H also forces a positive request excess. Neither models an initial rise. The amplitude and duration variants illustrate sensitivity but cannot bound the effect of omitting this flight. No independent transient validation should be inferred.

### (e) Independent integration and replicated IS

I used no release modules, draws or results in the real-data calculation. The script reads the extracted tables, uses complex north/east coordinates with integrated circular arcs, and evaluates normalised Gaussian densities in double precision. I used 12 independent scrambled Sobol nets of 32768 points per model, 393216 total per model. For H0 and H3 I mixed the track prior equally with a copy shifted +2.8 SD, correcting by the exact density ratio. Other dimensions follow the stated priors. I averaged densities before taking logs. The uncertainties below are replicate SDs of log ratios divided by √12, approximate integration errors. Full values including absolute ln Z are in `_referee_audit/ind.log`.

**Log evidence relative to H4 at 7 Hz**, independent estimate ± SE followed by release IS in parentheses. Delay SDs are request/later. Default common terms are 2 Hz and 8 µs.

| Data and noise | H0 | H1 | H2 | H3 |
|---|---:|---:|---:|---:|
| D1 31/31 | −16.527 ± .004 (−16.529) | +1.625 ± .024 (+1.623) | −4.413 ± .018 (−4.473) | −17.359 ± .010 (−17.332) |
| D1 62/31 | −17.004 ± .003 (−16.998) | −.325 ± .020 (−.319) | −6.784 ± .021 (−6.765) | −17.907 ± .007 (−17.877) |
| D1 62/29 | −16.995 ± .003 | −.323 ± .021 | −7.332 ± .022 | −17.897 ± .007 |
| D3 62/31, 25 Hz | −9.110 ± .001 (−9.113) | +.362 ± .007 (+.352) | −1.311 ± .015 (−1.336) | −1.230 ± .009 (−1.228) |
| D1 31/31, ρ .75 | −7.116 ± .002 (−7.120) | +1.552 ± .010 (+1.542) | −2.827 ± .005 (−2.831) | −8.528 ± .004 (−8.537) |
| D3 62/31, 25 Hz, ρ .75 | −4.052 ± .001 (−4.050) | +.408 ± .004 (+.410) | −1.937 ± .006 (−1.945) | −1.929 ± .008 (−1.909) |

Independent H4 ln Z is −55.490 and −53.517 in the first two rows. The largest discrepancy there is 0.060 for the frozen turn, about two combined SEs. Several differences exceed one quoted SE. The tenth-place conclusions are sound, although a last digit can change. Using 29 µs on the five ordinary delays barely affects H1/H4 but shifts H2/H4 by −0.55.

In `isrep.py` the 50% prior component bounds prior/proposal weights by two. Only shared nuisance coordinates are replaced. The widened prior is correctly used in the target density. Pilot fitting is separate from estimation. The final draws share a fitted proposal and use fresh random draws. Four replicates give only three degrees of freedom for each SE. `_referee_audit/check.py` recomputes every pooled ln Z and replicate SE, checks differences and flags, and cross-checks the grid against real.json. All 128 records have four replicates of 200000 draws. Pooled ESS values agree between files, but weights are not shipped for independent reconstruction. In D1 at 7 Hz the minimum ESS across eight hypotheses is 518 at 31 µs and 530 at 62 µs. H2 minima 103, 73 and 97 at 4.3 Hz justify caution. No decision here requires precise low-noise H2 integration.

### (f) Controls and calibration

I verified the 5- and 8-class traces, row totals and all two-direction threshold flags. Primary traces are 1623 and 1748 out of 2500, eight-class accuracies 57.675% and 62.05%. The passing primary sign rates at 7 Hz are H1/H3 89.4/90.0%, H2/H4 85.4/93.0%, H3/H4 86.0/93.2%. H1/H4 gives 386/500 and 441/500. Its 4.3 Hz result passes at 85.0/93.4%. The 7 Hz threshold binds.

The pooled one-hot versus softmax reliability calculation is sensible for the balanced prior mixture. The freeze's wording about binning only the true class would be ill-defined literally. There are 12500 dependent entries from 2500 observations, with minimum bin sizes 121 and 130. Maximum discrepancies are .028762 and .045021. Both comfortably pass .1. This tests average internal calibration of the bank method, with possible class-specific errors. It gives no assurance about equal model odds, real covariance or the four-replicate estimator on every simulated data set.

Matched settings use the correct generator and fitting covariances, the first 200 latent tracks per generator and new noise draws. H4H and H5 are not generated. Exact percentages prevent threshold ambiguities.

| Setting | Accuracy | H1/H4 | H3/H4 | H2/H4 |
|---|---:|---:|---:|---:|
| D1 62 | 64.0% | 75.5/85.0 | 89.0/94.5 | 88.0/92.5 |
| D1 62, ρ .75 | 60.3% | 76.5/82.5 | 80.5/92.5 | 80.0/90.5 |
| D3 62, bias 25 | 47.9% | 74.0/75.5 | 76.0/83.5 | 78.0/84.5 |

The last setting fails all three, and H1/H3 also fails at 82.0/79.5%. For 151/200 the approximate 95% Wilson interval is 69–81%, spanning the bar. One classification can change a 159/200 failure or a 160/200 pass. Keep the realised decisions while avoiding a population claim. The post-hoc cluster selection yields 23/28 and 58/61 with median absolute ratios on the log scale of 4.15 and 16.65. These small subsets illustrate that the prior-average experiment answers a broader question than classification near this specific signal. The H0 tail bound 1 − .05^(1/500) ≈ .006 applies to zero exceedances of a fixed sufficiently high threshold under that generator. It does not transfer to the −4.1 sensitivity, which uses different data and noise.

**Independent classification check.** In `_referee_audit/match.py` I retained the authors' seed-9 H1 and H4 generator predictions and reproduced their noise streams. I replaced both fitting banks with independent 65536-point Sobol prior samples from my forward implementation and summed likelihoods using whitened squared distances. At 31 µs I get **386/500 and 439/500**, at 62 µs **151/200 and 171/200** versus the release's 151/200 and 170/200. Both failures reproduce. This is a check of integration on the same simulated observations. I did not independently regenerate the whole full-size confusion study.

### (g) Precedents and novelty

**Incremental** is fair within the search performed. I searched for the times, lateral offsets, OCXO transients, Bayes factors and comparative trajectory fits. I found no identical five-model evidence comparison with a prior-predictive decision study. A broader priority claim for joint timing and frequency inference would be untenable.

* [Ashton et al.](https://doi.org/10.1017/S037346331400068X) §5.3 and Table 6 explicitly **retain** the 18:25:27 frequency. The caution through 18:28:15 concerns subsequent frequencies. §3.3 identifies the anomalous acknowledgement timing. Both summaries conflate Ashton with [DSTG](https://doi.org/10.1007/978-981-10-0379-0), whose Table 2.1 excludes the log-on frequency and retains timing and frequency at 18:28. DSTG already performs Bayesian trajectory inference. [Holland](https://arxiv.org/abs/1702.02432) independently questions the first burst's reception quality and discusses oscillator settling.
* The [ATSB July 2015 appendix](https://www.atsb.gov.au/sites/default/files/media/5668327/ae2014054_mh370__search_areas_30jul2015.pdf#page=60) supports the correction. The [December update, p. 20](https://www.atsb.gov.au/sites/default/files/2022-12/AE-2014-054_MH370-Definition%20of%20Underwater%20Search%20Areas_3Dec2015.pdf#page=24) specifically discusses the R1200 anomalies and integer multiples of about 7820 µs. The [Malaysian report, Fig. 2.5C](https://www.mot.gov.my/en/MH370%20Investigation%20Report/01-Report/MH370SafetyInvestigationReport.pdf#page=434) provides further context for ambiguous startup behaviour.
* [Iannello in February 2017](https://mh370.radiantphysics.com/2017/02/21/possible-paths-of-mh370-in-the-malacca-strait/) recalls a joint 12 NM proposal, fits later delays with 29 µs and omits the 62 µs request delay. [His March discussion](https://mh370.radiantphysics.com/2017/03/02/radar-maybe-captured-fighter-jet-chasing-mh370/) still considers an earlier timed offset. [Godfrey's Model V15.1](https://www.duncansteel.com/archives/1874) discusses 10 NM north of N571 and the 18:28 BFO. These are relevant individual contributions in the Independent Group discussion. PRIOR_ART should distinguish knowing the 62 µs value from actually retaining that delay in a fit.

### (h) Reconciliation of README and RESULT

I checked the empirical claims against the parsed outputs and the input numbers against the source tables, freeze and code. Dates, literature, historic timing and environmental assertions cannot be established from these JSONs. `_referee_audit/check.log` records the evidence differences, controls, bank extrema and fitted values. The headline and most individual entries reconcile.

* The 28 pair rows agree with the differences and decisions, including +2.6515 for H1/H3V. The displayed subset, the 7 Hz 5×5 counts, C2, overall accuracies and sensitivity point estimates agree at displayed precision. D4 and D5 give −1.659 and −1.097. The 30 µs addition gives +.405 and +1.510. Amplitude variants give +.411/+1.710 and +4.480/+5.793 at 7 Hz. The longer time constant gives +1.530/+2.818. The IS post-hoc table agrees. The frozen-grid H1 and H4 individual maximum bank gaps are .0523 and .0438, minimum ESS 254.3 and 971.1.
* Both offset summaries agree with diag.json, including D1 completion .6442, mean duration 163.77 s, target 11.17 and achieved 11.13 NM, and D3 .7022 and 15.09 NM. Turn and vertical quantiles and P(climb) = .99999995 agree. D2 H4 amplitude quantiles are 119.02, 129.43 and 135.28 Hz, best 127.51, predictive fraction .296. The H0 maxima 3.697/5.092 and 3.840/5.092 and selected counts check out.

**Exceptions requiring editing**

1. README and RESULT §2 say every H0 pair fails. Add “primary”. H0/H4H and H0/H5 pass. D1 uses six of seven bursts. The 62 µs, 25 Hz D3 summary's 76/83 refers to descent, not turn. Give both exact pairs from (f). Identify the 62 µs change wherever the −1.2, −1.3, −9.1 and −4.1 variants are cited. The latter also requires dropping the request frequency and adding correlation. The −7.1 value uses 31 µs.
2. Show tenths of a percent near the bar. H0/H2 fails at 79.8% and 79.5%, H1/H3V at 79.5% in the matched run. RESULT §§1 and 4 round 92.5% differently. The literal .045 calibration bound misses by .000021. Use “about”. The summary of §2 SEs as ≤ .06 is rounded (H3V .0624). D3 4.3 Hz H0 SE is .0043, printed .01 in RESULT and .00 in the generated table. Report <.005. In summ_isrep.py the H4/H4 difference is identically zero with zero uncertainty. Combining the reference with itself in quadrature spuriously gives nonzero SE. Apply resolution criteria to the displayed contrast or label the current criterion as applying to ln Z.
3. RESULT §3's maximum bank gap of 1.5 is wrong over the grid. H3 reaches **2.42566** on D3, 4.3 Hz, 20 µs, consistent with README's 2.4. H3 is flagged in 21/24 cells, with problems at each frequency SD. The three low-noise shifts quoted are correct. The ≤.2 comparison works to rounding or with the earlier pooled D1 H3, whose single-bank shift is .2002. R1's −.368 ± .020 versus −.3194 ± .0068 differs by .0486, about 2.3 combined SEs. Replace the claim of universal agreement within errors with substantive agreement.
4. The fragility tables mix estimators. D1 4.3 Hz +2.3 is the bank value (+2.301), versus IS +2.403. D3 4.3 Hz at 62 µs +1.300 is bank-only. The 24-cell stability check covers neither the alternative transient priors nor D4/D5 nor the post-hoc grid. D4/D5 have separate second-bank values. Label sources and restrict precision claims accordingly. “Every value here is weak” contradicts the frozen language for +4.5, +5.6 and +7.5. They are large numerical sensitivities without corresponding matched decisions.
5. The H4 fit of 171 and 153 Hz selects 18:27:04 and 18:28:15. Cluster means are 170.14 and 153.47 versus 174.33 and 143.50. The 55% and 166.4 Hz statements are from R1, absent from current JSON. R1 restricts the maximum to 489–491 kt. Restore that condition or omit both. README's fit-quality judgement should refer to residuals. No formal poor-fit conclusion follows. RESPONSE h7's omitted mass ceiling is slightly low (D1 H0 .00021188). The omitted-mass records cover D1/D3 only. D2 amplitude uses full weights.
6. The claimed NREAL=100 PASS is absent from the release. The current JSONs contain neither run_meta.json nor the new C1 status, code hash and count fields. The old real.json posteriors are bank outputs. They should be clearly labelled as such for direct file users.

### (i) Hygiene and execution

No private workstation paths, secrets or unintended personal details surfaced in the release. The public author identity, ORCID, repository link and citations are intentional. Archival relative paths are explained. I did not follow them. Exclude source PDFs, audit files, regenerated banks and caches when publishing. LICENSE and CITATION agree on CC BY 4.0 for original material. Ashton p. 1 specifies CC BY 3.0 and the book specifies CC BY-NC 4.0. Correct the file mapping in the reuse notice. Table 1 observations also occur in lib.py and satellite velocities come from Table 4. Include the [Attribution 3.0 licence link](https://creativecommons.org/licenses/by/3.0/) and retain source credit. This is a provenance check, not a rights determination.

I ran a fresh code-only copy with empty outputs under `_referee_audit/run/`. Python 3.14.9, NumPy 2.5.5, SciPy 1.18.1, JOBS=1, eight realisations per generator at both stages, 32768 instead of one million fitting draws, unchanged 3000 generator draws, 8192 pilot draws and 2 × 4096 final IS draws. I reduced bank and pilot counts only in the copy. To limit interpreter startup load I used `batch.py` to call the copied functions in one process for 127 IS and 17 matched jobs during the run. The shell runner generated the remaining job of each type and combined all fresh outputs. I invoked scripts through `nice -n 15`. The sandbox reported `setpriority: Operation not permitted`, so I cannot certify the priority change. I kept at most two computational workers, thread limits and small arrays. See `smoke.sh`, `smoke.log` and `batch.log` in the audit directory.

The runner exited successfully through turn_climb.py, generating all 128 IS files and 13 top-level JSONs. C2 matched exactly. Integrator differences reached .101 µs and rounded to .000 Hz. Both small controls correctly recorded insufficient samples (accuracies .600 and .725). This tests execution only. I did not repeat the full production run.

**Reproduction gap.** A normal checkout already contains all 128 IS outputs. run_all.sh skips by filename even when IS_N, IS_R, settings or code change. summ_isrep.py then includes every file, even outside IS_JOBS. diag.py reuses the shipped grid. Prior banks lack code/count keys and matched arrays use count alone. The C1 key cannot protect against stale underlying banks. A new manifest can thus claim parameters that did not produce the files. The header promises C1 status in run_meta but the runner never adds it. The pair table hardcodes n=500/200 even for my 8/8 run and still announces interpretable pairs with insufficient calibration. Full-size shipped calibration passes. These defects concern repeat runs and reduced demonstrations.

## 4. Required fixes before release

1. **NON-FATAL — Scope and source accuracy.** Correct the Ashton and Holland summaries, restrict universal H0 statements to primary alternatives and state the six-burst selection. Give the full settings for conditional comparisons. Describe failures as failures of the empirical rule. Retain the prior-dependence caveat.
2. **NON-FATAL — Numerical reporting.** Resolve the exceptions in (h), particularly the maximum bank discrepancy, mixed estimators, threshold rounding, self-comparison SE and unsupported fit and agreement claims. Prefer exact counts and generated tables. No expansion of the hypothesis set is required.
3. **NON-FATAL — Reproduction and attribution.** Supply truthful production metadata or explicitly identify missing records. Document a clean-output invocation that forces recomputation, distinguish reuse from fresh computation, and make reduced-run counts and C1 status visible in decision outputs. Correct the data credit mapping. A documented fresh-run path suffices without redesigning the cache system.

VERDICT: REVISE
