"""Baseline: Figure 3b Swiss NSF worst-case utilities on the released 50 % intervals."""
import json
import os
import sys
import time

import pandas as pd

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(PKG, "src"))
from merit import merit, swiss_nsf, top_k, worst_case_utility  # noqa: E402

INTERVALS = os.path.join(PKG, "private/code/lottery/data/SwissNSFData/intervals.csv")
K = 106


def load():
    df = pd.read_csv(INTERVALS).sort_values("m", kind="stable").reset_index(drop=True)
    n = len(df)
    intervals = list(zip(n - df["h"], n - df["l"]))
    x = list(n - df["m"])
    return intervals, x


def shares(p):
    n = len(p)
    return {"accept_pct": 100.0 * sum(1 for v in p if v > 1 - 1e-7) / n,
            "random_pct": 100.0 * sum(1 for v in p if 1e-7 < v < 1 - 1e-7) / n}


def main(out):
    intervals, x = load()
    t = time.time()
    p_m, v_m, info = merit(intervals, K)
    secs = time.time() - t
    p_s = swiss_nsf(intervals, x, K)
    p_d = top_k(x, K)
    res = {"n": len(intervals), "k": K,
           "worst_case_utility": {"deterministic": worst_case_utility(intervals, p_d, K),
                                  "swiss_nsf": worst_case_utility(intervals, p_s, K), "merit": v_m},
           "merit_shares": shares(p_m), "swiss_shares": shares(p_s),
           "merit_p_range_random": [float(min((v for v in p_m if 1e-7 < v < 1 - 1e-7), default=float("nan"))),
                                    float(max((v for v in p_m if 1e-7 < v < 1 - 1e-7), default=float("nan")))],
           "swiss_band_p": float(max((v for v in p_s if 0 < v < 1), default=float("nan"))),
           "merit_info": info, "merit_seconds": secs}
    with open(out, "x") as f:
        json.dump(res, f, indent=2)
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main(sys.argv[1])
