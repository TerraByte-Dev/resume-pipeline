---
name: apply
description: One-shot from a job link or pasted posting to a checked, tailored resume and cover letter PDF. Use when the user pastes a job URL or posting and wants to apply, e.g. "/apply <url>", "apply to this", "resume for this job".
---

> Paths are from the repo root.

1. Run `rp.py status`. If setup isn't done, stop and run the `setup` skill instead. A resume built
   on blanks is worse than none.
2. Follow `.agents/skills/intake/SKILL.md` for the posting.
3. Tell the person the fit score and anything that breaks their limits (pay, place, sponsorship) in
   a line or two. If a hard limit fails, stop there and say so. Otherwise carry on without waiting.
4. Follow `.agents/skills/tailor/SKILL.md` on the normalized posting.
