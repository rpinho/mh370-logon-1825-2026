# Independent referee report on the MH370 log-on comparison

## 1. Executive assessment

**Major revision.** The principal numerical comparison survives an independent calculation. On D1 at 7 Hz I obtain ln B(offset / transient) of **+1.59** with 31 µs throughout and **−0.37** with 62 µs on the request. Using 29 µs on the other five delays barely changes the latter. A transient-free straight track scores very poorly for the supplied likelihoods. Descent alone becomes competitive with the transient when the request frequency is omitted and the common bias is weakly constrained.

Three distinctions matter for publication. First, the frozen rule forbids interpreting the primary 7 Hz straight-flight comparisons. The small simulated false-alarm tail provides a useful exploratory argument, but cannot retroactively satisfy that rule. Second, weak evidence in this observation does not establish a general inability to distinguish the models at 62 µs. The package never ran that control at 62 µs. Third, the transient range draws partly on the event under study. These are correctable problems. I find no basis here for identifying an actual manoeuvre, for an unconditional descent exclusion, or for treating the five posterior probabilities as calibrated probabilities of real flight histories.

## 2. Detailed audit

### (a) Freeze, timing and interpretation

I read the full release, including the six narrative files, ten code files, six JSON files, licence and citation metadata. There is no independently dated registration, immutable history or original execution log here. The supplied timeline explicitly relies on mutable times from another workspace. The copy cannot establish what existed before computation. Describe this as an author-reported internal freeze. The raw observations and a track/vertical-rate scan were known beforehand. The timeline places the freeze at 09:41:17, before C2 at 09:42:21 and the documented likelihood work. I see no affirmative evidence of undisclosed retuning.

B1 and B2 are plausible computational changes. The timing disclosure is unusually useful. The two D1 scores (−72.0 and −53.9) already reveal ln B(H1/H0) ≈ 18.1 before C1. The 7 Hz control reportedly finished 15 seconds before the main run, the 4.3 Hz repeat 4 min 36 s after its start. The literal controls-first order failed. The amendments also lack individual dates as specified in FREEZE. B3 pools the two H3 evidences correctly for D1/D3 in extra.json. It does not recheck convergence of the enlarged sample or propagate pooling throughout. B4 is transparently post hoc, scientifically well motivated and appropriate to emphasize **alongside** the frozen estimate. B5 is incompletely labelled in the summaries.

The most serious departure comes after fitting. FREEZE says failed pairs cannot count regardless of the number. At 7 Hz the H0 sign rates against H1, H2, H3 and H4 on the respective alternative sides are 75.4%, 79.8%, 76.2% and 67.4%. All fail. RESULT acknowledges this and then overrides it. H0/H1 passes at 4.3 Hz, H0/H4 still fails. H0/H5 passes at 7 Hz but H5 is secondary. Report the frozen decisions, then explicitly separate the exploratory one-sided argument. A low false-positive rate and low sensitivity can coexist.

### (b) Forward calculation

I parsed Tables 2–4 of [Ashton et al.](https://doi.org/10.1017/S037346331400068X) directly from the supplied PDF. My independent implementation uses WGS-84, complex horizontal coordinates and line-of-sight projections. With aircraft-to-satellite unit vector u, nominal vector u₀ toward the stationary equatorial satellite at 64.5° E, and GES-to-satellite unit vector g, I used

    BTO = −495679 + 2 × 10⁶ (R_AS + R_GS) / c
    BFO = (f_up/c) [u·(v_air − v_sat) − u₀·v_horizontal]
          − (f_down/c) g·v_sat + δ_sat+AFC + 150

Ranges are in km, c = 299792.458 km/s and frequencies are 1646.6525 and 3615.1525 MHz converted to Hz. The 17 gate epochs yield bias −495679.071 µs and sample SD 31.090 µs. The request correction is separate, 17120 − 4600 = 12520 µs (Ashton §3.3, Table 6 note). Table 9 uses 800 km/h, distinct from the 480 kt narrative near §6.1.

| 18:25:27, 6.9° N, 95.8° E, 300°, 10.7 km | Air | Satellite uplink | Downlink | Compensation | Sat+AFC | Bias | Total Hz |
|---|---:|---:|---:|---:|---:|---:|---:|
| Table 9 | 575 | −1 | −37 | −556 | 11 | 150 | 141 |
| Independent | 574.462 | −1.266 | −36.791 | −556.009 | 11 | 150 | 141.396 |

The prediction is 12477.573 µs, 42.427 µs low, within the 93 µs gate. C2 passes. Table 9 reports 142 Hz measured. The agreement tests implementation with published inputs including the supplied AFC term. It gives no empirical estimate of a 2 Hz flight bias. The broader test asserts only cruise totals and gate quantities, with maximum cruise discrepancy about 1.35 Hz.

Table 4 brackets the window at 18:25:00 and 19:40:00. Separate cubic splines for position and velocity give ECEF km (18136.752, 38071.768, 1149.224) at the request and (18137.071, 38071.571, 1153.628) at 18:28:15. The velocity spline is not the derivative of the position spline despite the Hermite comment. A local cubic Hermite fit using both endpoint velocities changes position by at most 5.5 m and the fixed-route test by under 0.049 Hz and 0.018 µs at the five distinct D1 epochs. This is a sensitivity check, not independent orbit truth. Linear satellite-plus-AFC interpolation from 11 to 8 Hz by 18:39:58 gives 10.421 Hz at the end. Unmodelled variation remains possible.

### (c) Messages, exclusions and covariance

I checked all rows against Ashton Table 1. Each entry below gives BFO in Hz and raw BTO in µs.

| UTC | Message | Channel | Values | Use |
|---|---|---|---|---|
| 18:25:27 | Log-on request | R600 | 142, 17120 | corrected delay, frequency except D3, delay omitted D5 |
| 18:25:34 | Log-on/off acknowledgement | R1200 | 273, 51700 | frequency only in D2 |
| 18:27:04 | Eleven octets | R1200 | 176, 12560 | D1 |
| 18:27:04 | Four octets | R1200 | 175, 12520 | D1 |
| 18:27:08 | Acknowledgement | R1200 | 172, 12520 | D1 |
| 18:28:06 | Access request | R1200 | 144, 12500 | D1 |
| 18:28:15 | Acknowledgement | R1200 | 143, 12480 | D1 |

The five later rows are all IOR-R1200-0-36ED. D2 adds one frequency to D1. D3 and D5 remove only the indicated request component. D4 retains six frequencies **and the request delay**. Ashton §5.3 concerns frequency selection, accepts the request and discounts the subsequent sequence through 18:28:15. D1 deliberately reopens those observations. Calling D1 the Ashton selection or citing §5.3 as a blanket rejection of later delays is inaccurate. DSTG Table 2.1 retains the 18:25 delay and 18:28 delay and frequency. §5.4 explicitly discusses 18:28:15.

Excluding raw 51700 is justified by Ashton. [Davey et al. §§5.2–5.3](https://doi.org/10.1007/978-981-10-0379-0) also supply a potential recovery, 51700 − 5 × 7820 = **12600 µs**, with anomalous R1200 SD 43 µs. Test this separately with the integer choice justified. The 131 Hz rise in seven seconds is beyond the specified motion templates. Omitting 273 avoids a foregone conclusion for them, at the cost of discarding a particularly diagnostic observation. The result concerns the remaining pattern conditional on setting that burst aside. A common startup or outlier component across motion models would address the full question more directly. D2 refits including the point, so its posterior predictive check is internal.

DSTG gives ordinary R1200 29 µs and R600 62 µs. The release uses 31/31, then 31/62 by adding 62² − 31² to the first delay variance. Both add an 8 µs common component, so 62 is the independent SD, marginal SD 62.51. The 30 µs sensitivity adds variance, yielding 43.14 µs independent SD. Neither is a signed correction shift. The empirical figures need not isolate calibration uncertainty. DSTG Table 5.1 pools in-flight statistics (4.3177 Hz trimmed, 5.4840 untrimmed), uses 7 Hz conservatively and assigns 25 Hz SD to an unknown flight bias centred on the tarmac calibration. Ashton’s ±7 Hz tolerance alone does not define a Gaussian SD. The bias here is relative to 150 Hz. A wide unconditioned prior differs from the posterior after earlier flight data.

Crucially, DSTG justifies neglecting coloured error by typically **hourly** spacing and explicitly mentions variation on minute scales (p. 30). There are two bursts in one reported second here. A common intercept cannot capture all differential errors across clusters.

### (d) Physical hypotheses and priors

The common track and speed priors approximately reflect an N571 interpretation. MEKAR plus 10 NM followed by 195 s at the prior mean defines a hypothetical unmanoeuvred centre. Independent 15 km position dispersion, 4° track SD and 20 kt speed SD are modelling choices. DSTG Ch. 4 deliberately avoided using the isolated 18:22:12 fix quantitatively and considered a slowdown. A track chosen partly because it fits the request frequency risks importing some of that information into D3. Test a broader radar-only track/speed prior. The frozen flat-geometry accuracy bound needs support. For example, at 6.5° the change in east scale over 42 km north alone is about 0.075%, or about 31 m per 42 km east.

* H1 and H2 use the correct still-air coordinated-turn relation. At 490 kt and 10–25° bank I get 0.39–1.04°/s and radii about 37–14 km. A 60° turn takes roughly 153–58 s. A 12 NM offset at 25° bank and 60° intercept takes about 153 s including the leg. Thus timing is feasible but restrictive. H1 correctly subtracts both arc widths and clips infeasible angles. It finishes parallel, displaced from the initial line. The recorded alpha is the requested angle before clipping. Likewise d is the target, potentially unreached by 18:28:15. Report achieved quantities and completion probabilities. Instantaneous roll changes, constant ground speed in lieu of airspeed, no wind and right-only offsets limit interpretation. H2's D1 median change of 114° near the 120° bound warrants a wider-turn test.
* H3 and H3V include altitude as well as frequency effects. I get +4.396 Hz per m/s upward. Downward motion during the high cluster has the wrong sign, but a later descent can generate the drop if the baseline floats. Abrupt 10–360 s episodes, up to 20 m/s, are idealizations. A sustained maximal climb adds 7.2 km to an initial 10.7 km, outside a credible transport cruise envelope. Conditioning on a feasible ceiling and smoothing transitions could change the prior volume. H3V includes descent, so its evidence is not climb-only evidence.
* [Holland §V, Table II and Figs. 7–8](https://arxiv.org/abs/1702.02432) supports a positive, decaying startup offset and roughly three-minute settling. **Log-on 7 is this very event.** The other six were on the ground and their observed excursions were halved for the compensation-mode difference. The 17–136 Hz range is discussed for the request at 00:19, with 17–130 Hz for the acknowledgement. Holland does not prescribe a uniform amplitude, an independent log-uniform 20–180 s time constant, or a jump exactly at the acknowledgement. A 180 s time constant leaves 37% after three minutes. The 272 Hz ceiling is an exploratory enlargement, not Holland’s recommended airborne prior. The source is real but the prior is partly data-informed. Supply a six-event-only or independently justified sensitivity, including the possibility of a rise before decay. H4H is one onset model. A bad first measurement cannot date the physical onset.

### (e) Independent marginal likelihoods

My script `_referee_audit/independent.py` imports no release code, predictions or JSON. It reads the extracted Ashton tables, integrates arcs with complex midpoint direction times a sinc factor, and evaluates double-precision quadratic forms using the full covariance. I used ten independently scrambled Sobol sets of 32,768 points per hypothesis (327,680 total per model). For H0 and H3 I mixed the original heading prior equally with a version shifted by 2.6 prior SDs, weighting by prior/proposal density. I averaged likelihoods before taking ratios. Gaussian normalizations cancel within each row. The standard errors below are estimated from replicate log ratios and measure integration error only. See `ind.log`.

**ln Z relative to H4 = 0, 7 Hz**, common delay SD 8 µs. Each cell gives independent estimate ± approximate SE, then release value in parentheses where available. Delay SDs list request first.

| Data | Delay µs | Common Hz | H0 | H1 | H3 |
|---|---|---:|---:|---:|---:|
| D1 | 31/31 | 2 | −16.534 ± .003 (−16.527) | +1.593 ± .018 (+1.611) | −17.353 ± .009 (−17.343 pooled) |
| D1 | 62/31 | 2 | −17.000 ± .004 (−17.009) | −0.368 ± .020 (−0.340) | −17.882 ± .013 (−18.015) |
| D1 | 62/29 | 2 | −16.990 ± .004 | −0.367 ± .021 | −17.871 ± .014 |
| D1 | 62/29 | 25 | −10.912 ± .002 | +0.001 ± .016 | −7.376 ± .011 |
| D3 | 62/31 | 25 | −9.112 ± .002 (−9.113) | +0.356 ± .006 (+0.360) | −1.232 ± .011 (−1.246) |
| D3 | 62/29 | 25 | −9.111 ± .002 | +0.371 ± .006 | −1.230 ± .011 |

These agree substantively. The H3 discrepancy at 62/31 is appreciable relative to my integration error, consistent with a noisy single release bank. The weak offset preference reverses at credible channel noise. Descent loses less decisively with the free level, though −1.23 still gives about 3.4:1 for H4.

As a referee stress test I correlated only the independent 7 Hz frequency errors, with ρ = 0.75 within each of the 18:27 and 18:28 groups, retaining the shared term. This is illustrative, not an estimate. At 62/29 the H0, H1, H3 ratios become **−7.36, −0.34, −8.80** on D1 with 2 Hz bias and **−4.05, +0.42, −1.93** on D3 with 25 Hz bias. Thus the small H1/H4 difference persists but the H0 magnitude depends materially on covariance. Some absolute ratios increase. The caveat claiming all must shrink is false.

I also added the candidate 12600 µs acknowledgement delay at t = 7 s with 43 µs independent error and the same common delay error, still omitting 273 Hz. Five scrambles in `ack.py` give ln B(H1/H4) **+0.99 ± .02** at 31/31 and **−0.78 ± .03** at 62/29 (D1 otherwise, 2 Hz bias). This choice merits disclosure but does not restore a robust offset lead.

**Separate convergence test using release draws.** In `stability.py` and `second.py` I reconstructed H3 predictions with the authors’ two full seeds and recomputed the likelihood directly in double precision. After the first process terminated following seed one, I streamed seed two in smaller blocks. Values in `stability.log` and `second.log` agree with the shipped first-bank ln Z to about 0.00001.

| Data, frequency SD, request SD | ln Z seed 1 | ln Z seed 2 | Absolute difference | ESS 1 / 2 |
|---|---:|---:|---:|---:|
| D1, 7, 31 | −73.018 | −72.670 | .348 | 130 / 36 |
| D3, 7, 31 | −68.530 | −68.280 | .250 | 57 / 20 |
| D1, 4.3, 31 | −91.704 | −90.512 | 1.191 | 2.6 / 2.4 |
| D3, 4.3, 31 | −82.300 | −80.816 | 1.484 | 2.4 / 3.2 |
| D1, 4.3, 62 | −90.513 | −89.550 | .963 | 5.4 / 3.9 |
| D3, 4.3, 62 | −81.079 | −79.814 | 1.265 | 5.5 / 4.1 |

The frozen 4.3 Hz grid violates the stated 0.3 stability target if applied as written to real data. These numbers cannot support tenths-place precision. The original control classification may also suffer poor overlap in rare synthetic cases. Quantify this on a subset with independent integration.

### (f) Controls and calibration

The generator bank (seed 9) is disjoint from the estimator bank (seed 1). The Cholesky noise, centring, whitening, Gaussian normalization, streaming exponential sums and ESS formula are appropriate. I recomputed the traces from the JSON. Five-way accuracies are 1623/2500 and 1748/2500, eight-way 57.675% and 62.05%. The primary equal-odds softmax and one-hot arrays are flattened together, giving a valid pooled multiclass reliability diagram. This resolves ambiguous freeze wording about binning only the true hypothesis. There are 12,500 dependent class entries from 2,500 data sets per setting. Maximum absolute bin errors are .02876 and .04502, respectively. Both pass ±.1. Pooling can hide class-specific errors and the same prior and noise law generate and fit the data. Calibration is expected under that joint model. It cannot validate the actual bias law, oscillator dynamics, class completeness or equal prior odds.

At 7 Hz H1/H4 gives 386/500 and 441/500. A rough 95% interval for the first is 73–81%, straddling the rule. At 4.3 Hz both pass. The empirical threshold remains binding for this study. C1 averages over many nearly invisible perturbations. Starts after the last burst are impossible under the stated support, contrary to RESULT. The near-tie at 62 µs describes one observation. For a design-level claim repeat the controls with channel-specific errors, D3, alternative bias and correlated/noisy startup generators. Quantify how often informative shapes occur. The H0 tail uses only four primary alternatives and reuses the same 500 latent H0 tracks at two different noise settings. Zero exceedances in 500 give a one-sided 95% upper bound about 0.006 under that generator. This does not calibrate a tail probability at ln B = 16 across all variants.

### (g) Public antecedents and novelty

I checked the local papers and searched the web for the log-on times, lateral offsets, transient and Bayesian comparisons, ATSB and Independent Group material.

* Ashton Tables 1, 6 and 9 and §§3.3, 4.2 and 5.3 already separate request quality from the later ambiguity. The [ATSB flight path analysis update, Appendix](https://www.atsb.gov.au/sites/default/files/media/5668327/ae2014054_mh370__search_areas_30jul2015.pdf#page=60) documents the 4600 µs correction. The DSTG book already does Bayesian trajectory inference, including motion changes and empirical measurement modelling.
* Holland explicitly interprets the decay after questioning the first point. The [Malaysian safety report, Fig. 2.5C and accompanying discussion](https://www.mot.gov.my/en/MH370%20Investigation%20Report/01-Report/MH370SafetyInvestigationReport.pdf#page=434) considers both a rising oscillator and poor reception of the request. Neither source establishes the exact H4 onset.
* [Iannello, February 2017](https://mh370.radiantphysics.com/2017/02/21/possible-paths-of-mh370-in-the-malacca-strait/) recalls a joint July 2015 12 NM proposal, questions the radar premise, uses 29 µs later delays, excludes the 62 µs request delay and uses just the final BFO. His [March follow-up](https://mh370.radiantphysics.com/2017/03/02/radar-maybe-captured-fighter-jet-chasing-mh370/) still entertains a timed offset, including before the request. “Dropped it” is too categorical.
* Add the Independent Group context. [Godfrey’s July 2015 Model V15.1 on Duncan Steel’s site](https://www.duncansteel.com/archives/1874) already discusses a 10 NM offset north of N571 and 18:28 BFO compatibility. Individual analyses need not represent group consensus. See also the [2015 discussion of abnormal BFOs](https://www.jeffwise.net/2015/10/03/guest-post-on-the-possible-interpretation-of-abnormal-bfo-values/comment-page-2/).

**Incremental** is fair. I found no identical five-hypothesis evidence and simulation study in those sources. This is a bounded literature finding. The size and timing agreement with an earlier, explicitly motivating proposal is a conditional recovery from shared data, weak as independent corroboration. The N571 baseline itself should be varied.

### (h) Numerical reconciliation of README and RESULT

I parsed all six JSONs, checked matrix totals, pair flags and calibration differences, differenced the evidence columns and checked both documents against the outputs (`check.py`, `check.log`). Inputs, dates, citations and runtime assertions require sources other than the result arrays. The reconciliation is **partial**, for the following specific reasons.

**Verified.** All displayed D1/D3/D4/D5 relative evidence cells (using extra.json for the two starred cells), the full 24-cell offset sensitivity grid, the transient-prior differences, README fragility entries and seven displayed post-hoc rows agree to displayed precision. C2 terms, 7 Hz confusion counts, 4.3 Hz diagonal, listed pairwise table percentages and flags agree, including the displayed 80% failure (79.6% before rounding). Five-way posterior rounding, H0 maxima 3.697 and 5.092, 39%/47.6% small differences, start quantiles, offset distances and probabilities, vertical rate, duration and positive-rate probability, transient quantiles and the D2 predictive fractions check out. Those tail maxima cover primary alternatives only. The tabulated five-way posterior uses seed one even for H3, with negligible impact at displayed precision.

**Exceptions and misleading numerical summaries**

1. README’s unqualified .03 calibration bound fails at 4.3 Hz (.0450 in the .7–.8 bin). RESULT’s scoped 7 Hz claim holds. “Full” matrices are in JSON. RESULT only prints one complete five-way matrix and the other diagonal.
2. RESULT’s “≤ −15 everywhere” for H0/H4 fails even on frozen D3 at 7 Hz and 20 µs (−14.526), and reaches −9.086 with the wide bias. For the frozen noise grid at 7 Hz H0/H4 spans −16.93 to −14.53 and H0/H1 spans −21.98 to −17.03. At 4.3/5.5 Hz the combined span is −44.73 to −22.02. README's ≤ −9 holds for H0/H4 in the shipped variants. Name the denominator and the tested family. This says nothing about H0 against every alternative.
3. H3/H4 sign rates are 86.0/93.2%, H1/H3 89.4/90.0% at 7 Hz. The “89 to 93%” summary conflates them. H1/H2 is +6.03, so make the sign explicit. H5 fails against H1 and H4 but passes against H0, H2, H3 and H3V. H1/H3V is **+2.735** and passes at 84.8/84.2%. It is neither within one unit nor a failed pair. H3V/H4 is −1.124 and passes. The positive vertical probability is conditional on H3V and the frozen calibration.
4. The post-hoc −0.3 to +1.3 range covers the request-only noise change. Including both changes also gives +1.455 at 4.3 Hz on D1. Even +1.30 means 3.67:1, weak in context but unequal. The +1.61 estimate is no upper bound across priors or noise. Adding 30 µs in quadrature still gives **+0.405**, so the asserted sign threshold at about 30 µs is unsupported. H2/H4 in post-hoc D1 extends to −8.581. With D3 and free bias it can be just −0.409. Preserve those qualifications in all bottom lines, particularly the unconditional descent sentence.
5. D1 H5’s last mean frequency is 146.47 Hz (rounds to 146). H3 means fall to 145.48 and 145.31 Hz. H0 predicts 12587 µs at the request, whereas the quoted 75 µs discrepancy uses H4’s 12594.54. These are posterior fits including that observation. A posterior mean is neither a physical limit nor a held-out prediction. An excess of 25 Hz with τ = 68 s falls by about 15 Hz in 62 s, so the literal impossibility of a 10 Hz fall is wrong. The difficulty is losing nearly the whole excess by 18:28. Small best sampled χ² and D2 p = .296 do not demonstrate lack of fit.
6. My D1 reweighting of the full H1 seed-one bank (`offset.py`) puts only **64.4%** of posterior mass on completing the target by 18:28:15. Mean duration is 164 s. About 55% of predictions at 18:27:04 exceed 165 Hz, with a sampled maximum 166.35 Hz for 489–491 kt. State the 11 NM estimate as a target conditional on H1. The 90% range is 7.09–15.48 NM.
7. D2's best H4 predicts 144.51 then 272.06 Hz. This implies an excess near 127.5 Hz given the small baseline change. A fitted 131 Hz amplitude is not stored. Report its statistic or remove it. Zero simulated exceedances means 0/4000. The reported residual minima are sample minima. The posterior summaries retain only the top 200,000 weights without reporting omitted mass. The non-H3 D1 bank discrepancy reaches .092 for H3V, slightly above a literal .09. ESS ≥489 outside H3 and H3's rounded 57–613 apply only to the four baseline seed-one tables.
8. The conditional 82%/95% and typical 4–17 are absent from extra.json and its generating script. I reproduced them independently of that summary using the release simulator and full H1/H4 banks (`cond.py`, `cond.log`). Taking the difference of cluster means above 20 Hz gives **23/28** and **58/61**, median absolute log ratios 4.15 and 16.65. Include the small denominators, selection rule and script. The 1.6 threshold in extra.py is rounded. B5’s other diagnostics also need consistent post-hoc labels.
9. README’s 1402 and 228 values are counts of scalar leaves including 48 and 24 strings respectively (1354 and 204 numeric leaves). The historical 100-run timing, exact comparison and n = 99 bin miss are not in the shipped JSONs. Preserve an audit record if claiming them. B1's H3V timing difference reaches 0.101 µs in my run, just over the stated 0.1 bound.

### (i) Release hygiene and execution

No absolute workstation paths, private contact details, keys or credentials surfaced in the release files. Public names, author ORCID and a repository URL are present intentionally. The freeze preserves obsolete parent-relative references, explained by the amendments. I did not follow them. The unused wind and magnetic routines refer to unshipped data and optional packages. Isolate these or document their exclusion. Do not publish the audit environment, copied banks or source papers with the release.

LICENSE and CITATION.cff agree on CC BY 4.0 for original work. The code is explicitly covered. A software-specific licence would be clearer. The book’s CC BY-NC 4.0 notice is correctly identified. The release uses published facts and parameters but also transcribes calibration rows, satellite vectors and test terms beyond the seven quoted messages. Correct README’s scope statement, distinguish original work from third-party material and document the basis for reuse. I have not determined rights ownership.

I ran the copied `code/run_all.sh` with the supplied Python 3.14.9, NumPy 2.5.5, SciPy 1.18.1, JOBS=1 and NREAL=4. Scripts were invoked via `nice -n 15` (children via the wrapper). The sandbox reported `setpriority: Operation not permitted`, so I cannot certify the requested scheduling priority. I limited concurrent computational workers to two, set numerical thread limits and used small blocks. To reduce load during bank production I capped remaining draws in the **copy only** via `n=min(n,32768)` in make_bank.py. H0 seeds 1/2 and H1 seed 1 retained one million each, the other inference banks used 32,768, generator banks 3,000. This is a pipeline smoke test. The independent calculation above is the numerical cross-check. I did not rerun the entire 500-per-generator study.

The gate, table and analytic trajectory checks ran. C2 matched. In the four baseline data sets the two full seed-one H0/H1 ln Z values match the release exactly. Reduced five-way accuracies are .65 and .70 on just 20 data sets each. Both calibration flags are true even though there cannot be 50 entries in most bins. The runner does not enforce the gates. C2 and C1 write flags, test_predict only prints, and real() proceeds irrespective of failure. Existing lnz files cause gen_one to skip work even when NREAL, code or priors change. This can cause mismatched shapes or silently reuse stale controls. Use a run manifest, versioned output directory, explicit gate handling and an “insufficient samples” status. Pin a tested environment. Bitwise identity across libraries and architectures is not assured.

The reduced run completed through posthoc.py and generated all six JSONs. I verified top-level structure, exact C2 equality and exact H0/H1 seed-one log evidences across the four baseline sets, 24 sensitivity rows, 12 transient-prior rows and 12 post-hoc rows. Only the lowest probability bin qualified at either noise in this smoke test. See `_referee_audit/run.log` and `verify.log`. Files in the audit copy with hardcoded “2e6” labels are reduced test artifacts.

## 3. Required fixes

FATAL denotes a publication blocker for the current claims. The underlying comparison can be repaired.

1. **FATAL — Enforce the frozen interpretation.** Publish the literal pair decisions first. Identify the one-sided H0 argument as exploratory wherever it appears. Remove unconditional descent and turn conclusions, specify the comparator, and correct the passed H1/H3V comparison. State the timing deviations and the limits of registration evidence in the abstract or summary.
2. **FATAL — Limit the calibration and separation claims.** Distinguish the weak observed 62 µs ratio from design-level separability. Provide matched controls for any asserted separation at revised noise or narrow the claim accordingly. Include a time-correlated sensitivity and distinguish model-conditional odds from physical exclusions.
3. **FATAL — Establish numerical stability before quoting precise evidence.** The low-noise H3 results demonstrably fail the stated tolerance. Use replicated importance sampling or another converged approach, report ESS and errors across the grid, and update all dependent probabilities consistently. Suppress unsupported digits or mark unresolved entries.
4. **NON-FATAL — Correct prior provenance and physical scope.** State that this flight enters Holland’s seven, distinguish the chosen distributions from empirical bounds, test a prior independent of this event and vary the radar assumption. Address corrected acknowledgement timing and report target versus achieved offsets.
5. **NON-FATAL — Reconcile both documents and supporting files.** Correct the numerical exceptions in (h), generate all quoted diagnostics including conditioning counts, separate actual and requested angles, and specify which results rely on post-hoc analysis. Add the omitted prior work and accurate reuse notice.
6. **NON-FATAL — Harden reproduction.** Prevent stale cache reuse, enforce or explicitly record gate failures, add tolerances to the integrator test and supply version and run metadata. Preserve the original freeze as an archival record with a dated correction ledger.

The strongest defensible contribution is a quantified sensitivity of the offset/transient comparison to a single timing measurement, together with a clear example of how absolute frequency calibration changes what can be inferred about descent.

VERDICT: REVISE
