# Exposure ledger

What this package's code has computed on each data slice before the seal (2026-12-01).

- Full Swiss NSF 50 % intervals (intervals.csv, 353 proposals): baseline only, results/baseline/. Not part of the evaluation cohort.
- Sparse Manski interval sets, iteration 0 of each of the 6 densities (6 of 60 sets): development slice. Seen: MERIT and Swiss NSF worst-case utility, band size, in-band dominance share, band-hull control (results/dev/dev_slice.json), flattened-band retained share (results/dev/dev_slice2.json).
- Two earlier development attempts on the same iteration-0 sets did not finish a single set (results/failed/).
- Iterations 1 to 9 of every density (54 of 60 sets): not computed by any script in this package. Iterations 1 to 5 (30 sets) form the evaluation cohort; 6 to 9 (24 sets) are held back unused.
