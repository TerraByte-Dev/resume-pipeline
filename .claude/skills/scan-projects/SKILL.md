---
name: scan-projects
description: Sweep the user's repos and project folders into 01-Project_Index as project docs with impact lines and pool bullets. Use during setup Phase 4 or when the user has built something new.
---

> Paths below are from the repo root.
>
> **Bullets too:** for every project doc you write or update, add one to three `bullets:` in its
> frontmatter (unique `id`, `tags`, `text`), only from facts you could find. Those join the pool
> that every resume is built from. Check with `python 04-Utilities/scripts/rp.py pool`.

# Scan Your Projects & Reconcile Against `01-Project_Index`

> **What this is:** a sweep for work you have already done that is not yet captured in
> `01-Project_Index/`. The inventory is the source of truth for this whole pipeline, and
> it silently rots — repos get pushed, sites go live, client jobs finish, and none of it
> writes itself down. This procedure finds the gap and closes it.

---

## Identity

Four **independent sweeps** plus one reconcile step. Run the sweeps in any order, and run
as many as you have time for — no single sweep finds everything. Code hosts miss local and
client work. Disk misses anything you deployed from someone else's machine. Live checks
miss anything you took down. The paper trail misses everything that never billed.

The sweeps produce **candidates**. They do not produce facts. A human decides what is real
before anything is written as truth.

---

## Sweep 1 — Code hosts

Every repository you own or contribute to, public and private, across every host you use
(GitHub, GitLab, Bitbucket, a self-hosted forge). Capture per repo: **name, description,
primary language, stars, last-pushed, visibility**.

With the GitHub CLI (authenticated, so private repos are included):

```bash
gh repo list <your-username> --limit 200 \
  --json name,description,primaryLanguage,pushedAt,visibility,stargazerCount,isFork,isArchived,url
```

Repeat for every account and org you own — a legacy personal handle from years ago is a
classic hiding place for real work.

**Without the CLI**, do it from the web: your profile's Repositories tab sorted by "Last
pushed" gives you the public set, and your account's repository settings page lists the
private ones. GitLab's dashboard project list does the same. Copy the rows into a scratch
file by hand; the sweep is worth the ten minutes.

Two flags matter when reading the results: a **fork** is usually not your work, and an
**archived** repo often means a renamed successor exists somewhere — go find it.

---

## Sweep 2 — Disk

Sweep the folders where you actually keep projects. Treat a directory as a project
candidate if it contains any of `.git`, `package.json`, `pyproject.toml`, `Cargo.toml`,
`go.mod`, or a README. List each with its last-modified date.

Portable shell (macOS / Linux / Git Bash — point it at your own project root):

```bash
find "$HOME/projects" -maxdepth 3 \
  \( -name .git -o -name package.json -o -name pyproject.toml \
     -o -name Cargo.toml -o -name go.mod -o -iname 'README*' \) -print 2>/dev/null \
  | sed 's|/[^/]*$||' | sort -u \
  | while read -r d; do printf '%s\t%s\n' "$(date -r "$d" +%Y-%m-%d)" "$d"; done | sort -r
```

PowerShell equivalent:

```powershell
Get-ChildItem "$HOME\projects" -Recurse -Depth 3 -Force `
    -Include '.git','package.json','pyproject.toml','Cargo.toml','go.mod','README*' |
  Select-Object @{n='Modified';e={$_.LastWriteTime.ToString('yyyy-MM-dd')}},
                @{n='Project'; e={$_.PSParentPath -replace '^.*::',''}} |
  Sort-Object Project -Unique | Sort-Object Modified -Descending
```

Raise `-maxdepth` / `-Depth` if you nest deeply, and run it once per project root — an old
`Desktop/code` folder counts.

---

## Sweep 3 — Live

Check what is actually running with your name on it. Deployment dashboards (your hosting
provider, container platform, or serverless console), your domain registrar's list of
domains you own, and any personal site's own links page. Anything serving traffic is
finished work by definition — and it is the strongest kind of portfolio evidence, because
a reader can click it.

Note the URL and whether it still loads. A dead link in a resume is worse than no link, so
this sweep doubles as link maintenance for `06-Other/` and `05-Resume_Library/`.

---

## Sweep 4 — Paper trail

This is the sweep that finds **paid work that never had a repo** — the freelance job, the
contract build, the thing you shipped inside someone else's account. Sources:

- an existing resume or CV, including old versions
- your LinkedIn profile and its experience entries
- a portfolio site you built at some point and forgot
- freelance-platform history (completed contracts, reviews)
- invoices and payment records
- a client email thread where you described what you delivered

Client work usually needs anonymizing before it reaches a resume; capture it in the
inventory first and decide the naming later.

---

## Reconcile

1. **Diff the found set** against `01-Project_Index/PROJECTS.md`. Match by repo URL
   first, then by project name (case- and hyphen-insensitive). Something named inside an
   existing project doc's body — a prototype, a sub-component, an earlier iteration —
   counts as **covered**, not missing.
2. **Bucket the results:**
   - **Missing** — found in a sweep, absent from the index. These become new stubs.
   - **Confirm** — in the index, found by no sweep. Never assume deleted; it may be
     private, local-only, on another account, or genuinely not code.
   - **Stale** — in the index, but the metadata no longer matches what you found (wrong
     stack, dead link, "active" on something you archived two years ago, empty `impact:`).
3. **For each missing item**, copy `01-Project_Index/_template.md` to
   `01-Project_Index/rawdump/<slug>.md` and fill, at minimum: the project **name**,
   the **stack** it was built with, and a one-line **`impact:` seed** — the sentence that
   could become a resume bullet.
4. **When you cannot ground the `impact:` line in something real, leave it blank** and
   flag the stub for input. A blank seed is honest; an invented one poisons every resume
   downstream.

## Where output lands

- **New stubs** → `01-Project_Index/rawdump/<slug>.md`
- **Metadata fixes** → the existing doc in `01-Project_Index/`
- **Index refresh** → `01-Project_Index/PROJECTS.md`, plus `SKILLS.md` if a new
  tool, framework or domain showed up

A sweep surfaces **candidates**, not facts. You decide what is real. Stubs stay in
`rawdump/` until they earn graduation into `PresentableProjects/` — a rawdump entry is a
note to yourself; a presentable one is evidence a resume can stand on.

---

**Cadence:** run this quarterly, and always before any serious application push.

## Links

- Room contract → `04-Utilities/CONTEXT.md`
- Source of truth it maintains → `01-Project_Index/CONTEXT.md`
- New-project template → `01-Project_Index/_template.md`
- Downstream consumer → `02-Planning+Brainstorming/CONTEXT.md`
