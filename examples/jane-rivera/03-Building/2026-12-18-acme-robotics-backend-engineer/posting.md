---
company: "Acme Robotics"
role: "Backend Engineer, Fleet Data"
url: "https://example.com/jobs/acme-backend-fleet-data"
location: "Remote (US)"
work_mode: remote
comp: "$140k–$165k"
captured: 2026-12-18
status: planning
fit_score: 4
keywords:
  must: [Python, Postgres, event pipelines, idempotent, observability, on-call]
  nice: [Kafka, Prometheus, Go, Kubernetes]
---

# Backend Engineer, Fleet Data - Acme Robotics (fictional posting)

## Fit (evidence only)
| Their requirement | Your evidence | Strength |
|---|---|---|
| Python services at scale | nw-ingest, nw-pg | strong |
| Postgres performance | nw-pg | strong |
| Telemetry / event pipelines, exactly-once-ish | nw-ingest | strong |
| Observability | qw-core, nw-oncall | strong |
| Kubernetes | none (CKA in progress only) | gap |

## Gaps
- Kubernetes in production: none. Don't claim it. Mention the CKA as in progress only if asked.

## Angle
- Lead with: ingest idempotency (their robots replay telemetry after reconnects), then queuewatch.
- Downplay: the clinic tools.

## Raw posting (verbatim, untouched)
```
Acme Robotics builds warehouse robots. Our Fleet Data team ingests telemetry from 4,000
robots that drop offline and replay hours of events when they reconnect.

You will: build Python services on Postgres that turn raw telemetry into fleet health;
make event pipelines idempotent so replays never corrupt state; own observability and
share on-call for the ingest path.

Must have: 4+ years backend Python, Postgres, event pipelines, observability, on-call.
Nice to have: Kafka, Prometheus, Go, Kubernetes.
```
