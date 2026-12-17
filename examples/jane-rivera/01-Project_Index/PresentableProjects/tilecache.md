---
name: "tilecache"
slug: tilecache
status: presentable
category: infra
role: "Solo developer"
tech: [Rust, Redis]
started: 2024-02
repo: https://github.com/janerivera-example/tilecache
private: false
tags: [maps, caching]
impact: "Caching proxy for map tiles, weekend project."
bullets:
  - id: tc-core
    tags: [performance, caching]
    text: "**Map-tile caching proxy** in Rust with Redis: request coalescing so a cold tile is fetched once no matter how many clients ask"
---
