"""Independent validator for results/runs/eval-1.

Reads only raw outputs, the input CSV and the rules in PROTOCOL.md. Imports no package code.
R = (W_flat - W_swiss) / (W_merit - W_swiss); primary endpoint = mean over density strata of the
stratum mean R; 95 % stratified percentile bootstrap, 10,000 resamples, numpy default_rng seed 80.

Usage: python validate/validate_eval.py [run-name]
"""
import copy
import csv
import gzip
import hashlib
import json
import os
import sys
from collections import Counter

import numpy as np

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = "private/code/lottery/data/SwissNSFData/manski_bounds_sparse.csv"
DATA_SHA = "dd675c03faba28d21d8e95c243022a7d06f2a9d1488f8e3843fb2d814b8f87c9"
DENSITIES = [0.6, 0.65, 0.7, 0.75, 0.8, 0.85]
COHORT_ITERS = [1, 2, 3, 4, 5]
N_PROPOSALS = 353
GAIN_EPS = 1e-9
TOL = 1e-9
SEED, BOOT = 80, 10000


def sha(path):
    h = hashlib.sha256()
    with open(os.path.join(PKG, path), "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def load(run):
    base = f"results/runs/{run}"
    with open(os.path.join(PKG, base, "progress.jsonl")) as f:
        progress = [json.loads(line) for line in f if line.strip()]
    with open(os.path.join(PKG, base, "summary.json")) as f:
        summary = json.load(f)
    return progress, summary


def bootstrap(strata):
    point = float(np.mean([s.mean() for s in strata]))
    rng = np.random.default_rng(SEED)
    draws = np.array([np.mean([rng.choice(s, len(s)).mean() for s in strata]) for _ in range(BOOT)])
    return point, float(np.quantile(draws, 0.025)), float(np.quantile(draws, 0.975))


def rule(lo, hi):
    if hi < 0.5:
        return "supported"
    if lo > 0.5:
        return "refuted"
    return "inconclusive"


def check(progress, summary, data_counts):
    out = []

    def add(name, ok, detail=""):
        out.append({"name": name, "ok": bool(ok), "detail": detail})

    rows = summary["rows"]
    s = summary["summary"]
    add("summary rows equal progress.jsonl rows, same order", rows == progress, f"{len(rows)} vs {len(progress)}")
    keys = [(r["density"], r["iter"]) for r in progress]
    want = [(d, i) for d in DENSITIES for i in COHORT_ITERS]
    add("cohort membership is iter 1 to 5 of each density, in file order", keys == want,
        f"{len(set(keys))} distinct of {len(want)} expected")
    add("no development (iter 0) or held-back (iter 6 to 9) set used",
        not any(i == 0 or i >= 6 for _, i in keys))
    add("each cohort set has 353 proposals in the input file",
        all(data_counts.get(k) == N_PROPOSALS for k in want),
        f"{sum(data_counts.get(k) == N_PROPOSALS for k in want)} of {len(want)}")
    add("W values lie in [0, 1]", all(0 <= r[m] <= 1 + TOL for r in progress for m in ("merit", "swiss", "flat")))
    add("MERIT worst case >= Swiss NSF and flattened rule (MERIT is the max-min optimum)",
        all(r["merit"] >= r["swiss"] - 1e-7 and r["merit"] >= r["flat"] - 1e-7 for r in progress))
    add("gain = W_merit - W_swiss per set",
        all(abs(r["gain"] - (r["merit"] - r["swiss"])) <= TOL for r in progress))
    r_ok = True
    for r in progress:
        g = r["merit"] - r["swiss"]
        exp = (r["flat"] - r["swiss"]) / g if g > GAIN_EPS else None
        if (exp is None) != (r["retained"] is None) or (exp is not None and abs(exp - r["retained"]) > TOL):
            r_ok = False
    add("R recomputed from W values equals stored R per set", r_ok)
    with_gain = [r for r in progress if r["merit"] - r["swiss"] > GAIN_EPS]
    add("n_sets count", s["n_sets"] == len(progress) == 30, f"{s['n_sets']} reported, {len(progress)} rows")
    add("n_with_gain count", s["n_with_gain"] == len(with_gain), f"{s['n_with_gain']} reported, {len(with_gain)} recomputed")
    by_d = {}
    for r in with_gain:
        by_d.setdefault(r["density"], []).append((r["flat"] - r["swiss"]) / (r["merit"] - r["swiss"]))
    add("6 strata of 5 sets", sorted(by_d) == DENSITIES and all(len(v) == 5 for v in by_d.values()),
        str({d: len(v) for d, v in sorted(by_d.items())}))
    point, lo, hi = bootstrap([np.array(v) for _, v in sorted(by_d.items())])
    add("stratified mean R recomputed", abs(point - s["retained_mean"]) <= TOL, f"{point} vs {s['retained_mean']}")
    add("95 % bootstrap interval recomputed", abs(lo - s["ci95"][0]) <= TOL and abs(hi - s["ci95"][1]) <= TOL,
        f"[{lo}, {hi}] vs {s['ci95']}")
    add("verdict follows the protocol rule", s["verdict"].split(":")[0] == rule(lo, hi), f"rule gives {rule(lo, hi)}")
    add("seed and resample count match the protocol", s["seed"] == SEED and s["boot"] == BOOT)
    strata = {str(d): float(np.mean(v)) for d, v in sorted(by_d.items())}
    return out, {"primary_endpoint": point, "ci95": [lo, hi], "verdict": rule(lo, hi),
                 "n_sets": len(progress), "n_with_gain": len(with_gain), "mean_R_by_density": strata}


def corruptions(progress, summary):
    def both(fn):
        p, s = copy.deepcopy(progress), copy.deepcopy(summary)
        fn(p, s)
        return p, s

    def reorder(p, s):
        p[0], p[1] = p[1], p[0]
        s["rows"][0], s["rows"][1] = s["rows"][1], s["rows"][0]

    def score(p, s):
        for rows in (p, s["rows"]):
            rows[7]["flat"] += 0.01

    def membership(p, s):
        for rows in (p, s["rows"]):
            rows[12]["iter"] = 0

    def label(p, s):
        s["summary"]["verdict"] = "supported: in-band allocation carries most of the gain"

    def density_label(p, s):
        for rows in (p, s["rows"]):
            rows[3]["density"] = 0.65

    return [("swap two rows in both files", both(reorder)), ("change one flattened-rule W by 0.01", both(score)),
            ("replace a cohort set with a development set", both(membership)), ("flip the verdict label", both(label)),
            ("flip one row's density label", both(density_label))]


def main(run="eval-1"):
    data_counts = Counter()
    with open(os.path.join(PKG, DATA)) as f:
        for row in csv.DictReader(f):
            data_counts[(float(row["density"]), int(row["iter"]))] += 1
    progress, summary = load(run)
    checks, recomputed = check(progress, summary, data_counts)
    checks.append({"name": "input CSV sha256 matches PROTOCOL.md", "ok": sha(DATA) == DATA_SHA, "detail": sha(DATA)})
    with open(os.path.join(PKG, "results/freeze.json")) as f:
        sealed = json.load(f)["files"]
    bad = [p for p, h in sealed.items() if sha(p) != h]
    checks.append({"name": "sealed files unchanged since the seal", "ok": not bad,
                   "detail": f"{len(sealed) - len(bad)} of {len(sealed)} match"})
    with gzip.open(os.path.join(PKG, f"results/runs/{run}.receipt.json.gz"), "rt") as f:
        receipt = json.load(f)
    checks.append({"name": "run receipt: exit 0 and same input hash", "ok": receipt.get("returncode") == 0
                   and DATA_SHA in json.dumps(receipt.get("input_sha256", {}))})
    tests = []
    for name, (p, s) in corruptions(progress, summary):
        res, _ = check(p, s, data_counts)
        failed = [c["name"] for c in res if not c["ok"]]
        tests.append({"name": name, "rejected": bool(failed), "failed_checks": failed})
    base = f"results/runs/{run}"
    rec = {"validator": "validate/validate_eval.py",
           "inputs": {f"{base}/progress.jsonl": sha(f"{base}/progress.jsonl"),
                      f"{base}/summary.json": sha(f"{base}/summary.json"), DATA: sha(DATA)},
           "passed": all(c["ok"] for c in checks) and all(t["rejected"] for t in tests),
           "checks": checks, "corruption_tests": tests, "recomputed": recomputed,
           "not_checked": "W values were not recomputed from the intervals: that needs the worst-case oracle, "
                          "which this validator does not reimplement (time box)."}
    with open(os.path.join(PKG, f"results/{run}-validation.json"), "w") as f:
        json.dump(rec, f, indent=2)
    print(json.dumps({"passed": rec["passed"], "failed": [c["name"] for c in checks if not c["ok"]],
                      "corruptions_rejected": f"{sum(t['rejected'] for t in tests)} of {len(tests)}",
                      "recomputed": recomputed}, indent=2))


if __name__ == "__main__":
    main(*sys.argv[1:])
