# Resume Pipeline — CLAUDE.md · Canon + Floor Plan

> **Cold agent, read this first:** open `PROFILE.md`. If it still contains `{{` placeholder tokens,
> setup has never been run — stop and go to `00-Setup/INTERVIEW.md` before touching anything else.
> Once `setup_complete: true` is set there, the pipeline below is live.

This file is the **canon** for this workspace: what it is, where everything lives, and the rules
that keep it honest. The `AGENTS.md` beside it only says "read this."

## What this is

A **resume-generation pipeline**: a dedicated space for turning the real, inventoried work *you*
have actually shipped into research-backed, role-targeted resumes on demand. It is a positioning
and packaging shop — not where you build the software itself. That lives in your own repos.

> The promise: when a job worth chasing appears, walk it through the rooms below and walk out with
> a tailored, compiled PDF resume grounded in things you genuinely did.

Human entry point: `START-HERE.md`.

---

## Methodology

This workspace follows the **Interpretable Context Methodology (ICM)** — *folder structure as
architecture*. Applied here:

- **Numbered folders are stages.** The pipeline flows `01 → 02 → 03 → 05` (inventory → plan →
  build → output store). `00-Setup` runs once, at the very beginning, and then goes quiet.
  `04-Utilities` is a cross-cutting toolbox every room reaches into, and `06-Other` is a
  complementary annex — neither is a pipeline stage.
- **Every room has a contract.** A `CONTEXT.md` (or a `README.md` in the small leaf folders) states
  its Identity, Inputs, Process, Tools, Outputs, and Handoff. Read a room's contract before you
  work in it.
- **The filesystem is the state machine; plain Markdown is the interface.** Progress lives in
  files, not in a chat log — so any session, yours or an agent's, six months from now, picks up cold.
- **The upstream files are the shared source of truth.** Every later room draws *from* the project
  inventory in `01` and the work history in `PROFILE.md`. Never invent achievements downstream;
  pull them from upstream.

---

## Floor plan

```
resume-pipeline/                    ← you are here (the office)
├── README.md                       ← what this is, for someone browsing the repo
├── START-HERE.md                   ← open this first if you are new
├── CLAUDE.md                       ← this file: floor plan + routing table + rules
├── AGENTS.md                       ← pointer to this file, for AGENTS.md-reading agents
├── PROFILE.md                      ← YOUR identity, links, roles (+ their bullets), constraints
├── requirements.txt                ← `pip install -r requirements.txt` (PyYAML + Typst)
├── .claude/skills/                 ← agent playbooks: setup · apply · intake · tailor · scout · scan-projects
│
├── 00-Setup/                       ← one-time bootstrap: the onboarding interview
│   ├── CONTEXT.md · INTERVIEW.md · SETUP-CHECKLIST.md
│
├── 01-Project_Index/               ← the inventory: every real thing you've done (SOURCE OF TRUTH)
│   ├── CONTEXT.md
│   ├── PROJECTS.md                 ·   master index of all projects
│   ├── SKILLS.md                   ·   modular skills/tools wiki
│   ├── CREDENTIALS.md              ·   honest ledger: held / in progress / planned
│   ├── _template.md                ·   new-project template (frontmatter carries its bullets)
│   ├── PresentableProjects/        ·   resume-grade, story-ready project docs
│   └── rawdump/                    ·   inventoried but not yet story-ready
│
├── 02-Planning+Brainstorming/      ← a job target appears: intake, research, weight, select
│   ├── CONTEXT.md
│   └── INBOX/                      ·   README · _TEMPLATE · _QUEUE · 0-raw/ · 1-normalized/ · 2-archived/
│
├── 03-Building/                    ← one packet per job: posting.md + resume.yml + cover.yml → out/
│   └── CONTEXT.md
│
├── 04-Utilities/                   ← cross-cutting toolbox
│   ├── CONTEXT.md
│   └── scripts/rp.py               ·   new · pool · check · build · send
│
├── 05-Resume_Library/              ← the shelf
│   ├── CONTEXT.md
│   ├── 00-APPLY-CHEATSHEET.md      ·   copy-paste answers for application forms
│   ├── base/                       ·   your 3–5 base lines (resume.yml each)
│   ├── sent/                       ·   packets that went out (a record)
│   ├── templates/                  ·   resume.typ · cover.typ · packet/ · fonts/
│   └── _Archive/
│
├── 06-Other/                       ← complementary: portfolio sites, hosted showcases, links
│   └── CONTEXT.md
│
└── examples/jane-rivera/           ← a fictional, fully built workspace to learn from
```

---

## Routing table

Each destination has a contract — **read it first**; it is the do-the-work map for that room.

| You say… | Go to | Read first |
|---|---|---|
| "I just got this folder", "run my setup", "I want to start over" | `00-Setup/` | `00-Setup/CONTEXT.md` |
| Look up / add a project, update your skills, "what have I built?", graduate a project to presentable, "do I actually hold that cert?" | `01-Project_Index/` | `01-Project_Index/CONTEXT.md` |
| A job posting appeared — intake it, research the role/company, decide what to feature, plan a resume | `02-Planning+Brainstorming/` | `02-Planning+Brainstorming/CONTEXT.md` |
| Build / draft / tailor / edit a resume from a plan | `03-Building/` | `03-Building/CONTEXT.md` |
| "Apply to this: <link>" — the whole loop in one go | `.claude/skills/apply/` | `.claude/skills/apply/SKILL.md` |
| A recurring cross-room workflow or tool — scout job boards, scan your repos and project spaces, any reusable helper | `04-Utilities/` | `04-Utilities/CONTEXT.md` |
| Finished resumes, cover letters, compile to PDF, "grab my engineering resume", "what do I paste into this application?" | `05-Resume_Library/` | `05-Resume_Library/CONTEXT.md` |
| Portfolio sites, hosted demos, links to live work | `06-Other/` | `06-Other/CONTEXT.md` |
| Your own name, email, links, where you worked, comp floor, work authorization | `PROFILE.md` | — it *is* the answer |
| "What do I look like on paper?" — see the whole bullet pool | `rp.py pool` | `04-Utilities/scripts/README.md` |

---

## The pipeline (how the rooms hand off)

```
00-Setup          01-Project_Index      02-Planning              03-Building            05-Resume_Library
────────          ────────────────      ───────────              ───────────            ─────────────────
one-time     ──►  the pool: every  ──►  INBOX intake →      ──►  one packet per job ──►  base lines +
interview:        real role and         fit score vs 01 →        resume.yml selects      packets you sent
fills PROFILE     project, with         _QUEUE → a short         bullets by id →
+ seeds 01        bullets by id         plan for the job         rp.py build → PDFs
                          ▲                                              │
                          └──── 03 can only select from 01 + PROFILE ────┘
                                (rp.py check fails anything else)

04-Utilities + .claude/skills: the toolbox every room reaches into.   06-Other: live sites and demos.
```

- **00 → 01:** the setup interview writes `PROFILE.md` and seeds the first project docs. It runs
  once. After that, `00-Setup/` is a reference you only reopen to re-onboard or reset.
- **01 → 02:** a target job arrives. It lands in `INBOX/0-raw/`, gets normalized and fit-scored
  against `01`, and is triaged in `_QUEUE.md`. A shortlisted job becomes a short plan in this room:
  which projects and skills matter for *this* role.
- **02 → 03:** `rp.py new` opens a packet (from the closest base line in `05/base/` if there is
  one). You select bullets by id; `rp.py build` checks the selection against the pool and
  renders the PDFs through Typst.
- **03 → 05:** once you've sent it, `rp.py send` files the packet in `05-Resume_Library/sent/`.
- **04 is cross-cutting:** any workflow or tool you run repeatedly across rooms lives here so every
  room reaches the same one. Improve a tool once, everyone benefits.
- **06 is complementary:** hosted sites and live demos that *support* a resume but aren't one.
  Link them back to their project doc in `01` and the resume in `05`.

---

## Hard rules

- **Two sources upstream, nothing invented downstream.** Every resume bullet traces to a project
  doc in `01-Project_Index/` or to a role in `PROFILE.md`'s `roles:`. Those two are the only
  sources. If a line is in neither, it doesn't get written. The split settles every tie:
  `01-Project_Index/` is canonical for **what you have built**, `PROFILE.md` for **who you are and
  where you worked**. Research informs *positioning*; it never invents facts.
- **Why the rule is structural.** A resume that lists a certification you don't hold, or client
  work you never did, is rarely a lie anyone set out to tell. It comes from an old draft nobody
  re-checked, or from a model smoothing over a gap it didn't know was a gap. That is what
  `01-Project_Index/CREDENTIALS.md` exists to catch — honesty is built into the folders here, not
  a habit you have to remember.
- **`PROFILE.md` is the only place your identity lives.** Name, contact, links, work history, comp
  floor, work authorization. Every other file reads it. Never retype an email address into a
  resume — pull it.
- **Every folder has a contract** (`CONTEXT.md`, or a `README.md` in the small leaf folders). A
  room with no contract is a bug.
- **Every `CLAUDE.md` has an `AGENTS.md` sibling** that only points back to it. No duplicated canon.
- **Packets select; the pool holds facts.** A packet's `resume.yml` names bullets by id. To say
  something new, add it upstream first (a role bullet in `PROFILE.md` or a project bullet in
  `01`), then select it. A reworded bullet keeps `from: <id>` and may not add a number.
- **The checker is the floor, not the judge.** `rp.py check` catches untraceable lines,
  invented numbers and unheld credentials. Fix what it flags; never weaken it to get a PASS. It
  can't tell you a resume is good, so a person still reads every PDF before it goes out.
- **Layout lives in `05-Resume_Library/templates/`, content lives in yml.** Never edit a PDF;
  edit the source and rebuild.

---

## Conventions

- **Folder names** keep their leading `00–06` so the flow stays visible.
- **One contract per room** — it's the deal. If how a room is used drifts, update its contract.
- **State lives in files**, so any session (you or an agent) can pick up cold. Don't leave decisions
  in a chat log.
- **Agents run the tool, not hand-rolled scripts.** If `rp.py` can't do something you need
  twice, add it to `rp.py` (or a new script in `04-Utilities/scripts/`).
- **Paths in prose use forward slashes** (`01-Project_Index/CONTEXT.md`) — this kit runs on Windows,
  macOS, and Linux.
- **Never fabricate downstream.** Worth saying twice.

---

*Methodology: Interpretable Context Methodology (ICM) — folder structure as architecture. This is
the resume-pipeline variant of the pattern. Adapt the room names to your own voice if you like;
the roles are what matter, not the labels.*
