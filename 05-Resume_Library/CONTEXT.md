# 05 — Resume Library  ·  CONTEXT

> **The shelf — the final stage.** Base resume lines, the layout templates, and every packet
> you actually sent.

## Identity
```
05-Resume_Library/
├── 00-APPLY-CHEATSHEET.md   copy-paste answers for ATS application forms
├── base/<role>/resume.yml   your 3-5 base lines; packets start from the closest one
├── sent/<packet>/           packets you sent, moved here by `rp.py send` (a record, never edited)
├── templates/
│   ├── resume.typ           the resume layout (Typst)
│   ├── cover.typ            the matching cover-letter layout
│   ├── packet/              what `rp.py new` copies: posting.md, resume.yml, cover.yml
│   └── fonts/               Inter, bundled so the PDF looks the same on every machine
└── _Archive/                superseded files, kept
```
**The shelf starts empty on purpose.** Setup Phase 6 builds the first base line.

## How a PDF gets made
`resume.yml` → `rp.py` resolves bullet ids against `PROFILE.md` and `01-Project_Index/` and
checks them → a JSON file → `templates/resume.typ` → PDF. Typst compiles in well under a second,
so build as often as you like. Install is one line from the repo root:
`python -m pip install -r requirements.txt`.

**Change the look once, here.** Colors, paper size and type size can be set per workspace
(`style:` in `PROFILE.md`) or per packet (`style:` in `resume.yml`). Anything bigger is an edit
to `templates/resume.typ`, and every resume built afterwards picks it up.

**Fit is automatic.** A build uses the loosest spacing that fits the page budget, then tightens, then
steps the type down to 9pt. After that it fails and asks you to cut. `fit: false` in `resume.yml`
turns that off.

## Base role lines
None ship; you build them. Three to five archetypes is a library, fifteen is a chore. Worth
considering: your primary specialist line, a generalist line for breadth, a lead or
client-facing line, and an adjacent-domain line. Build one with
`rp.py build 05-Resume_Library/base/<role>`.

## Before you send
1. `out/check.md` says PASS and you rebuilt after your last edit.
2. You read the PDF yourself, top third first.
3. The filename (`<Name>_<Company>_Resume.pdf`) is readable in a stranger's downloads folder.

## Conventions
- Never hand-edit a PDF. Edit the yml, rebuild.
- `sent/` is a record of what went out. Don't edit it; start a new packet instead.
- Superseded files move to `_Archive/`, never deleted.

## Links
- Floor plan → `../AGENTS.md` · Packets are built in → `../03-Building/CONTEXT.md`
- Honest credential ledger → `../01-Project_Index/CREDENTIALS.md`
- Complementary showcases → `../06-Other/CONTEXT.md`
