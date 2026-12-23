<!--
  NEW PROJECT TEMPLATE — copy this file, do not edit it in place.
  Save it as <slug>.md in PresentableProjects/ (resume-grade) or rawdump/ (not yet story-ready).

  ANONYMIZATION (optional, but decide once and stick to it):
  If a client's real name cannot appear on a public resume — NDA, a quiet contract, a company
  that would rather not be listed — give them a stable codename here and use that codename
  everywhere downstream: PROJECTS.md, planning notes, the resume itself. Pick something plausible
  and boring, not clever ("Northwind", "Meridian Logistics"). Record the real name in the private
  `client:` field below; that field never leaves this room. The codename must stay the same
  forever, or two resumes will describe the same client as two different companies.

  Fill `impact:` FIRST, then turn it into one to three `bullets:`. Everything else is context.
  A doc whose slug is still `project-slug` is ignored by the build tool.
-->
---
name: ""                   # e.g. "Northwind Invoice Sync"
slug: project-slug
status: rawdump            # presentable | rawdump | shipped | active | abandoned
category:                  # ai | client | games | tooling | business | infra | content
role: ""                   # e.g. "Solo dev", "Lead", "Founder + dev", "Contractor for <codename>"
tech: []                   # e.g. [TypeScript, Postgres]
started:                   # e.g. 2025-01
ended:                     # blank if ongoing
repo: https://github.com/your-username/project-slug
live:                      # public URL, or blank
private: false             # true if the repo or the work cannot be shown
client: ""                 # real client name (stays in this room), or blank
tags: []                   # e.g. [invoicing, automation]
impact: ""                 # TODO: 1-line resume bullet seed — fill this first
bullets:                   # resume-ready lines; they join "the pool" (rp.py pool)
  - id: project-slug-core  # stable, unique across the whole workspace
    tags: []               # e.g. [backend, ai] - what kind of job this bullet sells to
    also: []               # posting words you've confirmed are true of this work too
    text: ""               # **What you built** how it works; what changed. No number you can't defend.
---

## What it is

One or two sentences. What a stranger would need to understand the thing exists and what it does.

## Why I built it

The problem, the person who had it, and what was wrong before. This is where a bullet gets its
"so what" — a resume line without this reads as a feature list.

## How it works

- The architecture in the fewest points that make it clear.
- Name real decisions, not just components. Why this stack, why this shape.

## Highlights

- The parts worth being asked about in an interview.
- Anything measurable: time saved, load handled, error rate, users, cost. Numbers you can defend.

## Status & next

Where it stands now, and what you would do next if you picked it back up. Be honest about
abandoned work — abandoned projects still carry real skills, and saying so is more credible than
implying everything shipped.

## Links

- Repo:
- Live:
- Notes:
