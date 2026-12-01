import json
from pathlib import Path

from scipy.stats import spearmanr

root = Path(__file__).resolve().parent.parent
rows = json.loads((root / "results/runs/eval-1/summary.json").read_text())["rows"]
tol = 1e-6
r = [x["retained"] for x in rows]
gain = [x["gain"] for x in rows]
zero = [x for x in rows if x["retained"] <= tol]
one = [x for x in rows if x["retained"] >= 1 - tol]
rho, pval = spearmanr([x["density"] for x in rows], r)
out = {
    "source": "results/runs/eval-1/summary.json",
    "n_sets": len(rows),
    "n_R_zero": len(zero),
    "n_R_one": len(one),
    "n_R_between": len(rows) - len(zero) - len(one),
    "mean_gain_R_zero": sum(x["gain"] for x in zero) / len(zero),
    "mean_gain_R_one": sum(x["gain"] for x in one) / len(one),
    "mean_gain_all": sum(gain) / len(gain),
    "gain_weighted_R": sum(x["flat"] - x["swiss"] for x in rows) / sum(gain),
    "spearman_density_R": {"rho": rho, "p": pval},
    "cuts_range": [min(x["merit_info"]["cuts"] for x in rows), max(x["merit_info"]["cuts"] for x in rows)],
    "iterations_range": [min(x["merit_info"]["iterations"] for x in rows), max(x["merit_info"]["iterations"] for x in rows)],
    "note": "exploratory, computed after the sealed run; gain_weighted_R and the R = 0 / R = 1 counts were not in the protocol",
}
(root / "results/secondary.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
