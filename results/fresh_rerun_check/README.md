# Fresh-copy rerun check (after the R2 revision, 2026-12-13)

A copy of the final repository was rerun end to end with the changed runner, from empty outputs and fresh prior banks:

    FRESH=1 RETRIES=30 RETRY_SLEEP=60 NREAL=100 NREAL_MATCHED=20 IS_JOBS=is_jobs.txt JOBS=3 bash code/run_all.sh

It exited 0. Only the bank stage needed one retry, after the host's memory guard killed a job. An earlier R1-round rerun gave the same comparison.

The importance-sampling jobs listed in `is_jobs.txt` ran at full size (4 × 200,000). The other counts were reduced because of machine load.

- `comparison.log` compares the fresh outputs with the shipped ones. real.json, posthoc_dstg.json, c2_result.json,
  turn_climb.json and every count-independent part of diag.json are identical. All 13 importance-sampling replicate sets are identical. The first 100 rows of every C1 file and the first 20 rows of every matched-control file are identical. The three diag
  entries that depend on the synthetic-control count differ, as expected.
- `control_s7_n100.json` and `control_s43_n100.json` hold the reduced C1 outputs. At n = 100 per generator, the C1 status is PASS at 7 Hz and
  FAIL at 4.3 Hz: one calibration bin, 0.3 to 0.4, deviates by 0.110, above the 0.1 bar. The full n = 500 control passes at both
  noise levels (max deviation 0.029 and 0.045; `../production_meta.json`). At this reduced count the check is one of execution, not of calibration.
- `run_meta.json` is the manifest written by the runner for this rerun.
- The pair-decision stage completed. It skipped pairs whose IS entries were not in the reduced job list, and it reported the C1 status.
