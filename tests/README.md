# tests

test_merit.py has 6 test functions, 34 cases with parameters: the worst-case utility against brute force on small random instances, MERIT at least as good as the Swiss NSF rule and top-k, the flattened band keeping the total probability, the sealed runner refusing an existing output or a broken seal, and the stratified interval containing its point estimate.

From the package folder: `environment/.venv/bin/python -m pytest -q tests` (34 of 34 passed on 2026-12-01, about 6 seconds).
