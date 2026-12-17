---
name: apply
description: One-shot from a job link or pasted posting to a checked, tailored resume and cover letter PDF. Use when the user pastes a job URL or posting and wants to apply, e.g. "/apply <url>", "apply to this", "resume for this job".
---

> Paths below are from the repo root.

1. If `PROFILE.md` still has `{{` tokens, stop and run the `setup` skill instead. A resume
   built on placeholders is worse than none.
2. Run the `intake` skill on the posting (`.claude/skills/intake/SKILL.md`).
3. Tell the user the fit score and any constraint flag (below comp floor, wrong location,
   sponsorship) in one or two lines. If a hard constraint fails, stop there and say so; don't
   build a resume they shouldn't send. Otherwise continue without waiting.
4. Run the `tailor` skill (`.claude/skills/tailor/SKILL.md`) on the normalized doc.
5. End with: the two PDF paths, PASS/FAIL from `out/check.md`, keyword coverage, the gaps you
   left out on purpose, and the application link from the posting.
