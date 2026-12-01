"""Run the sealed runner once under a receipt and record results/extension-run.json.

Usage: python3 scripts/execute_eval.py <run-name>
"""
import datetime
import json
import os
import sys

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(PKG)), "toolkit"))
from prt import integrity  # noqa: E402

SPARSE = os.path.join(PKG, "private/code/lottery/data/SwissNSFData/manski_bounds_sparse.csv")


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec="seconds")


def main(name):
    py = os.path.join(PKG, "environment", ".venv", "bin", "python")
    cmd = [py, "scripts/run_protocol.py", name]
    receipt_rel = f"results/runs/{name}.receipt.json.gz"
    os.makedirs(os.path.join(PKG, "results", "runs"), exist_ok=True)
    started = now()
    rec = integrity.run_with_receipt(cmd, os.path.join(PKG, receipt_rel), cwd=PKG, timeout=3600,
                                     inputs=[SPARSE])
    finished = now()
    outputs = [receipt_rel]
    for f in ("progress.jsonl", "summary.json"):
        rel = f"results/runs/{name}/{f}"
        if os.path.exists(os.path.join(PKG, rel)):
            outputs.append(rel)
    record = {"ran": True, "command": " ".join(["environment/.venv/bin/python", "scripts/run_protocol.py", name]),
              "started": started, "finished": finished, "exit_code": rec["returncode"],
              "outputs": outputs, "receipts": 1}
    if rec["returncode"] != 0:
        record["failure_kept"] = receipt_rel
    with integrity.open_new(os.path.join(PKG, "results", "extension-run.json")) as f:
        json.dump(record, f, indent=2)
    print(rec["stdout"])
    print(rec["stderr"], file=sys.stderr)
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main(sys.argv[1])
