# Data and licenses

| Item | Source | License | In the public release |
|---|---|---|---|
| Paper, arXiv 2506.19083v3 | https://arxiv.org/abs/2506.19083v3 | CC BY 4.0 | No. Cited only; numbers quoted with the source. |
| Code and derived interval files, github.com/akgoldberg/lottery at da1b354a2569558a4b3d97d2d22ee727611bc6cf | the authors' repository | No LICENSE file | No. Kept in private/code/lottery; MERIT was reimplemented from the paper's pseudocode. |
| Input file manski_bounds_sparse.csv (sha256 dd675c03faba28d21d8e95c243022a7d06f2a9d1488f8e3843fb2d814b8f87c9) | the repository above, data/SwissNSFData | No license | No. Read from private/ only; no row is copied into a public file. |
| Swiss NSF votes, "Individual votes of two SNSF funding Calls", Zenodo record 4531160 | https://zenodo.org/records/4531160 | CC BY 4.0 | Not downloaded and not used. |
| Our run outputs in results/ and website/public/data.json (per-set worst-case values and shares computed by our code) | this study | MIT, with this package | Yes |
| Our code and text | this study | MIT (LICENSE) | Yes |

Python dependencies (environment/uv.lock): numpy 2.2.6 (BSD 3-Clause), scipy 1.15.3 (BSD 3-Clause), pandas 2.2.3 (BSD 3-Clause), pytest 8.3.5 (MIT). Site build tools: see THIRD_PARTY_NOTICES.md.
