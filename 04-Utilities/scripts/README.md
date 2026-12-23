# scripts

| Script | What it does |
|---|---|
| `rp.py` | The pipeline's one tool. `python 04-Utilities/scripts/rp.py --help` lists every command |
| `claims.py` | The word and number comparison behind the check. Used by `rp.py` |
| `refresh_examples.py` | Rebuilds the example packets and the pictures in the README |

Needs `python -m pip install -r requirements.txt` (PyYAML, typst, pypdf). Paths resolve from the
script, so it runs from any folder.
