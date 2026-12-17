# Example workspace: Jane Rivera

Jane is fictional. Every name, number and link here is invented so you can see the whole
pipeline run without anyone's real resume in the repo.

It is a cut-down copy of the kit after setup: a filled `PROFILE.md`, three project docs,
a credentials ledger, and one finished packet for a made-up posting.

Build it yourself from the repo root:

```bash
python 04-Utilities/scripts/rp.py pool --ws examples/jane-rivera
python 04-Utilities/scripts/rp.py build examples/jane-rivera/03-Building/2026-12-18-acme-robotics-backend-engineer
```

The output lands in that packet's `out/` folder: the resume and cover letter PDFs, a
plain-text copy for paste-in fields, and `check.md`, the honesty and keyword report.
