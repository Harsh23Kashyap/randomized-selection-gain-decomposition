# Gap

Paper: Goldberg, Fanti, Shah, "A Principled Approach to Randomized Selection under Uncertainty: Applications to Peer Review and Grant Funding", arXiv 2506.19083v3 (https://arxiv.org/abs/2506.19083v3).

## Demonstrated

- MERIT chooses selection probabilities that maximise the worst-case expected share of the true top k, over every ranking consistent with the reviewers' quality intervals (Sections 3 and 4).
- On the Swiss NSF 2020 call (n = 353, k = 106, the funder's 50 % Bayesian rank intervals), Figure 3b reports worst-case utility 0.934 for deterministic top-k, 0.939 for the Swiss NSF lottery rule and 0.943 for MERIT. The gap to the Swiss NSF rule is 0.004 on this one dataset.
- On Manski-bound intervals built from the same votes with reviewer-proposal pairs removed at random, Figure 5 shows MERIT above the Swiss NSF rule at every sparsity from 0.15 to 0.40 missing, while deterministic selection drops to about 0.03 at 0.40 missing (plot reading, no table).
- Assumptions: equal budgets, the intervals contain the truth, and only the interval order is used.

## Reproducible here

- The three Figure 3b Swiss NSF values reproduce to three decimals with my reimplementation (scipy HiGHS, no Gurobi) on the released intervals; see BASELINE_FIDELITY.md.
- The Swiss NSF rule's Table 1 row reproduces exactly. MERIT's Table 1 row does not, because the optimum is not unique.
- The 60 released sparse Manski interval sets (6 densities from 0.60 to 0.85 kept, 10 draws each) run in under a second each with the grouped solver.

## Weakness

The paper reports how much MERIT gains over the Swiss NSF rule, not where the gain comes from. MERIT can differ from the Swiss NSF rule in two places: how it splits probability among proposals in the Swiss NSF lottery band, and whether it moves probability onto or off proposals the Swiss NSF rule accepts or rejects outright. A funder deciding whether a simpler rule would do needs to know which of the two carries the gain. On my 6-set development slice the answer changed with density (retained share 0.27 to 1.0 at densities 0.60 to 0.70, 0.0 at 0.75 to 0.85).

## Prior work

The paper compares rules by utility only (Figures 3 to 5, Table 1). Table 1 shows MERIT's probability range but does not split the utility gap by band. I did not search for later work at quick depth.

## Outcomes

- Useful: a clear answer that the in-band split (or the outside-band reassignment) carries most of the gain on the sparse Manski sets, with a 95 % interval that excludes 0.5.
- Tie: the interval contains 0.5, so both parts matter and neither explanation wins.
- Failure: the solver does not converge on the cohort, or the input hash differs from the sealed value.
