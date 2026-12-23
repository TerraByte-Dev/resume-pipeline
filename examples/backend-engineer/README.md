# Example: one person, two jobs

A fictional backend engineer. Every employer, number and link here is invented.

Same person, same records, two postings. Open the two PDFs side by side: different headline,
summary, bullets, section order and letter, and every line still traces to `PROFILE.md` or
`01-Project_Index/`.

| Packet | What it leads with |
|---|---|
| `03-Building/2026-12-18-acme-robotics-backend-engineer/` | Event pipelines, Postgres, on-call |
| `03-Building/2026-12-19-globex-internal-tools-engineer/` | Clinic tools, sitting with users, access control |

From the repo root:

```bash
python 04-Utilities/scripts/rp.py match examples/backend-engineer/03-Building/2026-12-19-globex-internal-tools-engineer
python 04-Utilities/scripts/rp.py build examples/backend-engineer/03-Building/2026-12-19-globex-internal-tools-engineer
```

Each packet's `out/check.md` is the report the tool writes: what the posting asked for, which
line proves it, and every reworded line next to its original.
