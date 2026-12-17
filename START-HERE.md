# Start Here

You just got a resume factory. Feed it the things you have actually built, hand it a job link,
and it gives back a tailored resume and cover letter as PDFs in a few minutes. Every line on the
page traces back to something you recorded and approved, and a checker refuses to build
anything that doesn't. Setup is a one-time interview with your agent; after that it's one
command per job.

Want to see the output first? Look at `examples/jane-rivera/` (a fictional person, fully built).

---

## 1. Install (one line)

You need Python 3.9+. Then, from this folder:

```bash
pip install -r requirements.txt
```

That installs PyYAML and Typst, the typesetter that makes the PDFs. There's no LaTeX and no
separate install. (If you already have the `typst` command, the tool uses it.)

Check it works by building the example:

```bash
python 04-Utilities/scripts/rp.py build examples/jane-rivera/03-Building/2026-12-18-acme-robotics-backend-engineer
```

(`python3` on macOS/Linux.) Two PDFs land in that packet's `out/` folder.

## 2. Run setup

Open your coding agent **in this folder** and say:

- **Claude Code:** `/setup`
- **Codex, Cursor, anything else:** *"Read START-HERE.md and follow .claude/skills/setup/SKILL.md."*

The interview takes 20–40 minutes. Have these ready if you have them:

- Your current resume or LinkedIn profile
- Your GitHub / GitLab handle
- A rough list of things you've built: repos, freelance jobs, work projects, school projects,
  the automation you wrote for your last team. Rough is fine.
- Certifications you actually hold, and any you're only planning
- The links you'd send a recruiter

**"I have nothing written down" is a valid answer.** The interview pulls it out of you by asking.

At the end you have `PROFILE.md` filled in, one file per project in `01-Project_Index/` (each with
its resume bullets), and a first base resume built and checked.

## 3. Apply

- **Claude Code:** `/apply https://link-to-the-job`
- **Other agents:** *"Follow .claude/skills/apply/SKILL.md for this posting: <link or pasted text>"*

The agent saves the posting, scores your fit honestly against what you've done, flags anything
below your comp floor or outside your constraints, then builds a packet in `03-Building/`:
`resume.yml` (which of your bullets to use, in what order), `cover.yml`, and the PDFs. You read
them, send them, and run `rp.py send <packet>` to file it.

---

## Why it's built this way

- **The pool.** Every resume bullet you have is written once, with an id, either under a role
  in `PROFILE.md` or in a project doc in `01-Project_Index/`. A tailored resume is a *selection*
  from that pool. Nothing gets retyped from memory, so nothing drifts.
- **The checker.** `rp.py check` fails a build if a bullet isn't in the pool, a reworded bullet
  adds a number its source doesn't have, the summary or letter cites a number that appears
  nowhere, a certification isn't one you hold, or the resume runs past one page. It also tells
  you which of the posting's keywords made it onto the page.
- **Layout is a template.** `05-Resume_Library/templates/resume.typ` is the look. Change it once
  and every resume after that changes with it.
- **Folders are the state.** Anyone (you, or an agent six months from now) can open the folder
  and pick up where things are. `CLAUDE.md` is the full map.
