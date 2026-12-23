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
1. **Open:** `python 04-Utilities/scripts/rp.py new "<Company>" "<Role>" --posting <file> [--base <line>]`.
2. **Match:** `rp.py match <packet>` ranks your bullets for this posting and lists the gaps.
3. **Fill** `resume.yml` and `cover.yml`.
4. **Build:** `rp.py build <packet>`. It checks first and renders only if nothing fails.
5. **Fix** what `out/check.md` lists by changing the packet, or the records if the fact is real and
   simply missing. Never by loosening the check.
6. **Read** the reworded pairs in `out/check.md`, then the PDF.
7. **Send** it yourself, then `rp.py send <packet>` files it in `05-Resume_Library/sent/`.

The `tailor` skill (`../.agents/skills/tailor/SKILL.md`) runs this for an agent.

## What the check catches
| Stops the build | Example |
|---|---|
| A bullet that isn't in your records, or sits under the wrong job | |
| A number the source doesn't have, or has with another unit | "11 to 2" for "11 to 3"; "240x" for "240 ms"; "tripled" |
| A tool, company or place the source doesn't name | "Kubernetes" in a bullet that never used it |
| A skill that isn't in `SKILLS.md` | |
| A certification that isn't **Held**, has expired, or says more than the ledger | |
| A job title, degree or rank you haven't recorded | "Director" when no title says so |
| A blank left unfilled, or more pages than `max_pages` | |
| A PDF whose text doesn't read back complete and in order | |

| Asks you to look | |
|---|---|
| A reworded bullet using the posting's words where the record doesn't | "observability" for alert rules |
| A bigger verb: led, owned, managed, architected | |
| Years of experience, counted from your job dates | "7 years of experience" |
| A must-have with no bullet behind it, or missing from the page | |
| Stock phrases, a letter that would fit any company, a half-empty page | |

**What it can't catch:** an exaggeration built from ordinary words. "Helped with" becoming "was
central to" has no new number and no new name. So the report prints every reworded line under its
original. Read them. You're the one who gets asked about it.

If the check stops something that's true, the fix is upstream: add the fact to the bullet, or add
the word to the bullet's `also:` list. An honest alternative job title goes in the role's `titles:`.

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
- Floor plan → `../AGENTS.md` · Prior room → `../02-Planning+Brainstorming/CONTEXT.md`
- The pool → `../01-Project_Index/CONTEXT.md` · Credentials → `../01-Project_Index/CREDENTIALS.md`
- Output store → `../05-Resume_Library/CONTEXT.md`
