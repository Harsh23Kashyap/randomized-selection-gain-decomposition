import itertools
import os
import sys

import numpy as np
import pytest

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(PKG, "src"))
sys.path.insert(0, os.path.join(PKG, "scripts"))
from merit import flatten_band, merit, swiss_nsf, top_k, worst_case_utility  # noqa: E402


def brute_worst(intervals, p, k):
    n = len(intervals)
    best = np.inf
    for s in itertools.combinations(range(n), k):
        ss = set(s)
        if all(a in ss for b in ss for a in range(n) if intervals[a][0] > intervals[b][1]):
            best = min(best, sum(p[i] for i in s))
    return best / k


@pytest.mark.parametrize("seed", range(20))
def test_oracle_matches_brute_force(seed):
    rng = np.random.default_rng(seed)
    n, k = 7, 3
    lo = rng.integers(0, 6, n)
    iv = [(int(a), int(a + rng.integers(0, 4))) for a in lo]
    p = rng.dirichlet(np.ones(n)) * k
    p = np.minimum(p, 1.0)
    assert worst_case_utility(iv, p, k) == pytest.approx(brute_worst(iv, p, k))


@pytest.mark.parametrize("seed", range(10))
def test_merit_at_least_swiss_and_topk(seed):
    rng = np.random.default_rng(100 + seed)
    n, k = 9, 4
    lo = rng.integers(0, 6, n)
    iv = [(int(a), int(a + rng.integers(0, 4))) for a in lo]
    x = [a + 0.5 * (b - a) for a, b in iv]
    p, v, _ = merit(iv, k)
    assert p.sum() == pytest.approx(k)
    assert v == pytest.approx(brute_worst(iv, p, k))
    assert v >= worst_case_utility(iv, swiss_nsf(iv, x, k), k) - 1e-9
    assert v >= worst_case_utility(iv, top_k(x, k), k) - 1e-9


def test_flatten_band_preserves_total():
    iv = [(5, 6), (3, 5), (2, 4), (1, 3), (0, 1)]
    x = [5.5, 4, 3, 2, 0.5]
    p = np.array([1.0, 0.7, 0.3, 0.0, 0.0])
    q = flatten_band(iv, x, 2, p)
    assert q.sum() == pytest.approx(p.sum())


def test_runner_refuses_existing_output(tmp_path, monkeypatch):
    import run_protocol
    monkeypatch.setattr(run_protocol, "PKG", str(tmp_path))
    monkeypatch.setattr(run_protocol.integrity, "check_seal", lambda pkg: [])
    monkeypatch.setattr(run_protocol.integrity, "sha256_file", lambda p: run_protocol.SPARSE_SHA256)
    (tmp_path / "results" / "runs" / "r1").mkdir(parents=True)
    with pytest.raises(SystemExit, match="never overwritten"):
        run_protocol.main("r1")


def test_runner_refuses_broken_seal(monkeypatch):
    import run_protocol
    monkeypatch.setattr(run_protocol.integrity, "check_seal", lambda pkg: ["changed: PROTOCOL.md"])
    with pytest.raises(SystemExit, match="seal check failed"):
        run_protocol.main("never")


def test_stratified_ci_contains_point():
    import run_protocol
    rows = [{"density": d, "retained": r} for d in (0.6, 0.7) for r in (0.1, 0.2, 0.3)]
    point, lo, hi = run_protocol.stratified_mean_ci(rows, boot=500)
    assert lo <= point <= hi
