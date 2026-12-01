# Environment setup on a fresh machine

1. Install uv (0.11.31 used here).
2. From this folder: `uv sync` (reads uv.lock; installs numpy 2.2.6, scipy 1.15.3, pandas 2.2.3, pytest 8.3.5 into environment/.venv).
3. Get the inputs: `git clone https://github.com/akgoldberg/lottery private/code/lottery` from the package root, then `git -C private/code/lottery checkout da1b354a2569558a4b3d97d2d22ee727611bc6cf`. The repository has no license, so keep it in private/.
4. Check hashes: `shasum -a 256 private/code/lottery/data/SwissNSFData/intervals.csv private/code/lottery/data/SwissNSFData/manski_bounds_sparse.csv` must match FEASIBILITY.md.
5. Tests: `environment/.venv/bin/python -m pytest -q tests` from the package root.
6. Baseline: `environment/.venv/bin/python scripts/baseline.py results/baseline/<new-name>.json`.
