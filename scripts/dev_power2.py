"""Development-slice check 2 (iter 0 of each density): share of MERIT's gain kept when its band allocation is flattened."""
import json
import os
import sys

import numpy as np

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(PKG, "src"))
from merit import flatten_band, merit, swiss_nsf, worst_case_utility  # noqa: E402
from sparse_sets import DEV_ITERS, K, load_sets  # noqa: E402

rows = []
for (d, it), (iv, x) in load_sets().items():
    if it not in DEV_ITERS:
        continue
    pm, vm, _ = merit(iv, K)
    vs = worst_case_utility(iv, swiss_nsf(iv, x, K), K)
    vf = worst_case_utility(iv, flatten_band(iv, x, K, pm), K)
    rows.append({"density": d, "iter": it, "merit": vm, "swiss": vs, "flat": vf, "retained": (vf - vs) / (vm - vs)})
    print(json.dumps(rows[-1]))
r = np.array([row["retained"] for row in rows])
print(json.dumps({"mean_retained": r.mean(), "sd_retained": r.std(ddof=1), "n": len(r)}))
with open(sys.argv[1], "x") as f:
    json.dump(rows, f, indent=2)
