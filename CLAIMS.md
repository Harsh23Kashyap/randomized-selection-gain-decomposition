# Claims

Every sentence and number that will appear on the site or in the email. Machine copy: claims.json.

- C1 (actual local execution): On 30 of 30 evaluation sets MERIT has a higher worst-case utility than the Swiss NSF rule. Evidence: results/runs/eval-1/summary.json#/summary/n_with_gain, results/runs/eval-1/summary.json#/summary/n_sets.
- C2 (separately implemented local validation): Flattening MERIT's split inside the Swiss NSF lottery band keeps 0.683 of MERIT's gain on average, with a stratified 95 % bootstrap interval of 0.535 to 0.814. Evidence: results/runs/eval-1/summary.json#/summary/retained_mean, results/runs/eval-1/summary.json#/summary/ci95, results/eval-1-validation.json#/recomputed/primary_endpoint.
- C3 (locally frozen): The interval lies above 0.5, so the sealed hypothesis that the in-band split drives most of the gain is refuted. Evidence: results/runs/eval-1/summary.json#/summary/verdict, PROTOCOL.md.
- C4 (locally frozen): The bootstrap used 10,000 resamples with seed 80, and the interval half-width of 0.140 is inside the precision floor of 0.15. Evidence: results/runs/eval-1/summary.json#/summary/boot, results/runs/eval-1/summary.json#/summary/seed, PROTOCOL.md.
- C5 (actual local execution): The control is the Swiss NSF rule on the same intervals; MERIT's mean gain over it is 0.0756 per set. Evidence: results/secondary.json#/mean_gain_all.
- C6 (separately implemented local validation): The mean share kept by density is 0.483 at 0.60, 0.614 at 0.65, 0.600 at 0.70, and 0.800 at 0.75, 0.80 and 0.85, with 5 sets each. Evidence: results/eval-1-validation.json#/recomputed/mean_R_by_density.
- C7 (actual local execution): The Spearman correlation of the share with density is 0.49 (p = 0.006, 30 sets). Evidence: results/secondary.json#/spearman_density_R.
- C8 (authored diagnostic): In 15 of 30 sets the flattened rule keeps the whole gain, in 7 of 30 it keeps none, and 8 fall between. Evidence: results/secondary.json#/n_R_one, results/secondary.json#/n_R_zero, results/secondary.json#/n_R_between.
- C9 (authored diagnostic): The 7 sets with share 0.0 have mean gain 0.129 against 0.051 for the 15 sets with share 1.0; weighted by gain, the flattened rule keeps 0.503 of the total gain. Evidence: results/secondary.json#/mean_gain_R_zero, results/secondary.json#/mean_gain_R_one, results/secondary.json#/gain_weighted_R.
- C10 (actual local execution): The development slice of 6 sets had mean share 0.31 and did not carry over. Evidence: PROTOCOL.md.
- C11 (clean rerun): A clean rerun matched all 30 sets with a maximum difference of 0.0, and the validator passed 18 of 18 checks and rejected 5 of 5 planted corruptions. Evidence: results/rerun.json, results/eval-1-validation.json.
- C12 (actual local execution): The baseline reproduced Figure 3b worst-case utilities of 0.934, 0.939 and 0.943 for Deterministic, Swiss NSF and MERIT. Evidence: BASELINE_FIDELITY.md, results/baseline/baseline_grouped.json.
- C13 (actual local execution): MERIT's Table 1 shares did not reproduce: 29.5 % accepted and 2.3 % randomised here, against 28.3 % and 3.4 % in the paper. Evidence: BASELINE_FIDELITY.md, results/baseline/baseline_grouped.json.
- C14 (actual local execution): The data are the Swiss NSF 2020 call sparse Manski sets with 353 proposals and k = 106. Evidence: PROTOCOL.md, results/eval-1-validation.json.
