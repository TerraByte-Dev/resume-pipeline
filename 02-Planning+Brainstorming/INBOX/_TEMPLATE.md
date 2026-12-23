---
company: ""
role: ""
source_board: ""        # which board it came from, e.g. "a company careers page", "an aggregator"
url: ""                 # the apply link; "unknown" if it wasn't captured — never invented
location: ""
work_mode: ""           # remote | hybrid | onsite
comp: ""                # exactly as listed; leave blank if not stated — do not guess
seniority: ""           # e.g. junior | mid | senior | staff | founding
captured:               # YYYY-MM-DD (the date it landed in the inbox)
status: inbox           # inbox | shortlisted | planning | applied | screen | offer | passed
fit_score:              # 1–5 vs 01-Project_Index — real overlap only
key_stack: []           # the tech overlap with SKILLS.md, as a list
keywords:               # exact terms from the raw posting; rp.py check reports coverage
  must: []              # what they wrote as required
  nice: []              # what they wrote as a plus
research: []            # filled in later by the tailor skill: { fact: "...", source: "https://..." }
---

# <role> — <company>

## TL;DR — why it's interesting (or not)
<2–3 lines: the hook, plus the honest read on fit. If it's a pass, say so here and why.>

## Must-have requirements (verbatim)
-

## Nice-to-haves
-

## Responsibilities
-

## Compensation & logistics
- Comp: <as listed, or "not stated">
- Location / work mode:
- Against your floor (see `../../PROFILE.md`): <meets | below floor | wrong location — flag it>
- Other (visa, equity, travel, on-call):

## Fit analysis — vs `01-Project_Index` (evidence only, never invention)
| Their requirement | Your evidence (pool bullet id / `01` doc) | Strength |
|---|---|---|
|  | [link to the project doc in `../../01-Project_Index/`] | strong / partial / none |

> A row with no `01` doc behind it is not a weak match — it's a **gap**. Move it down to
> Gaps and leave the evidence cell empty rather than stretching a project to cover it.

## Gaps / risks / questions
-

## Suggested angle
- Closest base resume in `05-Resume_Library/`:
- Lead projects (from `01-Project_Index/`):
- ATS keywords to surface (pull them from the raw block below):
- What to downplay:

---

## Raw posting (verbatim — do not edit; this is the ATS keyword source)
```
<the original posting, pasted untouched — no cleanup, no summarizing>
```
