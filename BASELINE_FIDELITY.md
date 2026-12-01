# Baseline fidelity

Written 2026-12-01 before the baseline ran. The Verdict section was added after the run.

## Reported

arXiv 2506.19083v3, Figure 3b (page 16), Swiss NSF case, n = 353 proposals, k = 106: worst-case utility 0.934 for Deterministic, 0.939 for the Swiss NSF rule, 0.943 for MERIT. Table 1 (page 18), Swiss NSF row: MERIT accepts 28.3 % of proposals outright and randomises 3.4 %; the Swiss NSF rule accepts 28.0 % and randomises 3.7 %, with p = 0.54 in its lottery band.

The authors do not release result files for these numbers (the repository's res/ folder is not shipped). They do release the derived input intervals (data/SwissNSFData/intervals.csv at commit da1b354), so this baseline is a reimplementation run on the released inputs, not a replay of released outputs.

## Ours

- Inputs: the released intervals.csv (sha256 e61c31b7308c1c57748578c2a711234941e80e3197a0451319b6ed5139f4bfc3), 50 % intervals converted as l = n - h, u = n - l, point estimate n - m, as the paper's loader does. The file is unlicensed repository content and is read only from private/.
- Code: my reimplementation in src/merit.py of the separation oracle (Algorithm 3), the cutting-plane solve (Algorithm 4) and the Swiss NSF rule (Algorithm 2), written from the paper's pseudocode.
- Solver: scipy 1.15.3 linprog with HiGHS, in place of Gurobi 12.0.1.
- Deterministic is top-k by the point estimate n - m. I could not confirm from the pages read whether the paper's "Deterministic (mean)" bar uses this point estimate or mean reviewer scores, which intervals.csv does not hold.
- Not reimplemented: ex post validity post-processing (Algorithm 5) and sampling. The paper states the post-processing never lowers the worst-case objective, so the reported worst-case utility does not depend on it.
- Worst-case utility is the oracle value divided by k.

## Tolerance

- Each of the three worst-case utilities within 0.001 absolute of the reported value after rounding to three decimals.
- The ordering Deterministic < Swiss NSF < MERIT holds.
- Table 1 shares (accepted with p = 1, randomised with 0 < p < 1) within 0.3 percentage points, about one proposal out of 353, for both rules.
- Anything outside this is a discrepancy that I record and explain before the protocol is sealed.

## Verdict

Run 2026-12-01, logs in results/baseline/ (three runs: the first single-cut solver, a multi-cut solver, and the grouped-variable solver later used by the protocol).

- Worst-case utility, all three runs: Deterministic 0.93396, Swiss NSF 0.93904, MERIT 0.94340. Rounded: 0.934, 0.939, 0.943, equal to Figure 3b. Ordering holds. Within tolerance.
- Swiss NSF rule shares: 28.0 % accepted (99 of 353), 3.7 % randomised (13 of 353), band p = 0.538 (7 of 13). Equal to Table 1. Within tolerance.
- MERIT shares: outside tolerance. The grouped solver accepts 29.5 % (104 of 353) and randomises 2.3 % (8 of 353), with lottery p = 0.25 for all 8; Table 1 reports 28.3 %, 3.4 % and p = 0.5. The first solver gave 29.2 % and 2.3 % with p from 0.33 to 0.67. Decision: the worst-case LP has many optimal p vectors with the same value, so these shares depend on which vertex the solver returns and on the ex post validity step I did not reimplement. I do not chase this at quick depth. The protocol's endpoint uses only worst-case values, which are unique, and never MERIT's share table.
- MERIT solve time on n = 353: 3.2 s for the single-cut solver (218 iterations), measured on this laptop.
