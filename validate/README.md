# validate

- validate_eval.py: independent of src/ and scripts/. Recomputes the per-set share, the strata, the mean, the bootstrap interval and the verdict from results/runs/eval-1 and checks hashes, cohort and row order; 18 of 18 checks and 5 of 5 planted corruptions rejected. It writes results/eval-1-validation.json. It does not recompute worst-case values from the intervals.
- compare_rerun.py: compares a rerun with eval-1 at the 1e-6 tolerance in PROTOCOL.md. `environment/.venv/bin/python validate/compare_rerun.py rerun-2`
