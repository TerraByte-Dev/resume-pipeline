---
name: setup
description: Run the one-time onboarding interview that fills PROFILE.md, seeds 01-Project_Index with projects and bullets, and builds the first base resume. Use when PROFILE.md still has {{ tokens, or the user says "set me up", "run my setup" or "start over".
---

> Paths below are from the repo root.

1. Read `PROFILE.md`. If `setup_complete: true` and there are no `{{` tokens, setup is done:
   say so and offer the `apply` skill instead. Only re-run a phase the user asks for.
2. Run `pip install -r requirements.txt` (or check it's installed with
   `python 04-Utilities/scripts/rp.py --help`). If it fails, say so plainly and continue:
   everything except the PDF works without it.
3. Follow `00-Setup/INTERVIEW.md` exactly, phase by phase. It is the script; this file only
   starts it. If setup was interrupted, use the "Resuming" table at its end to find the phase.
4. Finish with `00-Setup/SETUP-CHECKLIST.md` and report every MUST honestly.

Point the user at `examples/jane-rivera/` if they want to see what "done" looks like before
they start.
