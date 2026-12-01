# src

- merit.py: MERIT reimplemented from the pseudocode of arXiv 2506.19083v3 (Algorithms 2, 3 and 4), with the worst-case LP solved by scipy HiGHS. Also the Swiss NSF rule and the worst-case utility used by every script.
- sparse_sets.py: loads the sparse Manski interval sets from private/code/lottery (checked by sha256) and builds the flattened-band control.

Both files are listed in the seal (results/freeze.json). Do not edit them; the sealed runner refuses to start if a hash changes.
