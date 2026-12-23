// Resume layout. You never edit this per job: a job only changes the data.
// The build script (04-Utilities/scripts/rp.py) resolves a packet's resume.yml
// against PROFILE.md and 01-Project_Index, writes it as JSON, and passes the
// path in as `--input data=<path>`. Change the look here once and every
// resume you build afterwards picks it up.
//
// One rule if you do: keep it a single stream of text, no tables or columns.
// Application software reads a PDF in the order it was written, and rp.py
// reads the result back after every build to make sure nothing moved.

#let d = json(sys.inputs.data)
#let st = d.at("style", default: (:))
#let accent = rgb(st.at("accent", default: "#1d4ed8"))
#let ink = rgb("#111827")
#let muted = rgb("#4b5563")
#let base = st.at("size", default: 10) * 1pt
#let air = st.at("air", default: 1.0) // rp.py loosens this to use the page, and tightens it before shrinking type

#set document(title: d.person.name + " - Resume", author: d.person.name)
#set page(
  paper: st.at("paper", default: "us-letter"),
  margin: (x: 0.65in, y: 0.55in * calc.min(air, 1.1)),
  footer: context if counter(page).final().first() > 1 {
    set text(size: base * 0.8, fill: muted)
    [#d.person.name #h(1fr) #counter(page).display() of #counter(page).final().first()]
  },
)
#set text(font: ("Inter", "Libertinus Serif"), size: base, fill: ink, lang: "en", hyphenate: false)
#set par(leading: 0.52em + 0.1em * (air - 1), spacing: 0.6em, justify: false)
#set list(indent: 0.1em, body-indent: 0.55em, spacing: 0.62em * air, marker: text(fill: accent)[•])

// A line arrives as a list of runs: (t: "text", b: true|false).
#let runs(rs) = for r in rs { if r.at("b", default: false) { strong(r.t) } else { r.t } }

#let section(title) = {
  block(above: 1.35em * air, below: 0.7em * air, sticky: true, width: 100%, stroke: (bottom: 0.6pt + accent.lighten(55%)), inset: (bottom: 0.38em),
    heading(level: 1, outlined: false, text(size: base * 0.92, weight: "bold", fill: accent, tracking: 0.06em, upper(title))))
}

// ---- Header -------------------------------------------------------------
#block(below: 0.8em * air, text(size: base * 2.1, weight: "bold", d.person.name))
#if d.person.headline != "" {
  block(below: 0.8em * air, text(size: base * 1.1, fill: accent, weight: "semibold", d.person.headline))
}
#{
  let bits = ()
  for k in ("location", "phone", "email") {
    let v = d.person.at(k)
    if v != "" { bits.push(if k == "email" { link("mailto:" + v, v) } else { v }) }
  }
  let links = d.person.links.map(l => link(l.url, l.label))
  for r in (bits, links).filter(r => r.len() > 0) { block(above: 0.7em, below: 0.7em, text(size: base * 0.9, fill: muted, r.map(b => box(b)).join("  |  "))) }
}

// ---- One job or project -------------------------------------------------
#let entry(title, right, scope: (), bullets: ()) = block(breakable: true, above: 1.1em * air, below: 1.1em * air, {
  block(sticky: true, below: 0.7em * air, [#title #h(1fr) #text(fill: muted, size: base * 0.92, right)])
  if scope.len() > 0 { block(sticky: true, below: 0.75em * air, runs(scope)) }
  if bullets.len() > 0 { list(..bullets.map(runs)) }
})

// ---- Sections, in the order the packet asked for ------------------------
#let draw = (
  summary: () => { section("Summary"); runs(d.summary) },
  skills: () => {
    section("Skills")
    for s in d.skills {
      block(above: 0.65em * air, below: 0.65em * air, {
        if s.label != "" { strong(s.label + ": ") }
        s.items.join(", ")
      })
    }
  },
  experience: () => {
    section("Experience")
    for r in d.experience {
      entry([#strong(r.title), #r.employer#if r.location != "" { text(fill: muted, ", " + r.location) }], r.dates, scope: r.scope, bullets: r.bullets)
    }
  },
  projects: () => {
    section("Projects")
    for p in d.projects {
      entry(strong(if p.url != "" { link(p.url, p.name) } else { p.name }), p.meta, bullets: p.bullets)
    }
  },
  education: () => { section("Education"); for e in d.education { block(below: 0.65em * air, runs(e)) } },
  credentials: () => { section("Certifications"); for c in d.credentials { block(below: 0.65em * air, runs(c)) } },
  extras: () => for x in d.extras { section(x.heading); for i in x.items { block(below: 0.65em * air, runs(i)) } },
)
#for s in d.order { if d.at(s).len() > 0 { (draw.at(s))() } }

// How many pages, and how far down the last one we got. Read back by rp.py.
#context [#metadata((
  pages: counter(page).final().first(),
  full: calc.round(here().position().y / page.height * 100),
)) <extent>]
