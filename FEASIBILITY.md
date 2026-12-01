# Feasibility

Checked 2026-12-01 on this laptop (Apple M4 Pro, arm64, macOS Darwin 25.6.0).

## Tools

- uv 0.11.31 (Homebrew). Environment Python: CPython 3.13.14 chosen by uv.
- numpy 2.2.6, scipy 1.15.3 (linprog, HiGHS), pandas 2.2.3, pytest 8.3.5. Pinned in environment/pyproject.toml, locked in environment/uv.lock (sha256 19e2d024316f7f99b88765400fa37e9fcb4939f9cb5b0f0a7d726a50f5b8d6bd).
- No Gurobi, no Docker, no network access at run time.

## Install commands used

```
cd environment
uv lock
uv sync
```

## Pinned inputs

- Code reference (private, unlicensed, read only): github.com/akgoldberg/lottery at da1b354a2569558a4b3d97d2d22ee727611bc6cf, in private/code/lottery.
- data/SwissNSFData/intervals.csv, sha256 e61c31b7308c1c57748578c2a711234941e80e3197a0451319b6ed5139f4bfc3 (baseline input).
- data/SwissNSFData/manski_bounds_sparse.csv, sha256 dd675c03faba28d21d8e95c243022a7d06f2a9d1488f8e3843fb2d814b8f87c9 (protocol input; 21,180 rows, 60 sets of 353).
- Both are derived files from an unlicensed repository. They stay in private/ and no row of them is copied into a public file.

## Preflight

- tests/: 34 of 34 passed (oracle against brute force on 20 random 7-proposal cases, MERIT against brute force and both comparators on 10 random 9-proposal cases, runner refusal checks).
- Baseline: Figure 3b values reproduced (BASELINE_FIDELITY.md).
- Solver cost: a single-cut solver did not finish one sparse set in about 8 minutes of CPU, and a multi-cut solver did not finish one in 300 s. Sparse sets have only 14 distinct intervals at density 0.85, so I solve the LP with one variable per distinct interval; exchangeable proposals can share p without loss, by averaging any optimum over their permutations. That solver finishes one sparse set in 0.05 s.
