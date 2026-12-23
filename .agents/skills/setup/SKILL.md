---
name: setup
description: Run the one-time interview that fills PROFILE.md, records the person's projects and bullets, and builds their first resume. Use when PROFILE.md still has {{ tokens, or the user says "set me up", "run my setup" or "start over".
---

> Paths are from the repo root. `rp` means `python 04-Utilities/scripts/rp.py` (`python3` on
> macOS/Linux).

1. Run `rp status`. If setup is done, say so and offer the `apply` skill. Only re-run a phase the
   person asks for.
2. If it reports missing packages, run `python -m pip install -r requirements.txt`. If that fails,
   say so and carry on: only the PDFs need them (PyYAML is needed for everything else).
3. Follow `00-Setup/INTERVIEW.md` phase by phase, writing to disk after each one. If setup was
   interrupted, the "Resuming" table at its end says where to pick up.
4. Finish with `00-Setup/SETUP-CHECKLIST.md` and report every MUST honestly.

`examples/` shows two finished workspaces: a backend engineer, and a restaurant manager with no
projects or GitHub at all.
