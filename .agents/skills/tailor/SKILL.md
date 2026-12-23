---
name: tailor
description: Build a tailored resume and cover letter for one shortlisted job as a packet in 03-Building, check it, and render PDFs. Use when the user picks a job from the queue, or says "tailor", "build my resume for", "make a resume for this".
---

> Paths are from the repo root. `rp` means `python 04-Utilities/scripts/rp.py` (`python3` on
> macOS/Linux).

The test for all of this: swap in another company's name. If the page still works, it isn't
tailored yet.

## 1. Open a packet
`rp new "<Company>" "<Role>" --posting <the normalized doc from INBOX/1-normalized> [--base <line>]`.
Check that `posting.md` has `keywords:` (the posting's exact words) and the raw text at the bottom.

## 2. Find out what they actually need
- Read the raw posting twice. Which requirement did they write most carefully? What is going
  wrong there that made them open this job? Write your answer under **Angle** in `posting.md`.
- If you can search the web, spend a few minutes on the company: what they make, what changed
  this year, how they describe the work. Record what you'll use in `research:` with its link. If
  you can't search, skip this and don't guess.

## 3. Choose the evidence
- `rp match <packet>` ranks the person's bullets against the posting and lists the gaps. It only
  counts words, so read the bullets and the project docs behind them, then decide.
- Pick 4 to 8. Leave out good bullets that answer some other job.
- If a must-have has no bullet, ask once: "They want X. Have you done it?" A yes gets recorded
  upstream (a new bullet, or `also:` on an old one). A no is a gap.

## 4. Write `resume.yml`
- **Headline:** their title if the person can honestly wear it, plus the two things they'd hire for.
- **Summary:** 2 or 3 sentences only this posting would get.
- **Bullets:** strongest first. Reword with `from:` where the posting has its own name for the same
  thing. Lead with the part they care about.
- **Skills:** the row they scan for first goes first. Cut rows that don't help here.
- **Order:** `order:` moves a section up when it's the best proof (education for a new graduate,
  projects for a career changer).

## 5. Write `cover.yml`
The comments in the file say what each paragraph does. Match the **Voice** sample in `PROFILE.md`:
sentence length, plainness, humor. If there's a gap they'll notice, say it and say what covers it.
Address a real person only if you found their name.

## 6. Build and fix
`rp build <packet>`, then read `out/check.md`.
- **Fix these:** correct the line, or record the missing fact upstream if the person confirms it.
- **Look at these:** decide each one. Don't just leave them.
- **Reworded lines:** compare each pair. Would the person say the second one out loud in an
  interview? If not, pull it back.
- Over a page: cut the weakest bullet, not the type size.

Then look at the PDF if you can see images. The top third is what gets read.

## 7. Report
Give the person: the two PDF paths, what you led with and why, the gaps you left out, any
reworded line you want them to confirm, and the link to apply. Point to
`05-Resume_Library/00-APPLY-CHEATSHEET.md` for the form questions. Set the job's row in `_QUEUE.md` to
`planning`.

After they send it: `rp send <packet>`, and set the row to `applied` with the date.
