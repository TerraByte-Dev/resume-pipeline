# 02 — Planning + Brainstorming  ·  CONTEXT

> **Stage 2 of 4.** The strategy room. A job worth chasing appears — this is where you
> research it, decide which of your real work matters most, and produce a short plan the
> build room can execute. Thinking happens here; the resume itself does not.

## Identity
An open workbench, not a filing system. You come here when a specific target exists
(a posting, a company, a role archetype) and you need to answer: *what should this resume
emphasize, and with what evidence?* Pull from the inventory in `01`, research the target,
weight the matches, and hand a clear plan to `03`. Think of it as a room with the right
tools laid out — equipped, but unstructured; work however the target demands.

## Inputs
- A job target: a posting, a company name, or a role archetype to aim at.
- Your project + skills inventory in `01-Project_Index` (`PROJECTS.md`, `SKILLS.md`).
- Optional: the closest existing base resume in `05-Resume_Library` as a starting reference.

## Process
1. **Capture the target.** Note the role, the company, the must-have requirements, and the
   keywords and tech an ATS will scan for.
2. **Research** the company and role — what they value, their stack, the language they use
   about their own work. Enough to position yourself, not a dossier.
3. **Pull & weight.** From `01`, list the candidate projects and skills, then rank them by
   relevance to this target. Decide the 3–6 projects and the skill emphasis to lead with.
4. **Plan.** Write it down, short and decision-oriented.

### What a good plan contains
- **Target summary** — role, company, the two or three things they actually need.
- **Base resume to start from** — which folder in `05-Resume_Library/base/` you are tailoring.
- **3–6 projects to feature** — each with the pool bullet ids that prove it (`rp.py pool`).
- **ATS keywords to surface** — the exact terms the posting uses.
- **What to downplay** — the real work that isn't the story for this one.
- **The honest gaps** — requirements you don't meet, and how you plan to address them.

If the honest read is *this is a reach*, say so in the plan and name the gap there. A gap
written down in `02` is a decision; a gap discovered in `03` becomes an invented bullet.

## Tools in this room
- The inventory in `01-Project_Index` — the only allowed source of achievements.
- Web search — company and role research.
- The base resumes in `05-Resume_Library` — reference for what's already written.
- The shared toolbox in `04-Utilities` — recurring scans and workflows (pull a fresh list of
  your repos or live sites) that tell you what's worth featuring.

## Outputs / Handoff
- A scoped plan. For a posting, the plan *is* the normalized doc's Fit / Gaps / Suggested angle
  sections; for anything else a free-form `.md` is fine.
- **Carry → `03-Building`:** `rp.py new "<Company>" "<Role>" [--base <line>]` with
  `--posting <the normalized doc>` opens a packet. `rp.py match <packet>` then ranks your bullets for it.

## Intake — the `INBOX/`
- **`INBOX/`** is the one structured part of this room: the front door where postings land.
  You drop a raw posting into `INBOX/0-raw/`; your agent normalizes it into
  `INBOX/1-normalized/`, scores its fit against `01`, and tracks it in `INBOX/_QUEUE.md`.
  Read `INBOX/README.md` for the contract. A shortlisted job graduates into a plan here.
- For where to find postings in the first place, see the `scout` skill
  (`../.agents/skills/scout/SKILL.md`). Intake itself is the `intake` skill.

## Conventions
- Achievements come from `01` only — research informs *positioning*, it never invents facts.
- Keep plans short and decision-oriented. This room is for choosing, not for drafting prose.
- Outside `INBOX/`, there is no required layout — it's a scratch and strategy space. Name
  files for the target if you keep them (e.g. `acme-ai-engineer.md`).

## Links
- Floor plan → `../AGENTS.md`
- Source of truth → `../01-Project_Index/CONTEXT.md`
- Intake contract → `INBOX/README.md`
- Next room → `../03-Building/CONTEXT.md`
