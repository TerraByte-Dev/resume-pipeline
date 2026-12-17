# scripts

| Script | What it does |
|---|---|
| `rp.py` | The pipeline's one tool: `new`, `pool`, `check`, `build`, `send`. Run `python 04-Utilities/scripts/rp.py --help`. |

Needs `pip install -r requirements.txt` (PyYAML and the `typst` package, which bundles the
compiler). A standalone `typst` CLI on PATH is used instead when present. Paths resolve from the
script, so it runs from any folder.

Add a helper here the second time you write the same throwaway script.
