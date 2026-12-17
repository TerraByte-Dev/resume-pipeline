# 03 — Building  ·  CONTEXT

> **Stage 3 of 4.** The workshop. One folder per job ("a packet"). You arrive with a
> normalized posting and leave with a checked resume and cover letter PDF.

## Identity
Each packet is a folder named `YYYY-MM-DD-company-role/`. It holds three source files and the
build output. The packet only **selects and orders** facts; it never holds new ones. Facts live
upstream in `../PROFILE.md` (roles) and `../01-Project_Index/` (projects), as bullets with ids.

```
03-Building/2026-12-18-acme-robotics-backend-engineer/
├── posting.md      the normalized posting from 02 (with keywords: must/nice)
├── resume.yml      headline, summary, skills rows, and bullet ids in the order you want
├── cover.yml       four paragraphs (delete the file if they don't want a letter)
└── out/            built: <Name>_<Company>_Resume.pdf, _CoverLetter.pdf, resume.txt, check.md
```

## Process
1. **Open:** `python 04-Utilities/scripts/rp.py new "<Company>" "<Role>" [--base <line>]`.
   It copies `05-Resume_Library/templates/packet/` (or a base line) and fills in the target.
2. **Fill** `resume.yml` and `cover.yml`. See the pool with `rp.py pool [--tag x]`.
3. **Build:** `rp.py build 03-Building/<packet>`. It checks first and renders only on PASS.
4. **Fix** every FAIL in `out/check.md` by changing the packet (or the pool, if the fact is real
   and simply missing), never by loosening the check.
5. **Send** it yourself, then `rp.py send 03-Building/<packet>` to file it in
   `05-Resume_Library/sent/`.

The `tailor` skill (`../.claude/skills/tailor/SKILL.md`) runs all of this for an agent.

## What the check enforces
| Rule | Why |
|---|---|
| Every bullet id exists in the pool | No line without a source |
| A reworded bullet names `from: <id>` and adds no new number | Rewording for their vocabulary is fine; inflating "11 to 3" into "11 to 2" is not |
| Every number in the summary and cover letter exists in the pool | The summary is where invented metrics usually sneak in |
| Every credential is under **Held** in `CREDENTIALS.md` | "In progress" never prints as held |
| No `{{TOKEN}}` survives | A leftover token typesets literally |
| The resume fits its page budget (`max_pages`, default 1) | A padded second page reads worse than a tight first |

It also *reports* posting keyword coverage and any skill you list that `SKILLS.md` doesn't.

## The bullet formula
**What you did · how you did it · what changed.** The middle clause is what stops a bullet
reading generic: it names the mechanism. *Rebuilt carrier ingest as idempotent workers keyed on
a hash of each event, so replays stopped double-counting.* A real specific detail beats an
invented number every time. Put a number in only if you could defend it out loud.

## Conventions
- Packet folder names are written by `rp.py new`; don't hand-type them.
- A tailored packet never overwrites a base line in `05-Resume_Library/base/`.
- The PDF is a build output. Edit the yml and rebuild; never edit a PDF.

## Links
- Floor plan → `../CLAUDE.md` · Prior room → `../02-Planning+Brainstorming/CONTEXT.md`
- The pool → `../01-Project_Index/CONTEXT.md` · Credentials → `../01-Project_Index/CREDENTIALS.md`
- Output store → `../05-Resume_Library/CONTEXT.md`
