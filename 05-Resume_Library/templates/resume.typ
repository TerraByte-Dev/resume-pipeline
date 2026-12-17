// Resume layout. You never edit this per job: a job only changes the data.
// The build script (04-Utilities/scripts/rp.py) resolves a packet's resume.yml
// against PROFILE.md and 01-Project_Index, writes it as JSON, and passes the
// path in as `--input data=<path>`. Change the look here once and every
// resume you build afterwards picks it up.

#let d = json(sys.inputs.data)
#let st = d.at("style", default: (:))
#let accent = rgb(st.at("accent", default: "#1d4ed8"))
#let ink = rgb("#111827")
#let muted = rgb("#4b5563")
#let base = st.at("size", default: 10) * 1pt

#set document(title: d.person.name + " - Resume", author: d.person.name)
#set page(
  paper: st.at("paper", default: "us-letter"),
  margin: (x: 0.6in, y: 0.5in),
)
#set text(font: ("Inter", "Helvetica", "Arial", "Libertinus Serif"), size: base, fill: ink, lang: "en")
#set par(leading: 0.5em, spacing: 0.6em, justify: false)
#set list(indent: 0.2em, body-indent: 0.5em, spacing: 0.42em, marker: text(fill: accent)[•])
#show list: set block(above: 0.4em, below: 0.7em)

// A bullet arrives as a list of runs: (t: "text", b: true|false).
#let runs(rs) = {
  if type(rs) == str { rs } else {
    for r in rs { if r.at("b", default: false) { strong(r.t) } else { r.t } }
  }
}

#let section(title) = {
  v(0.85em)
  block(below: 0.45em, {
    text(size: base * 0.92, weight: "bold", fill: accent, tracking: 0.08em, upper(title))
    v(-0.4em)
    line(length: 100%, stroke: 0.6pt + accent.lighten(55%))
  })
}

// ---- Header -------------------------------------------------------------
#align(left, {
  text(size: base * 2.1, weight: "bold", d.person.name)
  if d.person.at("headline", default: "") != "" {
    linebreak()
    v(0.1em)
    text(size: base * 1.1, fill: accent, weight: "semibold", d.person.headline)
  }
  v(0.15em)
  let bits = ()
  for k in ("location", "phone", "email") {
    let v = d.person.at(k, default: "")
    if v != "" {
      bits.push(if k == "email" { link("mailto:" + v, v) } else { v })
    }
  }
  for l in d.person.at("links", default: ()) { bits.push(link(l.url, l.label)) }
  text(size: base * 0.9, fill: muted, bits.join("  ·  "))
})

// ---- Summary ------------------------------------------------------------
#if d.at("summary", default: "") != "" {
  section("Summary")
  runs(d.summary)
}

// ---- Skills -------------------------------------------------------------
#if d.at("skills", default: ()).len() > 0 {
  section("Skills")
  grid(
    columns: (auto, 1fr),
    column-gutter: 0.8em,
    row-gutter: 0.42em,
    ..d.skills.map(s => (text(weight: "semibold", s.label), s.items.join(" · "))).flatten()
  )
}

// ---- Experience ---------------------------------------------------------
#let entry(title, right, sub: none, scope: none, bullets: ()) = block(breakable: true, above: 0.7em, below: 0.9em, {
  grid(columns: (1fr, auto), column-gutter: 1em,
    text(weight: "semibold", title),
    text(fill: muted, size: base * 0.92, right))
  if sub != none and sub != "" { v(-0.35em); text(fill: muted, size: base * 0.92, style: "italic", sub) }
  if scope != none and scope != "" { v(-0.2em); runs(scope) }
  if bullets.len() > 0 { list(..bullets.map(b => runs(b))) }
})

#if d.at("experience", default: ()).len() > 0 {
  section("Experience")
  for (i, r) in d.experience.enumerate() {
    if i > 0 { v(0.5em) }
    entry(
      [#r.title #text(fill: muted, weight: "regular")[— #r.employer]],
      r.dates,
      sub: r.at("location", default: none),
      scope: r.at("scope", default: none),
      bullets: r.bullets,
    )
  }
}

// ---- Projects -----------------------------------------------------------
#if d.at("projects", default: ()).len() > 0 {
  section("Projects")
  for (i, p) in d.projects.enumerate() {
    if i > 0 { v(0.4em) }
    let name = if p.at("url", default: "") != "" { link(p.url, p.name) } else { p.name }
    entry(name, p.at("meta", default: ""), bullets: p.bullets)
  }
}

// ---- Education + credentials --------------------------------------------
#if d.at("education", default: ()).len() > 0 {
  section("Education")
  for e in d.education { block(below: 0.4em, runs(e)) }
}
#if d.at("credentials", default: ()).len() > 0 {
  section("Certifications")
  for c in d.credentials { block(below: 0.4em, runs(c)) }
}

// Page count, read back by `rp.py check` through `typst query`.
#context [#metadata(counter(page).final().first()) <page-count>]
