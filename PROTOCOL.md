# Protocol: where MERIT's worst-case gain over the Swiss NSF rule comes from

## Status at registration

UNRUN; locally frozen on 2026-12-01 by `prt seal`. No evaluation-cohort set has been computed (results/exposure-ledger.md).

## Question

On the Swiss NSF sparse Manski interval sets, does MERIT's worst-case gain over the Swiss NSF rule come mostly from how it splits probability inside the Swiss NSF lottery band, or from changing the rule's outright accepts and rejects?

## Hypothesis

Most of the gain comes from the in-band split: the flattened-band rule keeps less than half of MERIT's gain (mean R below 0.5). Mechanism: every band interval contains the funding line, so the uniform split ignores how far each interval reaches; MERIT weights band members by the top-k sets they can join, and flattening removes only that weighting.

## Data

data/SwissNSFData/manski_bounds_sparse.csv from github.com/akgoldberg/lottery at da1b354a2569558a4b3d97d2d22ee727611bc6cf, sha256 dd675c03faba28d21d8e95c243022a7d06f2a9d1488f8e3843fb2d814b8f87c9. 60 sets of 353 proposals: 6 densities of kept reviewer-proposal scores (0.60, 0.65, 0.70, 0.75, 0.80, 0.85) by 10 random draws (iter 0 to 9). Each set holds Manski median bounds (lower, upper) and the median score x. The file is a derived, unlicensed repository file built from the CC BY 4.0 Swiss NSF votes (Zenodo 4531160); it is read from private/ only. k = 106 for every set, as in the paper's code.

## Evaluation cohort

- Rule fixed now: iter 1 to 5 of every density, 30 of 60 sets, 5 per density.
- Development slice used before the seal: iter 0 of every density (6 sets). It is not in the cohort.
- Held back and unused: iter 6 to 9 (24 sets).
- Size: the smallest that clears the precision floor below.

## Methods

For each set: MERIT p by cutting planes (src/merit.py, scipy HiGHS, one LP variable per distinct interval); Swiss NSF rule p (funding line at the 106th highest x; p = 1 strictly above, 0 strictly below, uniform in the band); flattened-band p (MERIT's p outside the band, the band mean of MERIT's p inside). Worst-case utility W of each p by the exact oracle (Algorithm 3), divided by k. R = (W_flat - W_swiss) / (W_merit - W_swiss). Runner: scripts/run_protocol.py.

Mechanism check: the flattened-band rule is the check. It differs from MERIT only inside the band and from the Swiss NSF rule only outside it, so R isolates the outside-band part.

## Control

The Swiss NSF rule, given the same intervals and point estimates as MERIT. The flattened-band rule is a second, equally informed comparator.

## Primary endpoint

Mean R over the cohort, equal weight per density stratum. Numerical target: stratified 95 % bootstrap interval for mean R entirely below 0.5.

## Analysis plan

- Independent unit: one interval set. Clustering: sets share the same votes and differ by the random removal draw and density; the analysis stratifies by density (6 strata of 5) and resamples sets within strata.
- Method: stratified percentile bootstrap, 10,000 resamples, numpy default_rng seed 80.
- Minimum detectable effect and sample size: development-slice SD of R is 0.41 over 6 sets (mean 0.31). With the floor of a 95 % half-width of at most 0.15, n >= (1.96 x 0.41 / 0.15)^2 = 28.7, so 30 sets. This SD includes between-density spread, which stratification removes, so the floor is conservative. At n = 30 the design resolves a mean R of 0.35 or lower (or 0.65 or higher) from 0.5. The development mean, 0.31, would be resolved.
- Discordant-pair floor: not applicable, the endpoint is a continuous paired ratio, not a binary outcome.
- Equivalence margin for a tie: if the whole interval lies within 0.40 to 0.60, report a tie (both parts matter about equally).
- Sets where W_merit - W_swiss <= 1e-9 have no gain to split; they are counted, reported, and left out of mean R. If more than 10 of 30 have no gain, the result is inconclusive.
- Supported: interval below 0.5. Refuted: interval above 0.5. Inconclusive: interval contains 0.5 and is not inside the tie margin.

## Secondary measures

- R by density (5 sets each), and its Spearman correlation with density.
- Gain W_merit - W_swiss per set and by density.
- MERIT cutting-plane iterations and cut counts per set.

## Costs

Under 1 s CPU per set on this laptop with the grouped solver (0.05 s measured on one development set), so under a minute for the cohort. Run through `prt heavy`.

## Rerun tolerance

A clean rerun must give the same per-set W values to 1e-6 absolute and the same mean R and interval to 1e-6, since the bootstrap seed is fixed and the LP optimum value is unique.

## Failure handling

The runner stops if the seal check fails, if the input hash differs, or if the run folder exists. A solver error or non-convergence on any set stops the run; the failed run folder is kept and any fix goes in AMENDMENT-1.md with a new run name. No set is dropped silently.

## Validation scope

The claim covers these 30 sparse Manski sets for the Swiss NSF 2020 call at k = 106 only. It says nothing about the Bayesian-model intervals, the NeurIPS or ICLR data, other k, or MERIT's ex post validity step (not reimplemented; it does not change W).

## Unrun

- The evaluation run: `cd <workspace>/toolkit && python3 -m prt heavy -- bash -c "cd . && environment/.venv/bin/python scripts/run_protocol.py eval-1"`.
- Rebuilding the sparse Manski sets from the CC BY votes (Zenodo 4531160) instead of the repository file: not written.
- Literature search for later work on decomposing lottery gains: not searched (quick depth).
- Ex post validity post-processing (Algorithm 5) and sampling: not reimplemented.
