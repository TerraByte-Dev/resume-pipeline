# 📥 Job INBOX — the contract

> The structured front door to the resume pipeline. A posting appears → it lands here →
> your agent normalizes and scores it → the strong ones graduate into a `02` plan → `03` build →
> `05` resume. Boards worth hunting are listed in `../../.agents/skills/scout/SKILL.md`.

---

## ✅ Your job is ONE thing (you can't mess this up)

**Dump the raw posting. Don't name it, don't format it, don't clean it up.** Two ways:

- **As a file:** save the posting anywhere inside **`0-raw/`**. Any filename, any format —
  `.md`, `.txt`, a copy-paste blob, a screenshot transcript. Nobody but your agent reads it.
- **In chat:** paste the posting and start the message with **`inbox:`**
  (e.g. `inbox: <title, company, and the full description/requirements pasted>`).

Multiple postings at once is fine — separate them with a line of `---`.

That's it. **You never follow the naming or formatting convention — your agent does.**
That is the whole design: zero ceremony on your side, so the convention can't drift over time.

> Helpful but optional: say which **board** it came from and include the **URL**. Skip them and
> your agent will ask, or mark them `unknown`. It will not guess.

---

## 🤖 What the agent does on intake

The deterministic runbook — read → dedup → normalize → fit-score → map evidence → update the
queue → report — lives in `../../.agents/skills/intake/SKILL.md`, along with the
canonical filename it enforces. Run that procedure, not memory.

---

## 🗂️ Folders

| Folder / file | What it is |
|---|---|
| `0-raw/` | **You drop here.** Untouched postings, any format. `0-raw/_done/` holds the processed originals. |
| `1-normalized/` | **Your agent writes here.** One clean, scored job doc per posting, built from `_TEMPLATE.md`. |
| `2-archived/` | Closed-out jobs — `passed`, or `applied` and no longer live. Keeps the queue readable. |
| `_TEMPLATE.md` | The canonical normalized job-doc shape. Never edited per job; the agent copies it. |
| `_QUEUE.md` | The triage dashboard — every job as a row with fit score and status. **Start here to decide what to chase.** |

---

## 🔁 Status lifecycle

```
inbox → shortlisted → planning → applied → screen → (offer | passed)
```

| Status | Meaning | Where the file lives |
|---|---|---|
| `inbox` | Normalized and scored, not yet triaged | `1-normalized/` |
| `shortlisted` | Worth pursuing | `1-normalized/` |
| `planning` | A tailored plan is being written in `02` | `1-normalized/` + a link to the plan |
| `applied` | Submitted | `1-normalized/` |
| `screen` | A phone screen or first-round interview is scheduled or done | `1-normalized/` |
| `offer` / `passed` | Closed out | `2-archived/` |

---

## 🔗 How it plugs into the pipeline

```
scout skill  →  0-raw/  →  1-normalized/ + _QUEUE  →  03-Building/<packet>  →  PDFs  →  05/sent/
(find jobs)     (you dump)   (agent scores fit)         (agent tailors)        (you read and send)
```

- **Research positions; it never invents.** Every resume bullet traces to a project doc in
  `01-Project_Index/` or to a role in `PROFILE.md`. Those two are the only
  sources. If a line is in neither, it doesn't get written.
- A shortlisted job goes straight to `03-Building/` with `rp.py new ... --posting <the normalized doc>`.

*Board sources → `../../.agents/skills/scout/SKILL.md`. Intake runbook →
`../../.agents/skills/intake/SKILL.md`.
Comp floor and location constraints → `../../PROFILE.md`.*
