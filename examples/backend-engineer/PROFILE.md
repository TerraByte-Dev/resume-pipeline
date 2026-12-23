# Profile (fictional example)

To see your own name on the examples, change `full_name` below and run
`python 04-Utilities/scripts/refresh_examples.py` from the repo root.

```yaml
full_name: "Sample Candidate"
email: "sample.candidate@example.com"
phone: "(555) 010-0142"
location: "Denver, CO"
work_mode: "remote"
linkedin: "https://example.com/in/candidate"
github: "https://git.example.com/candidate"
website: "https://portfolio.example.com"
portfolio_domain: "portfolio.example.com"
current_title: "Backend Engineer"
years_experience: "6"
target_roles: ["Backend Engineer", "Data Platform Engineer", "Platform Engineer"]
comp_floor: "$135k"
work_authorization: "US citizen"
needs_sponsorship: "no"
willing_to_relocate: "no"
setup_complete: true

education:
  - "**B.S. Computer Science**, State University, 2019"

roles:
  - id: northwind
    employer: "Northwind Freight"
    title: "Software Engineer II"
    titles: ["Backend Engineer"]
    location: "Remote"
    tech: [Python, Postgres, Kafka, Celery, Grafana, AWS]
    start: 2022-03
    end: present
    scope: "Backend for the shipment-tracking platform: Python services, Postgres, and the event pipeline behind 40 carrier integrations."
    bullets:
      - id: nw-ingest
        tags: [backend, data, python]
        text: "**Rebuilt carrier ingest** as idempotent workers keyed on a hash of each event, so replays stopped double-counting; duplicate shipment events fell from about 3% to near zero"
      - id: nw-pg
        tags: [backend, postgres, performance]
        text: "**Cut p95 tracking-page latency from 1.8 s to 240 ms** by moving status rollups into a materialized view refreshed on write, and adding two covering indexes"
      - id: nw-oncall
        tags: [reliability, ops]
        also: [observability]
        text: "**Wrote the on-call runbooks** and alert rules for the ingest path; pages per week dropped from 11 to 3 over two quarters"
      - id: nw-mentor
        tags: [leadership]
        text: "**Mentored two junior engineers** through their first production launches with paired design reviews"
  - id: harbor
    employer: "Harbor Health Clinics"
    title: "Junior Developer"
    titles: ["Software Developer"]
    tech: [Python, Django, Postgres, TypeScript]
    location: "Grand Junction, CO"
    start: 2019-07
    end: 2022-02
    scope: "Internal tools for a 12-clinic network."
    bullets:
      - id: hb-sched
        tags: [fullstack, python]
        text: "**Built the shift-scheduling tool** (Django, Postgres) that replaced a shared spreadsheet for 180 staff"
      - id: hb-shadow
        tags: [fullstack, users]
        also: [user research]
        text: "**Sat with front-desk staff** at three clinics before writing any code, then shipped in two-week rounds until they stopped keeping a paper backup"
      - id: hb-access
        tags: [security, healthcare]
        also: [role-based access, healthcare]
        text: "**Added per-clinic permissions and an audit log** to the internal tools, so staff see only their own site's records"
      - id: hb-etl
        tags: [data, python]
        text: "**Automated the nightly claims export** to the billing vendor, replacing a manual 2-hour task"
```

## Positioning

> Backend engineer who makes data pipelines boring: idempotent, observable, and fast enough
> that nobody has to think about them.

## Voice

> Short version: the queue was fine, the counter was lying. We were counting retries as new
> work, so every outage looked like a busy day. I fixed the counter first because nobody could
> agree on anything until the number was right.

## Hard constraints

- Comp floor $135k. Remote only. No relocation.
