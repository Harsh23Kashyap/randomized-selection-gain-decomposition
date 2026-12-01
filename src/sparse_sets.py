"""Loads the released sparse Manski interval sets and builds the band-hull mechanism control."""
import os

import pandas as pd

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SPARSE = os.path.join(PKG, "private/code/lottery/data/SwissNSFData/manski_bounds_sparse.csv")
SPARSE_SHA256 = "dd675c03faba28d21d8e95c243022a7d06f2a9d1488f8e3843fb2d814b8f87c9"
K = 106
DEV_ITERS = (0,)
EVAL_COHORT_ITERS = tuple(range(1, 6))


def load_sets(path=SPARSE):
    df = pd.read_csv(path, index_col=0)
    out = {}
    for (density, it), g in df.groupby(["density", "iter"], sort=True):
        g = g.sort_values("x", ascending=False, kind="stable")
        out[(round(float(density), 2), int(it))] = (list(zip(g["lower"], g["upper"])), list(g["x"]))
    return out


def band_hull(intervals, x, k):
    """Widen every lottery-band interval to the band's hull, which removes strict order inside the band."""
    line = sorted(x, reverse=True)[k - 1]
    band = [i for i, (a, b) in enumerate(intervals) if a <= line <= b]
    if not band:
        return list(intervals)
    lo = min(intervals[i][0] for i in band)
    hi = max(intervals[i][1] for i in band)
    out = list(intervals)
    for i in band:
        out[i] = (lo, hi)
    return out
