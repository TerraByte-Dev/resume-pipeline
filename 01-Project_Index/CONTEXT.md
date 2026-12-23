# 01 — Project Index  ·  CONTEXT

> **Source of truth.** The inventory of every real thing you have built. Nothing here is a
> resume — this is the raw material every resume is drawn *from*. If an achievement is not
> recorded in this room, it does not get written anywhere downstream.

## Identity
The vault. You come here to record, look up, and maintain the canonical list of your projects,
your skills, and the one-line impact seeds that later become resume bullets. Every claim made in
`02-Planning+Brainstorming/`, `03-Building/`, and `05-Resume_Library/` must trace back to a doc in
this room. Keep it honest and current — the whole pipeline inherits its accuracy from here.

## Inputs
- A project you finished, shipped, or meaningfully advanced.
- A new language, framework, tool, or domain you exercised on real work.
- A certification or degree that changed state (earned, started, dropped, expired).
- A request to "find what I've done with X" before planning a resume.

## Process
1. **Add a project** — copy `_template.md` into `PresentableProjects/` (resume-grade) or
   `rawdump/` (inventoried, not yet story-ready). Name the file for the slug: `my-project.md`.
2. **Fill the frontmatter** — `name, slug, status, category, role, tech, started/ended, repo,
   live, private, client, tags`. Fill **`impact:` first.** That one sentence is the resume-bullet
   seed. Then write one to three **`bullets:`**, each with a unique `id`, a few `tags`, and the
   `text`. Those bullets, together with the role bullets in `../PROFILE.md`, are **the pool**:
   every resume is a selection from it, by id. `python 04-Utilities/scripts/rp.py pool` lists it.
3. **Index it** in `PROJECTS.md` under the right section, with tags, a one-line description,
   and links.
4. **Update `SKILLS.md`** if the project introduced something the wiki does not already list.
5. **Update `CREDENTIALS.md`** whenever a certification or degree changes state.
6. **Graduate** `rawdump/` → `PresentableProjects/` once the project meets the criteria below.

## Graduation (rawdump → PresentableProjects)
Moving a file between these folders is a real transition, not tidying. A project graduates when
all four are true:
- `impact:` is filled with a crisp, true, one-line outcome — not a description of the code.
- The body answers what it is, why it exists, and how it works.
- `tech:` is complete enough to feed `SKILLS.md`.
- You would be comfortable being asked about it for twenty minutes in an interview.

On graduation: move the file, set `status: presentable`, and move its entry in `PROJECTS.md`
from `## Rawdump` to `## Presentable`.

## Tools in this room
| File / folder | What it is |
|---|---|
| `PROJECTS.md` | Master index — every project with its tags, links, and one-line description |
| `SKILLS.md` | Skills and tech wiki by domain, with the per-project evidence behind each skill |
| `CREDENTIALS.md` | The honest ledger — what you hold, what is in progress, what you do not hold |
| `_template.md` | New-project template (YAML frontmatter + body sections) — copy this |
| `PresentableProjects/` | Resume-grade, story-ready project docs |
| `rawdump/` | Inventoried but not yet story-ready — a holding pen, not a verdict |

## Outputs / Handoff
- A trustworthy, queryable inventory of your work.
- **Feeds → `02-Planning+Brainstorming/`** — planning pulls candidate projects and skills from here.
- **Feeds → `03-Building/`** — packets pick bullets from the pool by id; a reworded bullet still
  names the id it came from, and may not add a number the original doesn't have.

## Conventions
- One Markdown file per project. Filename = slug.
- `impact:` and `bullets:` are the fields that matter. Keep them crisp, true, and resume-ready.
- Bullet ids are forever. Rename one and every packet that used it fails its check, on purpose.
- Do not store repos here — stack, links, methods, and real-world outcome only.
- Stubs (empty `impact:` or `tech:`) stay in `rawdump/` until they earn graduation.
- If a client's name cannot appear on a public resume, give them a stable codename and use it
  everywhere downstream. See the note at the top of `_template.md`.
- Nothing gets added here that you did not do. Research informs positioning; it never invents facts.

## Links
- Floor plan → `../AGENTS.md`
- Setup interview → `../00-Setup/INTERVIEW.md`
- Next room → `../02-Planning+Brainstorming/CONTEXT.md`
- Output store → `../05-Resume_Library/CONTEXT.md`
