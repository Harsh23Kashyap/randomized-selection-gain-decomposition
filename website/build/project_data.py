"""Write public/data.json from validated results only. Fails if a validation did not pass or its input hash changed."""
import hashlib
import json
import os

PKG = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(os.path.dirname(__file__), "..", "public", "data.json")


def sha256(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def project_sets():
    """Per-set worst-case values from the validated eval-1 run, rounded the same way check_projection.py rounds them."""
    rows = [json.loads(line) for line in open(os.path.join(PKG, "results", "runs", "eval-1", "progress.jsonl")) if line.strip()]
    return [{"id": f"d{r['density']:.2f}-{r['iter']}", "density": round(r["density"], 2), "draw": r["iter"],
             "swiss": round(r["swiss"], 4), "flat": round(r["flat"], 4), "merit": round(r["merit"], 4),
             "gain": round(r["gain"], 4), "retained": round(r["retained"], 3) + 0.0} for r in rows]


def main():
    validations = [f for f in os.listdir(os.path.join(PKG, "results")) if f.endswith("-validation.json")]
    assert validations, "no validation results"
    for name in validations:
        rec = json.load(open(os.path.join(PKG, "results", name)))
        assert rec["passed"] is True, f"{name} did not pass"
        for rel, digest in rec["inputs"].items():
            assert sha256(os.path.join(PKG, rel)) == digest, f"{rel} changed after {name}"
    claims = json.load(open(os.path.join(PKG, "claims.json")))["claims"]
    data = {"schema": 1, "package_version": "1.0.0", "claims": [{k: c[k] for k in ("id", "text", "display_values")} for c in claims]}
    data["sets"] = project_sets()
    summary = json.load(open(os.path.join(PKG, "results", "runs", "eval-1", "summary.json")))["summary"]
    data["summary"] = {"n_sets": summary["n_sets"], "retained_mean": round(summary["retained_mean"], 3),
                       "ci95": [round(x, 3) for x in summary["ci95"]]}
    body = json.dumps(data, sort_keys=True)
    data["data_sha256"] = hashlib.sha256(body.encode()).hexdigest()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        json.dump(data, f, indent=1)
    print("wrote", os.path.relpath(OUT, PKG))


if __name__ == "__main__":
    main()
