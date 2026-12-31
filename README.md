# Where MERIT's worst-case gain over the Swiss NSF rule comes from

[Open the interactive study](https://harsh23kashyap.github.io/randomized-selection-gain-decomposition/)

This is an independent study of one paper: Goldberg, Fanti, Shah, "A Principled Approach to Randomized Selection under Uncertainty: Applications to Peer Review and Grant Funding", arXiv 2506.19083v3 (https://arxiv.org/abs/2506.19083v3, CC BY 4.0). The paper proposes MERIT, a randomized selection rule that maximizes worst-case expected utility when each proposal's quality is known only as an interval.

## Question

On the Swiss NSF 2020 call (353 proposals, k = 106 funded), MERIT has a higher worst-case utility than the Swiss NSF lottery rule. Does that gain come from how MERIT splits probability inside the Swiss NSF lottery band, or from changing which proposals are accepted or rejected outright?

## Finding

- MERIT has the higher worst-case utility on 30 of 30 evaluation sets (sparse Manski interval sets, 6 densities with 5 sets each). The control is the Swiss NSF rule on the same intervals.
- Flattening MERIT's split inside the band (band members get the band mean of MERIT's probabilities) keeps 0.683 of MERIT's gain, equal weight per density, 95 % stratified bootstrap interval 0.535 to 0.814 (10,000 resamples, seed 80).
- The interval lies above 0.5, so the sealed hypothesis (the in-band split drives most of the gain) is refuted. The target was missed.
- Exploratory, chosen after seeing the data: weighted by each set's gain, the flattened rule keeps 0.503 of the total gain. In 15 of 30 sets it keeps all of it, in 7 of 30 none, and those 7 sets have the largest gains.
- Main limit: the share depends on which optimal MERIT vector the solver returns, and that was not tested.

Full write-up: FINDINGS.md, CLAIMS.md (14 claims, C1 to C14), SUBSTANCE.md.

## What was reproduced, extended and built

- Reproduced: Figure 3b Swiss NSF worst-case utilities 0.934, 0.939, 0.943 (Deterministic, Swiss NSF, MERIT) and the Swiss NSF row of Table 1. Not reproduced: MERIT's Table 1 shares (29.5 % accepted and 2.3 % randomized here, 28.3 % and 3.4 % in the paper), because the LP optimum is not unique and the ex post validity step was not reimplemented. See BASELINE_FIDELITY.md.
- Extended and measured: the flattened-band decomposition above, under a protocol sealed before the run (PROTOCOL.md, results/freeze.json).
- Application: website/ is a static site with the question, both findings, a per-set share chart for the 30 sets and a case docket that compares two sets and exports a case note.

## Install and run

From this folder, with uv 0.11.31 and Python 3:

```
cd environment && uv sync && cd ..
environment/.venv/bin/python -m pytest -q tests
environment/.venv/bin/python validate/validate_eval.py
environment/.venv/bin/python validate/compare_rerun.py rerun-2
```

The input interval sets come from github.com/akgoldberg/lottery at commit da1b354, which has no license, so they are not part of this release. environment/README.md gives the clone and hash-check steps. The sealed evaluation is `environment/.venv/bin/python scripts/run_protocol.py eval-1`; it takes about 6 seconds and must not be rerun under the same name.

Site:

```
cd website && npm ci && npm run build && npm run check
npm run preview
```

`npm run preview` serves on 127.0.0.1. Set SITE_BASE to the path the host serves the site under before `npm run build` (default `./`).

## Evidence labels

- Primary result: actual local execution, locally frozen.
- Validation: separately implemented local validation, 18 of 18 checks, 5 of 5 planted corruptions rejected.
- Rerun: clean rerun, 30 of 30 sets identical, max difference 0.0.
- Site: locally QA checked, 39 of 39 checks.
- Hosting: awaiting deployment.

## Limits

- The claim covers 30 sparse Manski sets for the Swiss NSF 2020 call at k = 106 only. It says nothing about the Bayesian-model intervals, the NeurIPS or ICLR data, or other k.
- The validator rechecked shares and the interval from the run output but did not recompute worst-case values with an independent oracle.
- The input sets were not rebuilt from the CC BY 4.0 Zenodo votes (record 4531160).
- Unrun: the independent oracle, the sensitivity to the optimal MERIT vector, the 24 held-back sets, the ex post validity step, and a literature search for later work.

## Licenses and credits

Our code is MIT (LICENSE). The paper is CC BY 4.0. Data and third-party terms: DATA_AND_LICENSES.md and THIRD_PARTY_NOTICES.md.

This study was done with AI assistance by Harsh Kashyap. It is not affiliated with, reviewed or endorsed by the paper's authors or their institutions.
