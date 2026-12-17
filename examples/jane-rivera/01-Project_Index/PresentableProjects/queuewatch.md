---
name: "queuewatch"
slug: queuewatch
status: presentable
category: tooling
role: "Author and maintainer"
tech: [Go, Postgres, Prometheus]
started: 2023-09
repo: https://github.com/janerivera-example/queuewatch
live: ""
private: false
tags: [observability, postgres, open-source]
impact: "Open-source exporter that turns Postgres-backed job queues into Prometheus metrics."
bullets:
  - id: qw-core
    tags: [observability, postgres, go]
    text: "**Open-source Prometheus exporter** for Postgres-backed job queues: reads queue depth and job age with one cheap catalog query per scrape, no triggers or schema changes"
  - id: qw-adopt
    tags: [open-source]
    text: "Used in production by 3 teams who found it through a conference lightning talk; 14 outside contributors"
---

## What it is
A small Go binary that exposes queue depth, oldest-job age and failure counts for Postgres job
queues (Celery, Graphile Worker, custom tables) as Prometheus metrics.
