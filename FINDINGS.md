# Findings: where MERIT's worst-case gain over the Swiss NSF rule comes from

Paper: Goldberg, Fanti, Shah, "MERIT", arXiv 2506.19083v3. Data: the sparse Manski interval sets for the Swiss NSF 2020 call (353 proposals, k = 106) from github.com/akgoldberg/lottery at da1b354. Code: my reimplementation from the paper's pseudocode with scipy HiGHS in place of Gurobi.

## Primary result

On 30 of 30 evaluation sets MERIT has a higher worst-case utility than the Swiss NSF rule. I flattened MERIT's split inside the Swiss NSF lottery band (band members get the band mean of MERIT's probabilities; everything outside the band keeps MERIT's values). Averaged with equal weight per density, this flattened rule keeps 0.683 of MERIT's gain, with a stratified 95 % bootstrap interval of 0.535 to 0.814 (10,000 resamples, seed 80). The interval lies above 0.5. Under the sealed protocol the hypothesis that the in-band split drives most of the gain is refuted. On the average set, most of the gain comes from changing which proposals the Swiss NSF rule accepts or rejects outright. The interval half-width is 0.140, inside the precision floor of 0.15 set before the run. The development slice (6 sets, mean 0.31) pointed the other way and did not carry over.

Evidence label: actual local execution, locally frozen protocol, separately implemented local validation (18 of 18 checks), clean rerun (30 of 30 sets identical, max difference 0.0).

## Control

The Swiss NSF rule is the control, run on the same intervals and point estimates as MERIT. All gains are measured against it. Per set, the mean gain of MERIT over it is 0.0756 in worst-case utility divided by k.

## By density (5 sets each), mean share kept

0.60: 0.483. 0.65: 0.614. 0.70: 0.600. 0.75: 0.800. 0.80: 0.800. 0.85: 0.800. The Spearman correlation of the share with density is 0.49 (p = 0.006, 30 sets). This is a secondary measure from the protocol, computed after the sealed run from its output.

## What the average hides (exploratory, not in the protocol)

The per-set share falls into two groups. In 15 of 30 sets the flattened rule keeps the whole gain (share 1.0). In 7 of 30 it keeps none (share 0.0), and in the other 8 it falls between. Those 7 sets have the largest gains: their mean gain is 0.129, against 0.051 for the 15 sets with share 1.0. When I weight each set by its gain, the flattened rule keeps 0.503 of the total gain, about half. So the equal-weight mean says most of the gain sits outside the band, while most of the gain in absolute terms is split about evenly. This weighting was chosen after seeing the data and carries no test.

## What failed

- The first hypothesis, that in-band strict dominance drives the gain, was dropped before the seal. Every band interval contains the funding line, so the dominance share is 0 by construction (0 in 6 of 6 development sets).
- The per-proposal LP did not finish one sparse set in 8 minutes. The grouped LP, one variable per distinct interval, runs in about 0.05 s per set.
- The baseline reproduced Figure 3b (0.934, 0.939, 0.943) and the Swiss NSF row of Table 1. It did not reproduce MERIT's Table 1 shares: 29.5 % accepted and 2.3 % randomised, where the paper reports 28.3 % and 3.4 %. The worst-case LP has many optimal probability vectors with the same value, and I did not reimplement the ex post validity step. The endpoint uses only worst-case values, which are unique.

## Limits

- The claim covers these 30 sparse Manski sets for the Swiss NSF 2020 call at k = 106. It says nothing about the Bayesian-model intervals, the NeurIPS or ICLR data, or other k.
- The flattened rule depends on which optimal MERIT vector the solver returns. A different optimal vector could give a different share on the same set. I did not test this.
- The validator rechecked the share and the interval from the run output but did not recompute worst-case values from the intervals with an independent oracle.
- The input sets are an unlicensed derived file from the authors' repository, read only from private/. I did not rebuild them from the CC BY 4.0 votes.

## Unrun

- Independent worst-case oracle for the validator: not written.
- Sensitivity of the share to the choice among optimal MERIT vectors: not run.
- Rebuilding the sparse Manski sets from the Zenodo 4531160 votes: not written.
- Ex post validity post-processing (Algorithm 5) and sampling: not reimplemented.
- The 24 held-back sets (iter 6 to 9): not used.
- Literature search for later work on decomposing lottery gains: not searched.
