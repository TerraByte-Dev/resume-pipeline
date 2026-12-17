# Projects — Master Index

Last updated: _(set this whenever you add or graduate a project)_

> One Markdown file per project, living in `PresentableProjects/` (resume-grade) or `rawdump/`
> (inventoried but not yet story-ready). **This file is the index** — it never holds the whole
> story, only the pointer to it.
>
> **To generate resume bullets:** fill the `impact:` field in each project's frontmatter. That one
> sentence per project is all an LLM needs to produce tailored resume content. A project with an
> empty `impact:` is invisible to the rest of the pipeline.
>
> **For the master tech and tools list:** see `SKILLS.md`. Keep stack detail there, not here.

**Categories** — a starting set. Rename, drop, or extend these to match the work you actually do:
`ai` · `client` · `games` · `tooling` · `business` · `infra` · `content`

**Tag convention** — every entry carries its category first, then status, then visibility:

```
### Project Name `[category]` `[status]` `[visibility]`
```

- **category** — one of the categories above.
- **status** — `shipped` · `active` · `abandoned`.
- **visibility** — `open-source` · `private`. Omit when it does not matter.

**Entry shape** — heading line, one to three sentences of plain description, then a link line:

```
### Project Name `[category]` `[status]` `[visibility]`
What it is and what it did, in the fewest sentences that carry the point.
[doc](./PresentableProjects/project-slug.md) · [repo](https://github.com/…) · [live](https://…)
```

**Optional — code hosting.** If your work is spread across more than one account or platform, list
them here once so future you (and any agent reading this file) can tell which is which.

---

## Presentable

Resume-grade, story-ready. These are the projects a tailored resume draws from first.

<!-- ⚠️ EXAMPLE — delete this entry after setup. It is invented; the doc it links to does not exist. -->

### Ledgerline `[tooling]` `[shipped]` `[open-source]`
Invoicing and time-tracking tool built for a two-person design studio that was reconciling hours
by hand. Cut monthly invoicing from roughly four hours to under ten minutes and removed the
copy-paste errors that came with it. Written by a fictional developer, for illustration only.
[doc](./PresentableProjects/ledgerline.md) · [repo](https://github.com/janerivera/ledgerline) · [live](https://ledgerline.example.com)

<!-- ⚠️ END EXAMPLE — everything above this line between the two markers goes away. -->

---

_Your presentable entries go here._

---

## Rawdump

Inventoried but not yet story-ready — stubs, early work, private internal projects, anything you
have not written up properly. A holding pen, not a verdict. Graduation criteria live in
`CONTEXT.md`.

_Your rawdump entries go here._

---

## Archive

One-liners. Experiments, scratch work, and reference material that exists, is worth remembering,
but will never carry a resume bullet. No doc file needed — the line here is the whole record.

_Your archive one-liners go here._
