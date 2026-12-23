# INTERVIEW — the onboarding script

> **Agent-facing.** The script that turns an empty kit into a working resume pipeline. Its
> questions are written to be read aloud to you, the kit's owner, so second person inside a
> question means you. Seven phases, in order: same questions, same files, same finish line.

## How to run this

Open with roughly this, then start Phase 1:

> "I'll set this up by asking you about seven things — around 20 to 40 minutes total, and
> Phase 4 is most of it. You can stop after any phase and pick up later by saying *continue
> my setup*. Anything you don't know or don't want to answer, say **skip**."

Rules that do not bend:

- **One phase at a time.** Never dump all seven phases, or all of one phase's questions, into
  one message. Batch 3–6 related questions, wait, then move on.
- **Conversational, not a form.** Follow interesting answers, ask the obvious follow-up, and
  ask these as a person would — the numbering is structure, not a script.
- **"skip" and "I don't know" are always valid.** Write `TODO` in the file and move on.
- **Never invent an answer** — not a date, a metric, a repo URL, a job title, or a credential.
  If it wasn't said, it isn't written. Blank beats plausible.
- **Write to disk at the end of every phase**, before the next question, and **read back what
  landed** in a line or two. A dropped session resumes from files, never from chat history.

## Phase 1 — Identity & contact
*Writes: the yaml block in `../PROFILE.md`. ~3 min.*

Ask in one message:
1. Full name, exactly as you want it printed at the top of a resume.
2. Email and phone for the header.
3. City or metro, and whether you're after remote, hybrid, or onsite.
4. LinkedIn, GitHub or GitLab, personal site — whichever exist.

Fill the matching tokens in `../PROFILE.md` with full links. A link they don't have becomes `""`;
nothing prints for it. Leave `setup_complete: false` for now.

## Phase 2 — Position & targets
*Writes: `../PROFILE.md` → Positioning, Target roles, Hard constraints. ~5 min.*

Ask:
1. What kind of work do you want next — describe the job, not the title.
2. Where do you sit: junior, mid, senior, lead, founder, career-changer?
3. Name three to five target role archetypes you'd actually apply to.
4. For each — who is it aimed at, and anything worth noting about it later?
5. What do you want to be known for, and anything you're deliberately moving away from?
6. Anything that makes a job an automatic no, however good the posting sounds?
7. Paste something you wrote, a paragraph or two: an email, a message, a post. Cover letters
   will copy how you sound.

Say this plainly before #3 is answered: **each archetype becomes a base resume line** — its
own folder in `../05-Resume_Library/base/` holding a `resume.yml`, maintained from then on. The library
ships empty; every line in it is one built here. Three to five is a library; fifteen is a
chore that gets abandoned, so if more than five come back, help cut the list. Answers to #4
fill the *Who it's for* and *Notes* columns of the target-roles table, which carries five
slots — delete rows that stay empty, add one if needed. #6 fills **Other dealbreakers** under
Hard constraints; "nothing I can think of" is a real answer, written as `none`. #7 goes under
**Voice**, word for word.

## Phase 3 — Work history
*Writes: `../PROFILE.md` → the `roles:` list in its yaml block. ~6 min.*

One role at a time, most recent first: employer, title, location, start and end dates, what
was owned, and any number that can be defended under questioning. Write each as one entry in
the `roles:` list of `../PROFILE.md`'s yaml block, in the shape the file shows: a short `id`,
`employer`, `title`, `location`, `start`/`end` as `YYYY-MM` (or `present`), a one-sentence
`scope`, `tech:` if they used tools a posting might name, then `bullets:`. If the company's title
was odd ("Ninja II"), ask what an outsider would call it and put that in `titles:`. Each bullet gets a stable `id` (`<role-id>-<word>`), a few `tags`
and the `text` itself, written with the bullet formula from `../03-Building/CONTEXT.md`. Those
bullets are part of **the pool** every resume is assembled from, so write them well once.

Probe for **outcomes, not duties**:
- "What changed because you were there that wouldn't have changed otherwise?"
- "What was broken when you arrived, and what did it look like when you left?"

On numbers, hold the line: **if the number isn't certain, leave it out entirely.** "Cut
onboarding from days to hours" beats a rounded-up "87%" nobody can source. Never round a
number up on their behalf. Unpaid work, freelance, military service, and self-employment are
all roles — record them the same way.

Then ask about anything else that belongs on some resumes: languages, volunteering, awards,
publications, memberships. Those go in the yaml block's `extras:`.

## Phase 4 — The inventory
*Writes: `../01-Project_Index/` project docs + `PROJECTS.md` rows. ~15 min — the big one.*

**Not everyone has projects.** For a nurse, a chef or a store manager, the work is the job. Then
spend this phase going deeper on each role from Phase 3 (what did you fix, start, train, run?),
add the answers as role bullets, and leave `01` with just skills and credentials.

Frame it: "Now the part that makes this whole thing work. I want everything you've built —
shipped, abandoned, client work, side projects, coursework, things that never launched."

**Offer four ways to source it so you aren't typing from memory.** Ask which one to use:
- **(a) Read the repos.** Take a GitHub or GitLab handle and pull the repo list — names,
  descriptions, languages, last push, public or private.
- **(b) Sweep a folder.** Take a directory where projects live on disk and walk it, following
  `../.agents/skills/scan-projects/SKILL.md`.
- **(c) Back-fill from an old resume.** It gets pasted in; mine every project mentioned.
- **(d) Recall, one prompt at a time.** Having nothing written down is normal, not a failure.
  Ask one at a time, writing a stub after each answer: every role from Phase 3 — what did you
  build or fix there? · anything you automated for yourself · school, bootcamp, or coursework
  projects · something you set up for a friend, a club, or a family business · a thing you
  built and abandoned · a tool you configured that other people then used.

Any combination works, and **if none of (a)–(c) apply, run (d)** — never end Phase 4 with an
empty pool. Whatever the source, **confirm each item before writing it**.

Capture per project: name, one sentence on what it is, the stack, public / private / client,
links (repo, live), the one-line `impact:` seed, and one to three `bullets:` (each with an
`id`, `tags` and `text`, same shape as the role bullets). Then
write one file per project from `../01-Project_Index/_template.md` — `PresentableProjects/`
when it has a real `impact:` line and a story worth telling, `rawdump/` when it's thin.

Say it out loud: **rawdump is not failure** — it's the holding pen, and a filled `impact:`
graduates a stub whenever you're ready. Three or four honest stubs there is already a working
inventory. Index every file in `PROJECTS.md` as you go.

## Phase 5 — Skills & credentials
*Writes: `../01-Project_Index/SKILLS.md`, `../01-Project_Index/CREDENTIALS.md`. ~5 min.*

**Never ask for a cold list of skills.** Derive `SKILLS.md` from the jobs and projects just
captured: sort every stack, tool, language, platform, and domain that appeared into the wiki's
domain sections, attaching the projects that prove each. Then ask "What did I get wrong?" and
"What do you know well that nothing here proves?" — record those too. The check only lets a resume
list skills that are in this file, so spell them the way you want them printed.

Then fill `CREDENTIALS.md` in four buckets:
- **Held** — certification or license, issuer, date earned, expiry if any.
- **In progress** — exam booked or actively studying.
- **Planned but NOT held** — wanted, not yet earned.
- **Education** — degree or coursework, institution, year, or "none" if that's the truth.

State the rule directly: **anything not in `CREDENTIALS.md` never appears on a resume, and
anything in the planned bucket is always written as planned.** A resume that lists a
certification you don't hold, or client work you never did, is rarely a lie anyone set out to
tell. It comes from an old draft nobody re-checked, or from a model smoothing over a gap it
didn't know was a gap. That is what this file exists to catch.

## Phase 6 — First resume
*Writes: `../05-Resume_Library/base/<role>/`. ~5 min.*

The library ships with no resume lines in it. This phase builds the first one.

1. Pick the strongest archetype from Phase 2 — the one with the most evidence behind it in
   `01`, not the one that sounds best. Say which one, and why.
2. Run `python 04-Utilities/scripts/rp.py pool` and read every bullet you now have.
3. Copy `../05-Resume_Library/templates/packet/` to `../05-Resume_Library/base/<role-slug>/`,
   delete `cover.yml` (a base line has no letter), and fill `resume.yml`: headline, summary,
   skills rows, then pick and order bullets **by id**. You choose; you don't retype. A thin
   section is a signal — say so, don't pad it.
4. Build it: `python 04-Utilities/scripts/rp.py build 05-Resume_Library/base/<role-slug>`.
   Read `out/check.md`. A FAIL means a line doesn't trace back: fix the pool or cut the line,
   never loosen the check.

If `rp.py` says Typst is missing, run `pip install -r requirements.txt` from the repo root
and build again. That one line is the whole install.

## Phase 7 — Logistics
*Writes: `../PROFILE.md` + `../05-Resume_Library/00-APPLY-CHEATSHEET.md`. ~4 min.*

The knockout questions every application form asks. Batch them:
1. Work authorization — authorized to work where you're applying?
2. Will you need visa sponsorship, now or in the future?
3. Relocation — open to it, and where?
4. Earliest start date, and notice period at your current role.
5. Comp: your walk-away floor, and the range you'd say publicly.
6. Education line, exactly as you want it typed into a form.
7. Total years of professional experience, what you'd call your specialty, and years in it.
8. Your default answer to "how did you hear about us?"
9. EEO / demographic questions — answer them, or decline to self-identify?

Carry the comp rule into the cheat-sheet: **the floor is the walk-away number and never goes
on a form**; the public ask is separate and higher. Mark anything uncertain `⚠️ CONFIRM` —
especially authorization and sponsorship, where a wrong answer is a rejection nobody sees.

Then sweep both files for surviving `{{` tokens: derive `CURRENT_TITLE` from the newest
work-history role, `PINNED_REPOS` and `FLAGSHIP_PROJECT_URL` from the strongest docs in `01`,
and write `TODO` into anything still genuinely unknown. No `{{` token survives this phase.

## Close

1. Flip `setup_complete: true` in `../PROFILE.md`.
2. Run `SETUP-CHECKLIST.md` and report honestly — every MUST that passes, every one that
   doesn't, every `TODO` still sitting in a file.
3. Name the two ways to start: drop a job posting into
   `../02-Planning+Brainstorming/INBOX/0-raw/`, or say `inbox:` in chat and paste it in.

Then stop. Setup does not run again.

## Resuming

When you're asked to continue the setup, don't ask where it left off — read it:

| Signal | Means |
|---|---|
| `../PROFILE.md` still has `{{` tokens in its yaml block | Phase 1 unfinished |
| Positioning / Target roles empty | Phase 2 |
| `roles:` in `PROFILE.md` empty | Phase 3 |
| `PresentableProjects/` and `rawdump/` hold no project docs, and the roles are thin | Phase 4 |
| `SKILLS.md` or `CREDENTIALS.md` unfilled | Phase 5 |
| Nothing in `../05-Resume_Library/base/` | Phase 6 |
| `00-APPLY-CHEATSHEET.md` still tokenized | Phase 7 |
| `setup_complete: false` but all the above are filled | Run the close |

Resume at the earliest unfinished phase, say which one, and don't re-ask anything on disk.
