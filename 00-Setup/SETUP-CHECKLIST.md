# SETUP CHECKLIST — the gate

> Run this when `INTERVIEW.md` reaches its close, and any time you suspect the pipeline has
> drifted. Every item is literally checkable — open the file and look.
>
> **MUST** = the pipeline is not trustworthy until this passes. **SHOULD** = a smell; the
> system works, but it's weaker than it should be.

## MUST

- [ ] **`PROFILE.md` has no `{{` tokens left.** Search the file for `{{`. Zero hits. A field
      you skipped reads `TODO`, not a token — a token means the interview never asked.
- [ ] **`PROFILE.md` says `setup_complete: true`.** This is the flag other rooms check before
      they assume identity exists.
- [ ] **`01-Project_Index/CREDENTIALS.md` exists and separates held from planned.** Held
      credentials carry an issuer and a date. Nothing planned is written as if held.
- [ ] **At least one project doc exists in `01-Project_Index/`** — in `PresentableProjects/`
      or `rawdump/` — **with a non-empty `impact:` line and at least one bullet.** One real
      seed is the minimum the resume room can build from.
- [ ] **`rp.py pool` lists your bullets with no errors** (no duplicate ids, every role in
      `PROFILE.md` has at least one bullet).
- [ ] **`PROJECTS.md` indexes every project doc present** in `PresentableProjects/` and `rawdump/`
      (the `README.md` in each folder is not a project doc).
      Count the files, count the rows. They match, and every row's link resolves.
- [ ] **The first base resume builds with a PASS.** `rp.py build 05-Resume_Library/base/<role>`
      ends with `PASS` in `out/check.md`, and you've read the PDF. The checker proves every
      bullet traces back; you still read it to judge whether it's any good.
- [ ] **Every claim in the first resume traces to a declared source.** Walk the resume bullet
      by bullet. Every resume bullet traces to a project doc in `01-Project_Index/` or to a
      role in `PROFILE.md`'s `roles:`. Those two are the only sources. If a line is in
      neither, it doesn't get written. That is the rule the whole pipeline exists to enforce.
- [ ] **The shipped fake seed example is deleted.** No sample project row, no sample project
      file, nothing invented left anywhere in `01-Project_Index/`.

## SHOULD

- [ ] **`SKILLS.md` is non-empty** and its entries point at projects that prove them.
- [ ] **`05-Resume_Library/00-APPLY-CHEATSHEET.md` carries no un-reviewed `⚠️ CONFIRM`.**
      Work authorization and sponsorship especially: a wrong auto-filled answer is a silent
      rejection.
- [ ] **`06-Other/` lists any live links** — hosted sites, demos, published work — that back
      a resume claim. Empty is fine if nothing is hosted; stale links are not.
- [ ] **Comp floor and public ask are recorded separately**, with the floor marked as the
      walk-away number that never goes on a form.

## When a MUST fails

Re-run the one phase that owns it. Do not restart the interview.

| Failing MUST | Re-run |
|---|---|
| `{{` tokens left, or `setup_complete` still false | `INTERVIEW.md` Phase 1, then the close |
| `CREDENTIALS.md` missing, or planned written as held | Phase 5 |
| No project doc, or no `impact:` seed anywhere | Phase 4 |
| `PROJECTS.md` missing a row for a project doc | Phase 4 (indexing step only) |
| A resume claim traceable to neither source | Phase 6 — add the missing doc in `01`, add the role to `PROFILE.md`'s `roles:`, or cut the line. Never invent the doc. |
| Fake seed example still present | The close |

Setup is done when every MUST passes. After that this room is finished: the loop starts at
`../02-Planning+Brainstorming/` when a job appears, or `../01-Project_Index/` when you build
something new.
