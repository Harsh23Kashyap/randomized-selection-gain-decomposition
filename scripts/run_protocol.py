"""Sealed evaluation run for PROTOCOL.md. Refuses to start if the seal is broken or results exist.

Usage: python scripts/run_protocol.py <run-name>
"""
import json
import os
import sys

import numpy as np

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLKIT = os.path.join(os.path.dirname(os.path.dirname(PKG)), "toolkit")
sys.path.insert(0, os.path.join(PKG, "src"))
sys.path.insert(0, TOOLKIT)
from prt import integrity  # noqa: E402
from merit import flatten_band, merit, swiss_nsf, worst_case_utility  # noqa: E402
from sparse_sets import EVAL_COHORT_ITERS, K, SPARSE, SPARSE_SHA256, load_sets  # noqa: E402

SEED = 80
BOOT = 10000


def evaluate_set(iv, x):
    pm, vm, info = merit(iv, K)
    vs = worst_case_utility(iv, swiss_nsf(iv, x, K), K)
    vf = worst_case_utility(iv, flatten_band(iv, x, K, pm), K)
    gain = vm - vs
    return {"merit": vm, "swiss": vs, "flat": vf, "gain": gain,
            "retained": (vf - vs) / gain if gain > 1e-9 else None, "merit_info": info}


def stratified_mean_ci(rows, seed=SEED, boot=BOOT):
    by_d = {}
    for r in rows:
        if r["retained"] is not None:
            by_d.setdefault(r["density"], []).append(r["retained"])
    strata = [np.array(v) for _, v in sorted(by_d.items())]
    point = float(np.mean([s.mean() for s in strata]))
    rng = np.random.default_rng(seed)
    draws = np.array([np.mean([rng.choice(s, len(s)).mean() for s in strata]) for _ in range(boot)])
    return point, float(np.quantile(draws, 0.025)), float(np.quantile(draws, 0.975))


def verdict(lo, hi):
    if hi < 0.5:
        return "supported: in-band allocation carries most of the gain"
    if lo > 0.5:
        return "refuted: outside-band reassignment carries most of the gain"
    return "inconclusive: the interval contains 0.5"


def main(name):
    problems = integrity.check_seal(PKG)
    if problems:
        sys.exit(f"seal check failed: {problems}")
    if integrity.sha256_file(SPARSE) != SPARSE_SHA256:
        sys.exit("input file hash does not match the protocol")
    out_dir = os.path.join(PKG, "results", "runs", name)
    if os.path.exists(out_dir):
        sys.exit(f"{out_dir} exists; results are never overwritten")
    os.makedirs(out_dir)
    progress = os.path.join(out_dir, "progress.jsonl")
    rows = []
    for (d, it), (iv, x) in load_sets().items():
        if it not in EVAL_COHORT_ITERS:
            continue
        row = {"density": d, "iter": it, **evaluate_set(iv, x)}
        rows.append(row)
        integrity.append_progress(progress, row)
    point, lo, hi = stratified_mean_ci(rows)
    summary = {"n_sets": len(rows), "n_with_gain": sum(r["retained"] is not None for r in rows),
               "retained_mean": point, "ci95": [lo, hi], "verdict": verdict(lo, hi), "seed": SEED, "boot": BOOT}
    with integrity.open_new(os.path.join(out_dir, "summary.json")) as f:
        json.dump({"summary": summary, "rows": rows}, f, indent=2)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main(sys.argv[1])
