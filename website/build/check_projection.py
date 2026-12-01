"""Compare every field in dist/data.json back to claims.json and results/. Exit 1 on any difference."""
import json
import os
import sys

PKG = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DIST = os.path.join(os.path.dirname(__file__), "..", "dist", "data.json")


def main():
    data = json.load(open(DIST))
    claims = {c["id"]: c for c in json.load(open(os.path.join(PKG, "claims.json")))["claims"]}
    problems = []
    for c in data["claims"]:
        src = claims.get(c["id"])
        if not src:
            problems.append(f"claim {c['id']} not in claims.json")
        elif src["text"] != c["text"] or src["display_values"] != c["display_values"]:
            problems.append(f"claim {c['id']} differs from claims.json")
    rows = [json.loads(line) for line in open(os.path.join(PKG, "results", "runs", "eval-1", "progress.jsonl")) if line.strip()]
    if len(data["sets"]) != len(rows):
        problems.append(f"{len(data['sets'])} sets projected, {len(rows)} in progress.jsonl")
    for shown, r in zip(data["sets"], rows):
        for key, src in (("swiss", "swiss"), ("flat", "flat"), ("merit", "merit"), ("gain", "gain")):
            if abs(shown[key] - r[src]) > 5e-5:
                problems.append(f"set {shown['id']} {key} {shown[key]} vs {r[src]}")
        if abs(shown["retained"] - r["retained"]) > 5e-4 or shown["density"] != round(r["density"], 2) or shown["draw"] != r["iter"]:
            problems.append(f"set {shown['id']} retained, density or draw differs")
    summary = json.load(open(os.path.join(PKG, "results", "runs", "eval-1", "summary.json")))["summary"]
    if data["summary"]["n_sets"] != summary["n_sets"] or abs(data["summary"]["retained_mean"] - summary["retained_mean"]) > 5e-4 \
            or any(abs(a - b) > 5e-4 for a, b in zip(data["summary"]["ci95"], summary["ci95"])):
        problems.append("summary differs from eval-1 summary.json")
    for p in problems:
        print("FAIL", p)
    print("projection check", "FAIL" if problems else "PASS")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
