// Cover-letter layout, matched to resume.typ so the two read as a set.
// Data arrives the same way: `--input data=<path to resolved JSON>`.

#let d = json(sys.inputs.data)
#let st = d.at("style", default: (:))
#let accent = rgb(st.at("accent", default: "#1d4ed8"))
#let ink = rgb("#111827")
#let muted = rgb("#4b5563")
#let base = st.at("size", default: 10.5) * 1pt

#let air = st.at("air", default: 1.0)

#set document(title: d.person.name + " - Cover letter", author: d.person.name)
#set page(paper: st.at("paper", default: "us-letter"), margin: (x: 0.9in, y: 0.8in))
#set text(font: ("Inter", "Libertinus Serif"), size: base, fill: ink, lang: "en", hyphenate: false)
#set par(leading: 0.7em, spacing: 1.35em * calc.min(air, 1.15), justify: false)

#let runs(rs) = for r in rs { if r.at("b", default: false) { strong(r.t) } else { r.t } }

// Letterhead
#block(below: 0.85em, text(size: base * 1.9, weight: "bold", d.person.name))
#if d.person.headline != "" {
  block(below: 0.9em, text(fill: accent, weight: "semibold", d.person.headline))
}
#{
  let bits = ()
  for k in ("location", "phone", "email") {
    let v = d.person.at(k)
    if v != "" { bits.push(if k == "email" { link("mailto:" + v, v) } else { v }) }
  }
  let links = d.person.links.map(l => link(l.url, l.label))
  for r in (bits, links).filter(r => r.len() > 0) { block(above: 0.7em, below: 0.7em, text(size: base * 0.88, fill: muted, r.map(b => box(b)).join("  |  "))) }
}
#v(0.3em)
#line(length: 100%, stroke: 0.6pt + accent.lighten(55%))
#v(0.6em)

#d.date

#v(0.3em)
#{
  let r = d.recipient
  for k in ("name", "team", "company", "location") {
    let v = r.at(k, default: "")
    if v != "" [#v \ ]
  }
}
#v(0.3em)

#d.salutation

#for p in d.paragraphs [
  #runs(p)

]

#d.at("closing", default: "Thank you,")

#v(1.2em)
#text(weight: "semibold", d.person.name)

// Read back by rp.py, as in resume.typ.
#context [#metadata((
  pages: counter(page).final().first(),
  full: calc.round(here().position().y / page.height * 100),
)) <extent>]
