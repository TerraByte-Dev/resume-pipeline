---
name: tailor
description: Build a tailored resume and cover letter for one shortlisted job as a packet in 03-Building, check it, and render PDFs. Use when the user picks a job from the queue, or says "tailor", "build my resume for", "make a resume for this".
---

> Paths below are from the repo root. `rp` means `python 04-Utilities/scripts/rp.py`
> (`python3` on macOS/Linux).

## Inputs
- A normalized posting in `02-Planning+Brainstorming/INBOX/1-normalized/` (run `intake` first
  if there isn't one).
- The pool: `rp pool` (add `--tag <x>` to narrow it). Read the project docs behind the bullets
  you're considering, not just the bullet text.
- `PROFILE.md` hard constraints and `01-Project_Index/CREDENTIALS.md`.

## Steps
1. **Open a packet.** `rp new "<Company>" "<Role>" [--base <line>]` (use the closest base line in
   `05-Resume_Library/base/` if one exists). Copy the normalized posting into the packet as
   `posting.md`. Make sure its `keywords:` are filled.
2. **Plan in one breath.** From the posting's must-haves, pick the 4-8 bullets that prove them
   best. Note the honest gaps: a must-have with no bullet behind it is a gap, not a rewrite.
3. **Fill `resume.yml`.** Headline mirrors their title if that's honest. Summary in 2-3
   sentences from what the chosen bullets prove. Skills rows ordered by what they scan for.
   Bullets by id, strongest first. Reword a bullet only to use the posting's vocabulary for the
   same fact, with `from: <id>`. Never add a number, a tool, a client or a scale the source
   doesn't have.
4. **Fill `cover.yml`.** Four paragraphs (the comments in the file explain each). Address a
   real person only if their name is findable; otherwise the team.
5. **Build.** `rp build 03-Building/<packet>`. Read `out/check.md`.
   - FAIL: fix the cause (wrong id, invented number, uncredentialed cert, over the page
     budget). Cut words before you cut bullets. Never edit the checker to pass.
   - Missing must-have keywords: add only where a pool bullet genuinely backs the term.
6. **Look at it.** Open the PDF (render a page to an image if you can see images). Check the
   top third: name, headline and the first three bullets are what a recruiter reads.
7. **Report** to the user: the PDF paths, the keyword coverage line, the gaps you left out on
   purpose, and the 2-3 answers they'll likely need for the application form (from
   `05-Resume_Library/00-APPLY-CHEATSHEET.md`). Update the job's row in
   `02-Planning+Brainstorming/INBOX/_QUEUE.md` to `planning`.

## After they send it
`rp send 03-Building/<packet>` moves it to `05-Resume_Library/sent/`; set the queue row to
`applied` with the date.

## If a bullet you need doesn't exist
Stop and ask. If the user did the thing, add it upstream first (the role in `PROFILE.md`, or the
project doc in `01-Project_Index/`), then use it here. The pool grows; packets only select.
