# scripts

- baseline.py: Figure 3b Swiss NSF worst-case utilities. `environment/.venv/bin/python scripts/baseline.py results/baseline/<new-name>.json`
- dev_power.py, dev_power2.py: development-slice checks (iter 0 of each density) run before the seal.
- run_protocol.py: the sealed evaluation. `environment/.venv/bin/python scripts/run_protocol.py <run-name>`; refuses to start if the seal is broken or the run name exists.
- execute_eval.py: runs run_protocol.py once under a gzip receipt and writes results/extension-run.json.
- secondary.py: Spearman of the share with density and cutting-plane counts, read from results/runs/eval-1/summary.json.

Run every command from the package folder.
