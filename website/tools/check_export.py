"""Check a case note exported from the docket against the bundled data.json and claims.json.

Usage: python3 website/tools/check_export.py <case-note.json>   (run from the package folder)
Exit 0 when every check passes, 1 otherwise.
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.abspath(os.path.join(HERE, "..", ".."))


def bundled_data():
    for rel in ("website/dist/data.json", "website/public/data.json"):
        path = os.path.join(PKG, rel)
        if os.path.exists(path):
            return json.load(open(path))
    raise SystemExit("FAIL no bundled data.json")


def main(path):
    note = json.load(open(path))
    data = bundled_data()
    problems = []
    body = {k: v for k, v in data.items() if k != "data_sha256"}
    digest = hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest()
    if digest != data["data_sha256"]:
        problems.append("bundled data.json does not match its own data_sha256")
    if note.get("schema") != 1 or note.get("kind") != "case-note":
        problems.append("not a schema 1 case note")
    if note.get("data_sha256") != data["data_sha256"]:
        problems.append("data_sha256 differs from the bundled data")
    if note.get("package_version") != data["package_version"]:
        problems.append("package_version differs")
    claim_ids = {c["id"] for c in json.load(open(os.path.join(PKG, "claims.json")))["claims"]}
    if not note.get("claim_ids") or not set(note["claim_ids"]) <= claim_ids:
        problems.append(f"unknown claim ids {note.get('claim_ids')}")
    sets = {s["id"]: s for s in data["sets"]}
    cases = note.get("cases") or []
    if len(cases) != 2:
        problems.append(f"expected 2 cases, found {len(cases)}")
    for case in cases:
        ref = sets.get(case.get("id"))
        if ref is None:
            problems.append(f"case {case.get('id')} is not in the data")
            continue
        for key in ("density", "draw", "swiss", "flat", "merit", "gain", "retained"):
            if case.get(key) != ref[key]:
                problems.append(f"case {ref['id']} {key} {case.get(key)} != {ref[key]}")
        if ref["gain"] > 1e-9:
            share = (ref["flat"] - ref["swiss"]) / (ref["merit"] - ref["swiss"])
            if abs(share - ref["retained"]) > 0.002:
                problems.append(f"case {ref['id']} share {ref['retained']} does not follow from its values ({share:.4f})")
    if len(cases) == 2 and "retained_difference" in note:
        expect = round(cases[0]["retained"] - cases[1]["retained"], 3)
        if abs(note["retained_difference"] - expect) > 5e-4:
            problems.append("retained_difference does not match the two cases")
    for p in problems:
        print("FAIL", p)
    print("export check", "FAIL" if problems else "PASS", f"({len(cases)} cases)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
