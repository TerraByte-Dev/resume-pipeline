# resume-pipeline

**Paste a job posting. Get a resume and cover letter built for that one job, from things you actually did.**

You tell it your work history once, in an interview. After that, any AI you like picks the parts
that answer *this* posting, words them the way the posting does, writes a letter in your voice, and
builds both as PDFs. A script then compares every line with your records and stops the build when
something got invented.

<p align="center">
  <img src="docs/assets/one-person-two-jobs.png" alt="Two resumes for the same fictional person, tailored to two different jobs">
</p>
<p align="center"><sub>Same person, same records, two postings. Fictional, built from <code>examples/backend-engineer/</code>.
There's a <a href="examples/restaurant-manager/">restaurant manager</a> too: this isn't only for tech jobs.</sub></p>

## Start

You need Python 3.9 or newer.

```bash
git clone https://github.com/TerraByte-Dev/resume-pipeline my-resumes
cd my-resumes
python -m pip install -r requirements.txt
python 04-Utilities/scripts/rp.py status
```

Your copy will hold your phone number and history. **Don't push it to a public repo.**

Then pick how you use AI:

### An AI that can work in a folder

Claude Code, Codex, Cursor, GitHub Copilot, Gemini CLI, Windsurf, Cline, OpenCode, Zed, Aider and others.
Open this folder in it and say:

1. **"Set me up."** An interview, 20 to 40 minutes, once.
2. **"Apply to this:"** and a link or the pasted posting. As often as you like.

It finds its instructions in `AGENTS.md`. If yours doesn't, say "read AGENTS.md first".

### A chat window

ChatGPT, Claude, Gemini, a local model: anything you can paste text into.

```bash
python 04-Utilities/scripts/rp.py brief setup                   # writes brief-setup.md. Paste it in, answer the questions
python 04-Utilities/scripts/rp.py accept setup reply.md         # turns the AI's last answer into your files

python 04-Utilities/scripts/rp.py new "Acme" "Backend Engineer" --posting job.txt
python 04-Utilities/scripts/rp.py brief 03-Building/<packet>              # writes brief.md. Paste it in
python 04-Utilities/scripts/rp.py accept 03-Building/<packet> reply.md    # checks the answer and builds the PDFs
```

If the check finds a problem, run `brief` again: the new one includes what to fix. A job brief leaves
out your phone, email, address and pay. The setup interview is about you, so it can't.

Use the strongest model you have. We tried an 8-billion-parameter one on a plain CPU: it used
real bullets and built a clean resume, but its letter needed rewriting by a person.

Stuck? [Ask in the Discord](https://discord.gg/MXBYHMpWk8), and leave your phone number and work history out of the
screenshot.

## What makes it personal

- **Your evidence, ranked for this posting.** `rp.py match` lines your bullets up against what they
  asked for and shows the gaps.
- **Their words for your facts.** A bullet can be reworded per job, and keeps a link to the original.
- **Your voice.** You paste in something you wrote; the letters copy how it sounds.
- **The order that sells you here.** Projects first for a career changer, education first for a new
  graduate, a languages section for the job that wants one.
- **A letter with an opinion.** The template asks what you'd do differently there, and makes you name
  the gap they'll notice.

## What the check does, and doesn't

It stops the build for a number, tool, employer, skill, certificate, title or degree your records
don't have, and for a bullet filed under the wrong job. It flags bigger verbs ("led", "owned") and
must-haves you claim with nothing to back them. After building, it reads the PDF's text back to
make sure application software gets every line in order.

**It compares words and numbers. It can't judge meaning.** "Helped with" can still become "was
central to". So each report prints every reworded line under your original, and you read them before
you send anything. [The full list](03-Building/CONTEXT.md#what-the-check-catches).

It also won't get you past a filter on keywords alone, and nobody honest can promise you that.

## How it's put together

```
PROFILE.md + 01-Project_Index/     your jobs, projects, skills, certificates. Written once
            │
            ▼
03-Building/<date>-<company>-<role>/
   posting.md     the job, and what they asked for
   resume.yml     which of your bullets, in what order, in whose words
   cover.yml      four short paragraphs
            │
            ▼   rp.py build
   out/           Resume.pdf · CoverLetter.pdf · resume.txt · check.md
```

| Folder | |
|---|---|
| `00-Setup/` | The interview |
| `01-Project_Index/` | Projects, skills, certificates |
| `02-Planning+Brainstorming/` | An inbox for postings, scored and queued |
| `03-Building/` | One folder per job |
| `04-Utilities/` | The script and its tests |
| `05-Resume_Library/` | Base resumes, what you sent, the layout, a cheat sheet for application forms |
| `06-Other/` | Links to live work |
| `.agents/skills/` | The playbooks an AI follows: setup, apply, intake, tailor, scout, scan-projects |

The numbered-folder idea is ICM: the folders are the process, and the files are the memory, so any
AI can pick up where another left off.

## Change the look

Set `style:` in `PROFILE.md` (or in one job's `resume.yml`): accent color, type size, `paper: a4`. The
layout is one [Typst](https://typst.app) file, `05-Resume_Library/templates/resume.typ`. Spacing and
type size adjust on their own to fit the page.

## License

MIT. The bundled Inter font is under the SIL Open Font License
(`05-Resume_Library/templates/fonts/Inter-LICENSE.txt`).
