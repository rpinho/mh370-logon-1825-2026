# Timeline (file-system times only)

These are file birth and modification times from the working directory, as reported by `stat` on 2026-12-13 (US Eastern
time, EST). File times can be changed and are no proof of order. They are listed so a referee can see what the file system
says, nothing more.

| time (EST) | file | what it is |
|---|---|---|
| 09:41:17 | FREEZE.md (birth = last modification) | pre-registration, never edited afterwards |
| 09:42:04 | lib.py (birth) | model code (last modified 09:56:53, the B2 streaming rewrite) |
| 09:42:21 | c2_result.json | control C2 |
| 09:44:44 | test_predict.py | B1 integrator check |
| 09:56:47-09:56:52 | banks/*.npy | prior banks after conversion to `.npy`; the original `.npz` banks were written between about 09:47 and 09:56 |
| about 09:56:53 to 09:57:29 | (no file) | B2 timing tests that printed real-data ln Z for H0 and H1 (see FREEZE_AMENDMENTS.md). They left no file; the window is bounded by the last edit of lib.py and the creation of the control log |
| 09:57:29 | cgen.log (birth) | confusion-matrix jobs start |
| 10:02:18 | results/lnz_s7_H0.npy | first synthetic evidence table |
| 10:12:43 | results/control_s7.json | σ_BFO 7 Hz confusion matrix complete (frozen C1) |
| 10:12:58 | real.log (birth) | first real-data run starts |
| 10:17:34 | results/control_s43.json | σ_BFO 4.3 Hz repeat of C1 complete |
| 10:19:07 | results/real.json | real-data Bayes factors written |
| 10:20:12 | results/extra.json | extras |
| 10:24:59 | results/posthoc_dstg.json | post-hoc DSTG sensitivity (B4) |

The order the freeze required (C2, then C1, then real data) holds for the frozen σ = 7 Hz control. The 4.3 Hz repeat finished
after the real-data run had started. Two real-data ln Z values were seen during timing tests before the controls finished
(FREEZE_AMENDMENTS.md).

## Revision R1 (after referee R1 returned; all post hoc, see FREEZE_AMENDMENTS.md A5-A10)

| time (EST) | file | what it is |
|---|---|---|
| 11:25:50 (last write) | results/isrep_summary.json | replicated importance sampling, 16 settings × 8 hypotheses |
| 11:13:39 | results/matched_controls.json | matched separability controls at the revised noise |
| 11:29:13 | results/diag.json | bank-stability grid and diagnostics |
| 11:23:49 | results/pair_decisions.json | literal frozen pair decisions |
