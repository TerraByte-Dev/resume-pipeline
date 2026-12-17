# Resume Pipeline

**READ [`CLAUDE.md`](./CLAUDE.md)** — it is the canon for this workspace: what it is, the floor
plan / routing table, the pipeline hand-offs, and the hard rules.

Playbooks live in `.claude/skills/<name>/SKILL.md` (setup, apply, intake, tailor, scout,
scan-projects). Claude Code loads them as slash commands; any other agent can read and follow
them directly. The build tool is `python 04-Utilities/scripts/rp.py`.

If you are a human who just opened this folder, read [`START-HERE.md`](./START-HERE.md) instead.

This `AGENTS.md` exists only so Codex (and any agent that auto-discovers `AGENTS.md`) is routed to
the same place Claude reads. One canonical doc (`CLAUDE.md`), no duplication.
