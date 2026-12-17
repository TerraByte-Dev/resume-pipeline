# 00 — Apply Cheat-Sheet  ·  copy-paste answers for ATS forms

> **The goal: each application takes about two minutes.** Keep this open in a tab and paste from
> it instead of re-deciding the same twelve answers on every portal.
>
> **⚠️ CONFIRM** marks a value your agent guessed rather than heard from you. Fix it once, delete
> the marker, and trust the line forever after. A field still carrying the marker is not an answer.
>
> Filled during **setup Phase 7** (`../00-Setup/INTERVIEW.md`) and updated whenever a fact changes.
> Last updated: `{{DATE_YOU_LAST_TOUCHED_THIS}}`

---

## Identity / contact (paste verbatim)

`../PROFILE.md` is the source of truth for these. If the two ever disagree, PROFILE wins and you
fix this table.

| Field | Value |
|---|---|
| Full name | {{FULL_NAME}} |
| Email | {{EMAIL}} |
| Phone | {{PHONE}} |
| Location | {{CITY_AND_REGION}} ({{REMOTE_OR_ONSITE}}) |
| LinkedIn | {{LINKEDIN_URL}} |
| GitHub | {{GITHUB_URL}} |
| Portfolio / website | {{PORTFOLIO_URL}} |
| Current title | {{CURRENT_TITLE}} |

---

## The standard knockout questions

Almost every portal asks these, in roughly this order. Answer them once here.

| Question | Answer |
|---|---|
| Authorized to work in {{COUNTRY}}? | {{YES_OR_NO}} ⚠️ CONFIRM |
| Require visa sponsorship now or in the future? | {{YES_OR_NO}} ⚠️ CONFIRM |
| Willing to work remotely? | {{REMOTE_ANSWER}} |
| Open to onsite / hybrid in {{METRO_AREA}}? | {{ONSITE_ANSWER}} |
| Open to relocation? | {{RELOCATION_ANSWER}} ⚠️ CONFIRM |
| Earliest start date | {{EARLIEST_START}} |
| Notice period at your current role | {{NOTICE_PERIOD}} |
| Years of professional experience | {{YEARS_TOTAL}} |
| Years in {{YOUR_SPECIALTY}} | {{YEARS_IN_SPECIALTY}} |
| How did you hear about us? | {{DEFAULT_SOURCE}} — or name the board you actually found it on |
| Are you 18 or older? | {{YES_OR_NO}} |
| Have you worked here before? | {{YES_OR_NO}} |

---

## Salary — read this before you type a number

- **Your floor is {{FLOOR}}.** That is your walk-away, not your ask, and it **never goes on a
  form.** Naming it is how you get offered it.
- If a **range is required**: give **{{TARGET_LOW}} – {{TARGET_HIGH}}** — or the posting's own
  range if theirs starts higher than yours. Adjust for role and seniority.
- If a **single number** is forced: **{{TARGET_SINGLE}}**, or `Negotiable / market rate`.
- If the field takes **free text**: `Open / negotiable based on total comp and role scope.`
- Reveal the floor only in a **live negotiation**, and only if you are genuinely pushed — never
  on a form, never in the first screening email.

---

## Education

One line, decided once and reused everywhere:

`{{EDUCATION_LINE}}`

- With a degree: `{{DEGREE}}, {{FIELD}} — {{SCHOOL}}, {{YEAR}}`
- Without one: `{{ALTERNATIVE — e.g. "Some college" or your strongest held credential}}`

Whatever you put here must match `../01-Project_Index/CREDENTIALS.md`. If a credential is not
marked **held** there, it does not go on a form.

---

## Demographic / EEO (optional — your call)

- Gender / race / ethnicity / veteran status / disability: **"Decline to self-identify"** is
  always an acceptable answer and is never held against you.
- Your default, if you'd rather just paste one: {{EEO_DEFAULT}}
- Pronouns, if asked: {{PRONOUNS}} ⚠️ CONFIRM

---

## "Why do you want to work here?"  (short-answer fallback, ~60 words)

> {{ONE_SENTENCE_ON_WHAT_YOU_BUILD}} — and I want to do that on a product real people depend on.
> What pulls me to {{COMPANY}} is {{ONE_SPECIFIC_THING}}. {{ONE_SENTENCE_ON_HOW_YOU_WORK}}.

Swap `{{COMPANY}}` and `{{ONE_SPECIFIC_THING}}` — fifteen seconds per application. The two
sentences around them are written once and left alone. For a target you actually care about,
write a real cover letter instead (`CONTEXT.md` → Cover letters).

---

## "Tell us about a project"  (paste-ready)

Fill these from your **strongest docs in `../01-Project_Index/PresentableProjects/`** — one
paragraph each, past tense, ending in the outcome. Nothing goes in a slot that is not in `01`.

**{{PROJECT_1_NAME}} — {{WHAT_IT_PROVES}}:**
> {{PROJECT_1_PARAGRAPH}}

**{{PROJECT_2_NAME}} — {{WHAT_IT_PROVES}}:**
> {{PROJECT_2_PARAGRAPH}}

**{{PROJECT_3_NAME}} — {{WHAT_IT_PROVES}}:**
> {{PROJECT_3_PARAGRAPH}}

*(Two filled slots beat three half-filled ones. Delete the spare.)*

---

## Links to drop when a portfolio / GitHub field appears

- GitHub: {{GITHUB_URL}}  (pinned repos: {{PINNED_REPOS}})
- Portfolio / site: {{PORTFOLIO_URL}}
- Flagship project: {{FLAGSHIP_PROJECT_URL}}

---

## Which resume to attach

- **If a tailored packet exists for this target** — attach `Resume_<Role>-<Company>.pdf`
  **plus** `CoverLetter_<Company>.pdf`. Both live in this folder.
- **Otherwise** — attach the base line closest to the role: `Resume_<Role>.pdf`. A cover letter
  is optional; use the short-answer "Why" above if the form asks for one.
- Before you attach anything, run the **Before you send** gate in `CONTEXT.md`: PDF current with
  its `.md`, every credential on it held, filename readable by a stranger.
