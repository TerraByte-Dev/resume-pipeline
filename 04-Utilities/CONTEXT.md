# 04 — Utilities  ·  CONTEXT

> **Cross-cutting toolbox — not a pipeline stage.** Anything you run from more than one room,
> or run again and again, lives here (scripts) or in `../.claude/skills/` (agent playbooks), so it
> is written once and reused everywhere.

## Tools
| Where | What | Run it when |
|---|---|---|
| `scripts/rp.py` | Build tool: opens packets, lists the bullet pool, checks honesty and keywords, renders PDFs | Every packet |
| `../.claude/skills/setup/` | The onboarding interview | Once, at the start |
| `../.claude/skills/apply/` | Job link → intake → tailored, checked PDFs | A posting you want |
| `../.claude/skills/intake/` | Posting → normalized, fit-scored doc + queue row | Postings in `INBOX/0-raw/` |
| `../.claude/skills/tailor/` | Normalized posting → packet → PDFs | You shortlisted one |
| `../.claude/skills/scout/` | Tiered list of job boards and how to sweep them | A search opens |
| `../.claude/skills/scan-projects/` | Repos and folders → project docs and bullets in `01` | The inventory feels behind |

Skills are plain Markdown. Claude Code loads them as slash commands (`/apply`, `/tailor`, …);
any other agent can be told "follow `.claude/skills/<name>/SKILL.md`".

## Conventions
- **Capture on the second occurrence.** The first time is a task, the second is a tool.
- Skills say inputs, steps, and where output lands. Rooms point at skills; skills point at
  scripts.
- Nothing here is canon. Tools *produce* candidates; a person decides what's real, and the
  facts land in `01-Project_Index/` or `PROFILE.md`.

## Links
- Floor plan → `../CLAUDE.md` · Source of truth → `../01-Project_Index/CONTEXT.md`
