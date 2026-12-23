> **This file is filled in by the setup interview** (`00-Setup/INTERVIEW.md`). While any `{{TOKEN}}`
> remains below, setup is not done. When every field is real, flip `setup_complete` to `true`.

---

```yaml
full_name: "{{FULL_NAME}}"                  # exactly as it should print
email: "{{EMAIL}}"
phone: "{{PHONE}}"                          # or "" to leave it off resumes
location: "{{CITY_STATE}}"
work_mode: "{{WORK_MODE}}"                  # remote | hybrid | onsite | open
linkedin: "{{LINKEDIN_URL}}"                # full links; "" for any you don't have
github: "{{GITHUB_URL}}"
website: "{{PORTFOLIO_URL}}"
current_title: "{{CURRENT_TITLE}}"
years_experience: "{{YEARS_EXPERIENCE}}"
target_roles:                               # three to five; add or delete lines to match
  - "{{TARGET_ROLE_1}}"
  - "{{TARGET_ROLE_2}}"
  - "{{TARGET_ROLE_3}}"
  - "{{TARGET_ROLE_4}}"
  - "{{TARGET_ROLE_5}}"
comp_floor: "{{COMP_FLOOR}}"                # the number below which you walk
comp_ask_range: "{{COMP_ASK_RANGE}}"        # what you say out loud when asked
work_authorization: "{{WORK_AUTHORIZATION}}"
needs_sponsorship: "{{NEEDS_SPONSORSHIP}}"  # yes | no
willing_to_relocate: "{{WILLING_TO_RELOCATE}}"  # yes | no | for the right role
education_line: "{{EDUCATION_LINE}}"        # one line, exactly as it should print (forms)
setup_complete: false
# style: { accent: "#1d4ed8", paper: us-letter }   # resume look; paper: a4 outside North America

# Printed in the resume's Education section. **bold** works.
education:
  - "{{EDUCATION_LINE}}"

# WORK HISTORY: the source of truth for every resume's Experience section.
# Newest first, one entry per role. Unpaid work, freelance, military service and
# self-employment are all roles. Each bullet joins "the pool": give it a stable id
# and never reuse an id. Leave a number out rather than round it up.
#
# Optional on a role:   titles: [..]  other honest names for the same title
#                       tech: [..]    tools used there
# Optional on a bullet: also: [..]    words you've confirmed are also true of it, so a
#                                     tailored version may use them ("observability")
roles:
  - id: "{{ROLE_ID_1}}"                     # short and stable, e.g. northwind
    employer: "{{EMPLOYER_1}}"
    title: "{{JOB_TITLE_1}}"
    location: "{{JOB_LOCATION_1}}"
    start: "{{YYYY-MM}}"
    end: present                            # or YYYY-MM
    scope: "{{ONE_LINE_SCOPE_1}}"
    bullets:
      - id: "{{ROLE_ID_1}}-{{WORD}}"
        tags: []                            # e.g. [backend, data] - rp.py pool --tag filters on these
        text: "**{{WHAT_YOU_BUILT}}** {{HOW}}; {{WHAT_CHANGED}}"

# Anything else worth a section on some resumes: languages, volunteering, awards,
# publications, memberships. A packet picks these by id. Leave as [] if none.
extras: []
#  - id: languages
#    heading: Languages
#    items: ["Spanish (conversational)"]
```

---

## Positioning

The two-to-three sentence summary every resume opens from. Written in your voice, not a job
description's. Name what you build, who you build it for, and the thing you are unusually good at.
Each tailored resume adjusts the emphasis — this is the version everything else is a variation of.

> {{POSITIONING_STATEMENT}}

## Voice

<!-- A paragraph or two you actually wrote: an email, a message, a post. Cover letters copy how it
sounds, not what it says. Leave TODO if you'd rather not. -->

> {{WRITING_SAMPLE}}

## Target roles

The base resume lines you want to keep on the shelf. **No resume lines ship with this kit** — the
library starts empty and setup builds the first one. Name the titles you would actually apply to;
each one you name here becomes a resume in `05-Resume_Library/` that a specific job posting is then
tailored *from* — you tune a copy, never the base.

**Three to five.** Fewer than three and you are turning down work you'd take; more than five is a
maintenance chore you will abandon. Add or delete rows to land in that range.

| Base line | Who it's for | Notes |
|---|---|---|
| {{TARGET_ROLE_1}} | {{ROLE_1_AUDIENCE}} | {{ROLE_1_NOTES}} |
| {{TARGET_ROLE_2}} | {{ROLE_2_AUDIENCE}} | {{ROLE_2_NOTES}} |
| {{TARGET_ROLE_3}} | {{ROLE_3_AUDIENCE}} | {{ROLE_3_NOTES}} |
| {{TARGET_ROLE_4}} | {{ROLE_4_AUDIENCE}} | {{ROLE_4_NOTES}} |
| {{TARGET_ROLE_5}} | {{ROLE_5_AUDIENCE}} | {{ROLE_5_NOTES}} |

## Work history

Lives in the `roles:` list in the yaml block above, so the build tool can read it. That list
is the source of truth for every resume's Experience section; nothing is retyped from memory.

## Hard constraints

The things that make a job a "no" regardless of how good the posting sounds. The fit-scoring step
in `02-Planning+Brainstorming/INBOX/` reads these, so be honest — a soft floor you don't mean will
fill your queue with jobs you'd never take.

- **Compensation floor:** {{COMP_FLOOR}} — below this, pass.
- **Location / work mode:** {{WORK_MODE}}, based in {{CITY_STATE}}. Relocation: {{WILLING_TO_RELOCATE}}.
- **Work authorization:** {{WORK_AUTHORIZATION}}. Sponsorship required: {{NEEDS_SPONSORSHIP}}.
- **Other dealbreakers:** {{OTHER_DEALBREAKERS}}

## Do-not-claim

Credentials, clearances, tools, and client experience you do **not** have live in one place:
`01-Project_Index/CREDENTIALS.md`. Read it before writing any resume line that names a
certification, a clearance, an employer, or a named client.

Nothing goes on a resume from memory or from a job description's wish list. Every resume bullet
traces to a project doc in `01-Project_Index/` or to a role above. If a line is in neither, it
doesn't get written.
