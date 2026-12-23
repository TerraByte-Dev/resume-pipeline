# 04 — Utilities  ·  CONTEXT

> **Cross-cutting toolbox — not a pipeline stage.** Anything you run from more than one room,
> or run again and again, lives here (scripts) or in `../.agents/skills/` (agent playbooks), so it
> is written once and reused everywhere.

## Tools
| Where | What | Run it when |
|---|---|---|
| `scripts/rp.py` | The one tool: status, packets, matching, checking, PDFs, and briefs for chat-only AIs | Every packet |
| `scripts/refresh_examples.py` | Rebuilds `examples/` and the README pictures | You changed the layout |
| `tests/` | `python -m unittest discover 04-Utilities/tests` | You changed `rp.py` or `claims.py` |
| `../.agents/skills/setup/` | The onboarding interview | Once, at the start |
| `../.agents/skills/apply/` | Job link → intake → tailored, checked PDFs | A posting you want |
| `../.agents/skills/intake/` | Posting → normalized, fit-scored doc + queue row | Postings in `INBOX/0-raw/` |
| `../.agents/skills/tailor/` | Normalized posting → packet → PDFs | You shortlisted one |
| `../.agents/skills/scout/` | Tiered list of job boards and how to sweep them | A search opens |
| `../.agents/skills/scan-projects/` | Repos and folders → project docs and bullets in `01` | The inventory feels behind |

Skills are plain Markdown in `.agents/skills/`, where most agents look. `.claude/skills/` holds
pointers to them for Claude Code. Edit the `.agents` copy; if you change a name or description,
change it in both (a test compares them).

## Conventions
- **Capture on the second occurrence.** The first time is a task, the second is a tool.
- Skills say inputs, steps, and where output lands. Rooms point at skills; skills point at
  scripts.
- Nothing here is canon. Tools *produce* candidates; a person decides what's real, and the
  facts land in `01-Project_Index/` or `PROFILE.md`.

## Links
- Floor plan → `../AGENTS.md` · Source of truth → `../01-Project_Index/CONTEXT.md`
