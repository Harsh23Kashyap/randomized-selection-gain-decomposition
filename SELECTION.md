# SELECTION: Giulia Fanti (CMU)

Checked 2026-12-01. Speed-first rule for this package: shortlist at most 2 papers and take the first that passes the feasibility gate. The first candidate passed, so the second was not assessed. The candidate came from an author search of arXiv.

## Candidate 1: A Principled Approach to Randomized Selection under Uncertainty: Applications to Peer Review and Grant Funding

- Venue and year: arXiv preprint 2506.19083, v3 dated 2025-10-22 (v1 2025-06-23), category cs.GT. No peer-reviewed venue is printed on the paper.
- Authors: Alexander Goldberg, Giulia Fanti, Nihar B. Shah. Fanti is author 2 of 3. All three list Carnegie Mellon University; the paper prints her CMU email address (recorded in PROFILE.md, which stays out of the public release). Goldberg appears as a former Ph.D. student on her team page.
- Open access: https://arxiv.org/abs/2506.19083v3, license CC BY 4.0 (linked from the arXiv abstract page).
- Code: https://github.com/akgoldberg/lottery, commit da1b354a2569558a4b3d97d2d22ee727611bc6cf (2026-01-06). The repository has no LICENSE file (checked the shallow clone). It therefore stays in private/code/ and the mechanism must be reimplemented for any public file.
- Code dependencies: requirements.txt lists gurobipy, matplotlib, numpy, pandas, scipy. Gurobi is commercial; the pip trial license is size-limited. A reimplementation would solve the same linear programs with scipy's HiGHS solver, which is free.
- Data: Swiss NSF individual panel votes, Zenodo record 4531160 ("Individual votes of two SNSF funding Calls", Rachel Heyard, 2021-02-10), license CC BY 4.0, one 33,462-byte xlsx file. The repository also ships derived interval files for the 353 proposals (data/SwissNSFData/intervals.csv, manski_intervals.csv) that are unlicensed repository content. The NeurIPS 2024 and ICLR 2025 datasets come from OpenReview and are not needed for the chosen result.

### Feasibility gate
- Authorship: pass (Fanti is a named CMU co-author).
- Access: pass (CC BY 4.0 PDF and LaTeX source).
- Artifact: pass with a constraint. Code is public and pip-installable, but unlicensed, so it is used only in private/ and the method is reimplemented. Gurobi is replaced by scipy HiGHS.
- Data: pass. The Swiss NSF votes are public under CC BY 4.0. Manski-bound intervals can be computed from the votes with pandas; the Bayesian-model intervals need the Swiss NSF R pipeline (the repository's route uses Docker, which is not allowed here), so that variant would use the shipped intervals.csv privately or be marked unrun.
- Compute fit: pass. The Swiss NSF case has n = 353 proposals and k = 106 selected (k is set in experiments/dataset_sims.py). The paper reports MERIT runs on a 2019 laptop in under 5 minutes even for n = 11,520; n = 353 is a small linear program. My estimate for the primary experiment plus its clean rerun is well under 30 minutes on CPU; this is an estimate, not a measurement.
- Scale: full scale. The Swiss NSF result uses the whole 353-proposal dataset, so no downscaling is needed for the effect to show.
- Not a wall-clock timing study and no compile-from-source toolchain: the reproduced quantity is a worst-case utility and selection probabilities, not runtime.

Gate result: PASS.

### Substance scores (my judgment, out of 100)
- Scientific value, 24 of 30: a new maximin formulation for funding lotteries with a polynomial-time algorithm and a deployed comparator (the Swiss NSF rule).
- Centrality, 20 of 25: Fanti is a co-author from her own group; the topic (selection under uncertainty, data and decision transparency) sits beside rather than inside her privacy core.
- Headroom, 15 of 20: the paper's limitations name open extensions (variable-cost proposals, extra pairwise comparisons, richer utilities) that can be tested on the same data.
- Scale invariance, 14 of 15: the primary case runs at the paper's full scale.
- Application and fit, 8 of 10: grant lotteries are in use at several funders the paper lists; the work is plain linear programming on public data.
- Total: 81 of 100.

### Result to reproduce
Swiss NSF dataset, n = 353, k = 106: worst-case utility under the interval order (Figure 3b: Deterministic 0.934, Swiss NSF 0.939, MERIT 0.943) and the Table 1 rows for Swiss NSF and Swiss NSF (Manski bounds) (MERIT 28.3 % accept and 3.4 % random; Swiss NSF rule 28.0 % and 3.7 %, with p = 0.54 on the original intervals).

## Candidate 2: not assessed

The first candidate passed the gate, so no second paper was examined, per the speed-first rule.

## Ethics check
- No attack on any live system; the work is optimization over published review scores.
- Personal data: the Zenodo file holds individual panel votes for anonymised proposals, published by the funder under CC BY 4.0. I did not open the file in this stage. Before use, check that it contains no reviewer or applicant names; if it does, keep only proposal-level aggregates and never publish row-level votes.
- Outputs describe how a selection rule behaves, not any real applicant's outcome; any page must say the lottery here is a simulation, not the funder's decision.
- Result: no blocker found at this stage.

## Contact state
share_only_one_email: one short share-only note that mentions the earlier email (no reply on record). See PROFILE.md.

## Chosen paper
Chosen paper: A Principled Approach to Randomized Selection under Uncertainty: Applications to Peer Review and Grant Funding (Goldberg, Fanti, Shah; arXiv 2506.19083v3). It won because it was the first and only shortlisted candidate, it passed the gate with pip-only tools after replacing Gurobi with HiGHS, its data are CC BY 4.0, and its Swiss NSF result runs at full scale in minutes.
