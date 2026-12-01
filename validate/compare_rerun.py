"""Compare a clean rerun against eval-1 by the PROTOCOL.md rerun tolerance (1e-6 absolute).

Usage: python validate/compare_rerun.py <rerun-name>
"""
import json
import os
import sys

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOL = 1e-6
SET_FIELDS = ["merit", "swiss", "flat", "gain", "retained"]


def summary(run):
    with open(os.path.join(PKG, f"results/runs/{run}/summary.json")) as f:
        return json.load(f)


def main(rerun):
    a, b = summary("eval-1"), summary(rerun)
    diffs = []
    if len(a["rows"]) != len(b["rows"]):
        diffs.append(f"row count {len(a['rows'])} vs {len(b['rows'])}")
    for i, (x, y) in enumerate(zip(a["rows"], b["rows"])):
        if (x["density"], x["iter"]) != (y["density"], y["iter"]):
            diffs.append(f"rows[{i}] set id differs")
        for k in SET_FIELDS:
            if abs(x[k] - y[k]) > TOL:
                diffs.append(f"rows[{i}].{k}: {x[k]} vs {y[k]}")
        for k in ("iterations", "cuts", "groups"):
            if x["merit_info"][k] != y["merit_info"][k]:
                diffs.append(f"rows[{i}].merit_info.{k}: {x['merit_info'][k]} vs {y['merit_info'][k]}")
    sa, sb = a["summary"], b["summary"]
    for k in ("retained_mean",):
        if abs(sa[k] - sb[k]) > TOL:
            diffs.append(f"summary.{k}: {sa[k]} vs {sb[k]}")
    for j in (0, 1):
        if abs(sa["ci95"][j] - sb["ci95"][j]) > TOL:
            diffs.append(f"summary.ci95[{j}]: {sa['ci95'][j]} vs {sb['ci95'][j]}")
    for k in ("n_sets", "n_with_gain", "verdict", "seed", "boot"):
        if sa[k] != sb[k]:
            diffs.append(f"summary.{k}: {sa[k]} vs {sb[k]}")
    max_abs = max(abs(x[k] - y[k]) for x, y in zip(a["rows"], b["rows"]) for k in SET_FIELDS)
    print(json.dumps({"rerun": rerun, "matched": not diffs, "differences": diffs, "max_abs_set_diff": max_abs}))


if __name__ == "__main__":
    main(sys.argv[1])
