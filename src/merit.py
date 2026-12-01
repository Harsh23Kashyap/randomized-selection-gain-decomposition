"""Reimplementation from the pseudocode of arXiv 2506.19083v3 (Algorithms 2, 3 and 4).

Intervals are (l, u) pairs with larger meaning better. Proposal a is above b
when l_a > u_b. The worst case is taken over rankings consistent with that order.
"""
import numpy as np
from scipy.optimize import linprog


def _order(intervals):
    lows = np.array([a for a, _ in intervals], dtype=float)
    return np.argsort(-lows, kind="stable")


def candidate_sets(intervals, p, k):
    """Yield (value, index set) for each position's least-mass up-closed size-k set.

    For position i in decreasing-l order, the set holds every earlier proposal and the
    k - i smallest-p later proposals whose upper end reaches l of position i. The minimum
    over positions is the worst case (Algorithm 3).
    """
    p = np.asarray(p, dtype=float)
    order = _order(intervals)
    lo = np.array([intervals[j][0] for j in order], dtype=float)
    hi = np.array([intervals[j][1] for j in order], dtype=float)
    ps = p[order]
    n = len(order)
    prefix = 0.0
    for i in range(min(k, n - 1) + 1):
        need = k - i
        later = np.arange(i + 1, n)
        later = later[hi[later] >= lo[i]]
        if len(later) >= need:
            pick = later[np.argsort(ps[later], kind="stable")[:need]] if need else later[:0]
            yield prefix + ps[pick].sum(), [int(order[j]) for j in range(i)] + [int(order[j]) for j in pick]
        prefix += ps[i]


def worst_case_set(intervals, p, k):
    """Return (value, index set) of the up-closed size-k set with least probability mass."""
    return min(candidate_sets(intervals, p, k), key=lambda t: t[0])


def worst_case_utility(intervals, p, k):
    return worst_case_set(intervals, p, k)[0] / k


def swiss_nsf(intervals, x, k):
    line = sorted(x, reverse=True)[k - 1]
    above = [i for i, (a, _) in enumerate(intervals) if a > line]
    band = [i for i, (a, b) in enumerate(intervals) if a <= line <= b]
    p = np.zeros(len(intervals))
    p[above] = 1.0
    if band:
        p[band] = (k - len(above)) / len(band)
    return p


def top_k(x, k):
    p = np.zeros(len(x))
    p[np.argsort(-np.asarray(x, dtype=float), kind="stable")[:k]] = 1.0
    return p


def merit(intervals, k, tol=1e-9, max_iter=5000):
    """Cutting-plane solve of max_p min_T sum_{i in T} p_i, with HiGHS in place of Gurobi.

    Proposals with identical intervals are exchangeable, so averaging any optimum over
    their permutations gives an optimum with equal p inside each group; the LP is
    solved over one variable per distinct interval.
    """
    n = len(intervals)
    keys = sorted(set(intervals))
    gid = np.array([keys.index(iv) for iv in intervals])
    g = len(keys)
    lo = np.array([a for a, _ in keys], dtype=float)
    hi = np.array([b for _, b in keys], dtype=float)
    size = np.bincount(gid, minlength=g)
    n_above = np.array([size[lo > hi[t]].sum() for t in range(g)])
    n_below = np.array([size[hi < lo[t]].sum() for t in range(g)])
    bounds = [(0.0, 0.0) if n_above[t] >= k else (1.0, 1.0) if n_below[t] >= n - k else (0.0, 1.0) for t in range(g)]
    bounds.append((None, None))
    c = np.zeros(g + 1)
    c[-1] = -1.0
    a_eq = np.append(size.astype(float), 0.0)[None, :]
    cuts = [np.bincount(gid[_order(intervals)[:k]], minlength=g)]
    for it in range(max_iter):
        a_ub = np.hstack([-np.array(cuts, dtype=float), np.ones((len(cuts), 1))])
        res = linprog(c, A_ub=a_ub, b_ub=np.zeros(len(cuts)), A_eq=a_eq, b_eq=[k], bounds=bounds, method="highs")
        if res.status != 0:
            raise RuntimeError(f"LP failed: {res.message}")
        q, v = res.x[:g], res.x[-1]
        p = q[gid]
        cands = list(candidate_sets(intervals, p, k))
        val = min(cv for cv, _ in cands)
        if val >= v - tol:
            return np.clip(p, 0.0, 1.0), val / k, {"iterations": it + 1, "cuts": len(cuts), "groups": g}
        for cv, sset in cands:
            if cv < v - tol:
                cuts.append(np.bincount(gid[sset], minlength=g))
    raise RuntimeError("cutting planes did not converge")


def band_dominance_fraction(intervals, x, k):
    """Share of ordered pairs inside the Swiss NSF lottery band where one interval lies strictly above the other."""
    line = sorted(x, reverse=True)[k - 1]
    band = [i for i, (a, b) in enumerate(intervals) if a <= line <= b]
    m = len(band)
    if m < 2:
        return 0.0, m
    lo = np.array([intervals[i][0] for i in band], dtype=float)
    hi = np.array([intervals[i][1] for i in band], dtype=float)
    dom = (lo[:, None] > hi[None, :]).sum()
    return float(dom) / (m * (m - 1) / 2), m


def flatten_band(intervals, x, k, p):
    """Keep p outside the Swiss NSF band and replace p inside it by its band mean."""
    line = sorted(x, reverse=True)[k - 1]
    band = [i for i, (a, b) in enumerate(intervals) if a <= line <= b]
    q = np.array(p, dtype=float)
    if band:
        q[band] = q[band].mean()
    return q
