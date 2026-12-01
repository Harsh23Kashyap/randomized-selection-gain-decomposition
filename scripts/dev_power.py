"""Development-slice check (iter 0 of each density) run before the seal."""
import json
import os
import sys

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(PKG, "src"))
from merit import band_dominance_fraction, merit, swiss_nsf, worst_case_utility  # noqa: E402
from sparse_sets import DEV_ITERS, K, band_hull, load_sets  # noqa: E402

rows = []
for (d, it), (iv, x) in load_sets().items():
    if it not in DEV_ITERS:
        continue
    _, vm, _ = merit(iv, K)
    vs = worst_case_utility(iv, swiss_nsf(iv, x, K), K)
    frac, m = band_dominance_fraction(iv, x, K)
    hv = band_hull(iv, x, K)
    _, vmh, _ = merit(hv, K)
    vsh = worst_case_utility(hv, swiss_nsf(hv, x, K), K)
    rows.append({"density": d, "iter": it, "band": m, "dom_frac": frac, "merit": vm, "swiss": vs,
                 "gain": vm - vs, "gain_hull": vmh - vsh})
    print(json.dumps(rows[-1]))
with open(sys.argv[1], "x") as f:
    json.dump(rows, f, indent=2)
