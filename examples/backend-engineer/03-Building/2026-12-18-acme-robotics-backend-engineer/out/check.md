# Check: 2026-12-18-acme-robotics-backend-engineer

**PASS** (0 to fix, 0 to look at)

## Notes
- Posting terms on the page (must-have): 6 of 6.
- Posting terms on the page (nice-have): 3 of 4.
- Resume: 1 page, 10pt, last page 92% full.
- Read the PDF's text back: every line is there, in order.

## What they asked for, and where you prove it
| Posting term | | On your resume |
|---|---|---|
| Python | must | used at Northwind Freight, Harbor Health Clinics |
| Postgres | must | hb-sched, qw-core |
| event pipelines | must | nw-ingest |
| idempotent | must | nw-ingest |
| observability | must | nw-oncall |
| on-call | must | nw-oncall |
| Kafka | nice | used at Northwind Freight |
| Prometheus | nice | qw-core |
| Go | nice | used at queuewatch |
| Kubernetes | nice | GAP |

## Reworded lines: is each still true?
A script can't judge meaning. Read each pair.

**nw-ingest**
- on record: Rebuilt carrier ingest as idempotent workers keyed on a hash of each event, so replays stopped double-counting; duplicate shipment events fell from about 3% to near zero
- on resume: Made the carrier event pipeline idempotent under replay: workers keyed on a hash of each event, so reconnect bursts stopped double-counting; duplicate shipment events fell from about 3% to near zero

**nw-oncall**
- on record: Wrote the on-call runbooks and alert rules for the ingest path; pages per week dropped from 11 to 3 over two quarters
- on resume: Wrote the observability and on-call playbook for the ingest path: runbooks and alert rules that took pages per week from 11 to 3 over two quarters

## Built
- out/SampleCandidate_AcmeRobotics_Resume.pdf
- out/SampleCandidate_AcmeRobotics_CoverLetter.pdf
- out/resume.txt
