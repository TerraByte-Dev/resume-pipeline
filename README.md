# resume-pipeline

**A folder your coding agent runs to tailor your resume to every job, without making anything up.**

You write down what you've actually done, once. For each job, the agent picks the bullets that
prove what *that* posting asks for, writes a cover letter, and builds both as PDFs. A checker
refuses to build if a line doesn't trace back to your records, a number got inflated, or a
certification you don't hold sneaks in.

Works with Claude Code (as slash commands), Codex, Cursor, or any agent that can read files.

<p align="center">
  <img src="docs/assets/example-resume.png" width="49%" alt="Example tailored resume for a fictional candidate">
  <img src="docs/assets/example-cover.png" width="49%" alt="Matching cover letter">
</p>
<p align="center"><sub>Built from <code>examples/jane-rivera/</code>. Jane is fictional.</sub></p>

## Quick start

```bash
git clone https://github.com/TerraByte-Dev/resume-pipeline my-resumes
cd my-resumes
pip install -r requirements.txt          # PyYAML + Typst. No LaTeX.

# see it work on the fictional example
python 04-Utilities/scripts/rp.py build examples/jane-rivera/03-Building/2026-12-18-acme-robotics-backend-engineer
```

Then open your agent in the folder:

| | Claude Code | Any other agent |
|---|---|---|
| One-time setup interview (20–40 min) | `/setup` | "Follow `.claude/skills/setup/SKILL.md`" |
| Tailor for a job | `/apply <job link>` | "Follow `.claude/skills/apply/SKILL.md` for `<link>`" |

Your clone holds your real data, so **keep it private** (or don't push it anywhere).

## How it works

```
PROFILE.md  +  01-Project_Index/*.md          ← you, written once: roles and projects,
        │                                        each with resume bullets that have ids
        ▼
   "the pool"  ── rp.py pool ──►  every bullet you can use, with tags
        │
        ▼
03-Building/<date>-<company>-<role>/
   posting.md    the job, normalized, with its must-have keywords
   resume.yml    which bullet ids, in what order (+ headline, summary, skills)
   cover.yml     four paragraphs
        │
        ▼  rp.py build  →  check  →  Typst
   out/<Name>_<Company>_Resume.pdf · _CoverLetter.pdf · resume.txt · check.md
```

A tailored resume is a **selection** from the pool, never a rewrite from memory. To reword a
bullet in the posting's vocabulary you keep `from: <id>`, so it still traces back.

### What `rp.py check` enforces

| Fails the build | Reports |
|---|---|
| A bullet id that isn't in the pool | Posting keywords on the page (must / nice) |
| A reworded bullet that adds a number its source doesn't have | Skills you listed that `SKILLS.md` doesn't |
| A number in the summary or cover letter that appears nowhere in the pool | Page count |
| A certification not under **Held** in `CREDENTIALS.md` | |
| Leftover `{{PLACEHOLDER}}` tokens | |
| Going past the page budget (default one page) | |

It's a floor, not a judge: it proves every line is sourced, not that the resume is good. You
still read it before you send it.

### The agent skills

| Skill | What it does |
|---|---|
| `setup` | The onboarding interview: fills `PROFILE.md`, inventories your projects, builds a first base resume |
| `apply` | Job link → intake → fit score and constraint check → tailored, checked PDFs |
| `intake` | Posting → normalized doc with a 1–5 fit score, evidence table, gaps and keywords |
| `tailor` | Shortlisted posting → packet → PDFs |
| `scout` | Tiered list of job boards and how to sweep them |
| `scan-projects` | Your repos and project folders → project docs and bullets |

They're plain Markdown in `.claude/skills/`, so any agent can follow them.

## The folders

The workspace uses ICM (folder structure as architecture): numbered folders are stages, each
has a `CONTEXT.md` that says what goes in and what comes out, and the files themselves are the
state, so any session can pick up cold.

| Folder | Role |
|---|---|
| `00-Setup/` | The one-time interview script and its done-checklist |
| `01-Project_Index/` | The source of truth: one doc per project, skills, and an honest credentials ledger |
| `02-Planning+Brainstorming/` | The job INBOX: raw → normalized and scored → queue |
| `03-Building/` | One packet per job |
| `04-Utilities/` | `rp.py` and anything else you run twice |
| `05-Resume_Library/` | Base resume lines, sent packets, the Typst templates, the application cheat sheet |
| `06-Other/` | Portfolio sites and demos that back a resume |

`CLAUDE.md` is the full map for agents. `START-HERE.md` is the full walkthrough for people.

## Changing the look

Colors, paper size (`us-letter` or `a4`) and type size go in a `style:` block in `PROFILE.md` or
in one packet's `resume.yml`. The layout itself is `05-Resume_Library/templates/resume.typ`
(about 120 lines of [Typst](https://typst.app)); edit it once and every later build follows.
Inter is bundled under the SIL Open Font License, so PDFs look the same on every machine.

## Requirements

Python 3.9+ and `pip install -r requirements.txt`. The `typst` pip package bundles the compiler;
a standalone `typst` CLI on your PATH is used instead if you have one. Windows, macOS and Linux.

## License

MIT. Inter font: SIL Open Font License 1.1 (`05-Resume_Library/templates/fonts/Inter-LICENSE.txt`).
