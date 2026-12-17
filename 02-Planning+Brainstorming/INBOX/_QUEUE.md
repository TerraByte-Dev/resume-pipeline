# 📊 Job Queue — the triage dashboard

> One row per posting that has been normalized into `1-normalized/`. This is where you decide
> what to chase; the job docs are where you find out how. **Work top-down** — the table is
> sorted by fit, then by capture date.

**Fit scale**
`5` = you have built exactly this · `4` = strong overlap · `3` = solid stretch ·
`2` = a reach · `1` = no. Scores come from real evidence in `../../01-Project_Index/` only.

**Resume column**
`CUSTOM` = a tailored packet was built for this one and lives in `../../03-Building/` (or `../../05-Resume_Library/sent/` once sent)
(resume + cover letter). `Generic` = one of your base role resumes, sent as-is.

**Status vocabulary**
`inbox` → `shortlisted` → `planning` → `applied` → `screen` → `offer` | `passed`.
Update the Status cell as things move. When a row closes (`offer` or `passed`), move its
job doc to `2-archived/` and move the row down to the Applied log at the bottom.

**Before scoring anything high, check the constraints.** Your comp floor, location, and work
mode live in `../../PROFILE.md`. A role below the floor or in the wrong location gets flagged
in its Status cell — note it, don't bury it. The answers to the questions the application form
will ask (salary expectation, notice period, work authorization) live in
`../../05-Resume_Library/00-APPLY-CHEATSHEET.md`.

---

## 🎯 Live queue

| # | Company | Role | Mode | Comp | Fit | Resume | Status | Job doc | Apply URL |
|---|---|---|---|---|---|---|---|---|---|

*Empty by design. Rows land here on intake — your agent adds one per posting it normalizes
into `1-normalized/`, and never hand-written by you.*

---

## 📁 Applied — log

Closed and submitted rows move here so the live queue stays short enough to read at a glance.
The job docs themselves go to `2-archived/`.

| # | Company | Role | Applied | Outcome | Job doc |
|---|---|---|---|---|---|
