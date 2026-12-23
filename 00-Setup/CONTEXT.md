# 00 — Setup  ·  CONTEXT

> **A one-time bootstrap, not a pipeline stage.** The front desk. You walk through this
> room exactly once — when the kit is fresh and every file still says "fill me in" — and
> then you never come back. `04-Utilities` and `06-Other` sit outside the flow too, for
> different reasons: this one runs *before* the loop starts.

## Identity
The onboarding room. An unopened copy of this kit knows nothing about you: no name, no
projects, no credentials, no resumes. This room is where your agent interviews you and
turns that emptiness into a working system — your identity in `PROFILE.md`, your real work
inventoried in `01-Project_Index/`, an honest credentials ledger, and one compiled resume
you can actually send. Everything downstream assumes this room already ran.

## Inputs
- A freshly copied, unfilled resume-pipeline folder.
- You, for roughly 20–40 minutes, willing to answer questions about work you have done.
- Optional accelerators, if you have them: a GitHub or GitLab account, a folder of projects
  on disk, an old resume you can paste in.

## Process
1. **Open a session at the root of this kit** and tell your agent to run the interview.
2. **The agent works `INTERVIEW.md` in order** — seven phases, one at a time, writing to
   disk at the end of each phase so a dropped session resumes cleanly.
3. **Stop whenever you want.** Say "continue my setup" later and the agent reads the files
   to work out where it left off.
4. **Anything you don't know is `TODO`.** The agent never guesses a date, a metric, a repo
   URL, or a credential on your behalf.
5. **Run `SETUP-CHECKLIST.md`** when the last phase closes. Every MUST has to pass before
   you trust the pipeline with a real application.

## Tools in this room
| File | What it is |
|---|---|
| `INTERVIEW.md` | The deterministic onboarding script the agent runs, phase by phase |
| `SETUP-CHECKLIST.md` | The gate — what has to be true before setup counts as done |

## Outputs / Handoff
The interview writes into other rooms; nothing of value stays here.

- `../PROFILE.md` — identity, positioning, target roles, logistics; `setup_complete: true`
- `../01-Project_Index/` — one doc per project, `PROJECTS.md` indexed, `SKILLS.md` derived,
  `CREDENTIALS.md` honest
- `../05-Resume_Library/base/` — your first base resume (`resume.yml` → PDF), plus a filled
  `00-APPLY-CHEATSHEET.md`

**Then you are done here.** From that point the loop starts in one of two places: a job
appears, so you go to `../02-Planning+Brainstorming/` (drop the posting in `INBOX/0-raw/`);
or you build something new, so you go to `../01-Project_Index/` and record it. Setup is not
part of that loop — if you find yourself back in this room, something in the checklist
failed and you are repairing it, not starting over.

## Conventions
- **This room is disposable.** Once the checklist passes, nothing here needs reading again.
- **The interview never invents facts.** Blank beats plausible. A missing number is a `TODO`;
  a rounded-up number is a lie you will have to defend in an interview.
- **Every phase ends on disk.** No phase is "done" until its file is written.
- **Re-running a single phase is normal.** If work history changed or a credential landed,
  re-run that one phase — do not restart the whole interview.
- Keep the kit's ban intact: nothing goes on a resume that is not first written down in
  `../01-Project_Index/`.

## Links
- Floor plan and hard rules → `../AGENTS.md`
- Human entry point (install notes, first commands) → `../START-HERE.md`
- The script → `INTERVIEW.md` · the gate → `SETUP-CHECKLIST.md`
- Where the interview writes → `../PROFILE.md`, `../01-Project_Index/CONTEXT.md`,
  `../05-Resume_Library/CONTEXT.md`
- Where the loop begins after setup → `../02-Planning+Brainstorming/CONTEXT.md`
