#!/usr/bin/env python3
"""rp.py - the resume pipeline's one tool.

    python 04-Utilities/scripts/rp.py new  "Acme Robotics" "Backend Engineer" [--base backend]
    python 04-Utilities/scripts/rp.py pool [--tag backend] [--json]
    python 04-Utilities/scripts/rp.py build <packet-folder>      # check, then render PDFs
    python 04-Utilities/scripts/rp.py check <packet-folder>      # honesty + fit report only
    python 04-Utilities/scripts/rp.py send  <packet-folder>      # move it to 05-Resume_Library/sent/

(`python3` on macOS/Linux.) Run from anywhere: paths resolve from this file.

THE MODEL
    Everything true about you lives upstream, once:
      PROFILE.md               yaml block: identity, links, roles (+ their bullets), education
      01-Project_Index/**.md   frontmatter: one project per file, with its bullets
    Together those bullets are "the pool". Each bullet has an id.

    A packet is one job: a folder with posting.md, resume.yml and cover.yml.
    resume.yml only *selects* bullets by id (and may reword one with `from:`).
    This script resolves the selection against the pool, refuses anything that
    doesn't trace back, and hands the result to Typst. You never edit layout per job.

CHECKS (build stops on any FAIL)
    - every bullet id exists in the pool; every reworded bullet names its `from:`
    - a reworded bullet may not add a number its source doesn't have
    - every number in the summary or cover letter appears somewhere in the pool
    - every credential listed is under "Held" in 01-Project_Index/CREDENTIALS.md
    - no {{PLACEHOLDER}} tokens survive
    - the resume fits the page budget (default 1)
    and it reports (not fails) posting keyword coverage and skills not found in SKILLS.md.

REQUIREMENTS
    pip install -r requirements.txt     (PyYAML + the `typst` Python package)
    A standalone `typst` CLI on PATH is used instead if present.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("PyYAML is missing. Run:  pip install -r requirements.txt")

REPO = Path(__file__).resolve().parents[2]
TEMPLATES = REPO / "05-Resume_Library" / "templates"
FONTS = TEMPLATES / "fonts"
NUM_RE = re.compile(r"\d[\d,.]*\d|\d")
TOKEN_RE = re.compile(r"\{\{[^}]*\}\}")
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


# --------------------------------------------------------------------------- loading
def find_workspace(start: Path) -> Path:
    """The nearest folder at or above `start` that holds a PROFILE.md."""
    p = start.resolve()
    for cand in [p, *p.parents]:
        if (cand / "PROFILE.md").exists():
            return cand
    sys.exit(f"No PROFILE.md found at or above {start}")


def frontmatter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8").lstrip("\ufeff")
    # Frontmatter must open the file (an HTML comment may sit above it, as in _template.md).
    text = re.sub(r"^\s*<!--.*?-->\s*", "", text, count=1, flags=re.S)
    m = re.match(r"---[ \t]*\r?\n(.*?)\r?\n---[ \t]*(\r?\n|$)", text, re.S)
    if not m:
        return {}
    try:
        data = yaml.safe_load(m.group(1))
    except yaml.YAMLError as e:
        sys.exit(f"Bad YAML frontmatter in {path}: {e}")
    return data if isinstance(data, dict) else {}


def load_profile(ws: Path) -> dict:
    text = (ws / "PROFILE.md").read_text(encoding="utf-8")
    m = re.search(r"```ya?ml\s*\n(.*?)\n```", text, re.S)
    if not m:
        sys.exit("PROFILE.md has no ```yaml block")
    return yaml.safe_load(m.group(1)) or {}


def load_pool(ws: Path, profile: dict) -> tuple[dict, dict, dict]:
    """Returns (bullets by id, roles by id, projects by slug)."""
    bullets, roles, projects = {}, {}, {}

    def add(b, src, owner):
        bid = b.get("id")
        if not bid or not b.get("text"):
            return
        if bid in bullets:
            sys.exit(f"Duplicate bullet id '{bid}' in {src} and {bullets[bid]['src']}")
        bullets[bid] = {"id": bid, "text": str(b["text"]).strip(), "tags": b.get("tags") or [],
                        "src": src, "owner": owner}

    for r in profile.get("roles") or []:
        roles[r["id"]] = r
        for b in r.get("bullets") or []:
            add(b, f"PROFILE.md#{r['id']}", r["id"])

    idx = ws / "01-Project_Index"
    for f in sorted(idx.rglob("*.md")) if idx.exists() else []:
        if f.name.startswith("_"):
            continue
        fm = frontmatter(f)
        slug = fm.get("slug")
        if not slug or slug == "project-slug":
            continue
        fm["_path"] = f.relative_to(ws).as_posix()
        projects[slug] = fm
        for b in fm.get("bullets") or []:
            add(b, fm["_path"], slug)
    return bullets, roles, projects


def held_credentials(ws: Path) -> list[str]:
    path = ws / "01-Project_Index" / "CREDENTIALS.md"
    if not path.exists():
        return []
    text = path.read_text(encoding="utf-8")
    m = re.search(r"^## Held\s*$(.*?)^## ", text, re.S | re.M)
    out = []
    for line in (m.group(1) if m else "").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if line.strip().startswith("|") and cells and cells[0] and not set(cells[0]) <= set("-: ") \
                and cells[0] != "Credential" and not cells[0].startswith("_("):
            out.append(cells[0])
    return out


def skills_vocab(ws: Path) -> str:
    p = ws / "01-Project_Index" / "SKILLS.md"
    return p.read_text(encoding="utf-8").lower() if p.exists() else ""


# --------------------------------------------------------------------------- helpers
def runs(text: str) -> list[dict]:
    """'**bold** rest' -> [{t:'bold',b:True},{t:' rest',b:False}] (safe for Typst)."""
    parts = re.split(r"(\*\*[^*]+\*\*)", text)
    return [{"t": p[2:-2], "b": True} if p.startswith("**") else {"t": p, "b": False}
            for p in parts if p]


def plain(text: str) -> str:
    return text.replace("**", "")


def nums(text: str) -> set[str]:
    return {n.replace(",", "").rstrip(".") for n in NUM_RE.findall(plain(text))}


def fmt_date(v) -> str:
    if v in (None, "", "present", "Present"):
        return "Present"
    s = str(v)
    m = re.match(r"(\d{4})-(\d{1,2})", s)
    return f"{MONTHS[int(m.group(2)) - 1]} {m.group(1)}" if m else s


def slugify(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


# --------------------------------------------------------------------------- resolve + check
class Report:
    def __init__(self):
        self.fails, self.warns, self.notes = [], [], []

    def fail(self, m): self.fails.append(m)
    def warn(self, m): self.warns.append(m)
    def note(self, m): self.notes.append(m)


def person_block(profile: dict, headline: str | None) -> dict:
    links = []
    for key, label_key in (("website", "portfolio_domain"), ("github", None), ("linkedin", None)):
        url = profile.get(key) or ""
        if url and "{{" not in url:
            label = profile.get(label_key) if label_key else None
            links.append({"url": url, "label": label or re.sub(r"^https?://(www\.)?", "", url).rstrip("/")})
    return {
        "name": profile.get("full_name", ""),
        "headline": headline if headline is not None else profile.get("current_title", ""),
        "location": profile.get("location", ""),
        "email": profile.get("email", ""),
        "phone": profile.get("phone", ""),
        "links": links,
    }


def resolve_bullet(item, pool, rep, where, all_pool_nums) -> str | None:
    if isinstance(item, str):
        if item not in pool:
            rep.fail(f"{where}: bullet id '{item}' is not in the pool (PROFILE.md roles or 01-Project_Index)")
            return None
        return pool[item]["text"]
    if isinstance(item, dict) and "text" in item:
        src = item.get("from")
        if not src:
            rep.fail(f"{where}: a written bullet needs `from: <pool id>` so it traces back: \"{item['text'][:60]}\"")
            return None
        if src not in pool:
            rep.fail(f"{where}: `from: {src}` is not in the pool")
            return None
        extra = nums(item["text"]) - nums(pool[src]["text"])
        if extra:
            rep.fail(f"{where}: reworded '{src}' adds number(s) {sorted(extra)} its source doesn't have")
        return str(item["text"]).strip()
    rep.fail(f"{where}: can't read bullet {item!r}")
    return None


def resolve(packet: Path, rep: Report) -> tuple[dict, dict | None, dict]:
    ws = find_workspace(packet)
    profile = load_profile(ws)
    pool, roles, projects = load_pool(ws, profile)
    all_pool_nums = set().union(*(nums(b["text"]) for b in pool.values())) if pool else set()
    for k in ("years_experience",):
        if profile.get(k):
            all_pool_nums |= nums(str(profile[k]))

    rpath = packet / "resume.yml"
    if not rpath.exists():
        sys.exit(f"{rpath} not found")
    r = yaml.safe_load(rpath.read_text(encoding="utf-8")) or {}
    style = {**(profile.get("style") or {}), **(r.get("style") or {})}

    out = {"kind": "resume", "person": person_block(profile, r.get("headline")),
           "summary": [], "skills": [], "experience": [], "projects": [],
           "education": [], "credentials": [], "style": style}

    summary = str(r.get("summary") or "").strip()
    if summary:
        extra = nums(summary) - all_pool_nums
        if extra:
            rep.fail(f"summary: number(s) {sorted(extra)} appear nowhere in the pool")
        out["summary"] = runs(" ".join(summary.split()))

    vocab = skills_vocab(ws)
    for row in r.get("skills") or []:
        items = [str(i) for i in row.get("items") or []]
        out["skills"].append({"label": row.get("label", ""), "items": items})
        if vocab:
            missing = [i for i in items if i.lower() not in vocab]
            if missing:
                rep.warn(f"skills: not in SKILLS.md (add them there if they're real): {', '.join(missing)}")

    for e in r.get("experience") or []:
        rid = e.get("role")
        role = roles.get(rid)
        if not role:
            rep.fail(f"experience: role '{rid}' is not in PROFILE.md roles")
            continue
        bl = [resolve_bullet(b, pool, rep, f"experience/{rid}", all_pool_nums) for b in e.get("bullets") or []]
        out["experience"].append({
            "employer": role.get("employer", ""), "title": e.get("title") or role.get("title", ""),
            "location": role.get("location", ""),
            "dates": f"{fmt_date(role.get('start'))} – {fmt_date(role.get('end'))}",
            "scope": runs(e.get("scope") or role.get("scope") or ""),
            "bullets": [runs(b) for b in bl if b],
        })

    for p in r.get("projects") or []:
        slug = p.get("project")
        proj = projects.get(slug)
        if not proj:
            rep.fail(f"projects: '{slug}' has no doc in 01-Project_Index (frontmatter slug)")
            continue
        bl = [resolve_bullet(b, pool, rep, f"projects/{slug}", all_pool_nums) for b in p.get("bullets") or []]
        tech = p.get("meta", ", ".join(proj.get("tech") or []))
        out["projects"].append({"name": proj.get("name") or slug, "url": proj.get("live") or proj.get("repo") or "",
                                "meta": tech, "bullets": [runs(b) for b in bl if b]})

    edu = r.get("education", "profile")
    out["education"] = [runs(x) for x in (profile.get("education") or [] if edu == "profile" else edu or [])]

    held = held_credentials(ws)
    for c in r.get("credentials") or []:
        if not any(c.lower().startswith(h.lower()) or h.lower() in c.lower() for h in held):
            rep.fail(f"credentials: '{c}' is not under Held in CREDENTIALS.md")
        out["credentials"].append(runs(c))

    cover = None
    cpath = packet / "cover.yml"
    if cpath.exists():
        c = yaml.safe_load(cpath.read_text(encoding="utf-8")) or {}
        if c.get("paragraphs"):
            date = c.get("date") or "auto"
            if date == "auto":
                t = dt.date.today()
                date = f"{t.strftime('%B')} {t.day}, {t.year}"
            for i, para in enumerate(c["paragraphs"]):
                extra = nums(para) - all_pool_nums
                if extra:
                    rep.fail(f"cover paragraph {i + 1}: number(s) {sorted(extra)} appear nowhere in the pool")
            cover = {"kind": "cover", "person": out["person"], "style": style, "date": date,
                     "recipient": c.get("recipient") or {}, "salutation": c.get("salutation", "Dear hiring team,"),
                     "paragraphs": [runs(" ".join(str(p).split())) for p in c["paragraphs"]],
                     "closing": c.get("closing", "Thank you,")}

    for label, data in (("resume", out), ("cover", cover)):
        if data and TOKEN_RE.search(json.dumps(data)):
            rep.fail(f"{label}: unfilled {{{{TOKEN}}}} left: {sorted(set(TOKEN_RE.findall(json.dumps(data))))[:5]}")

    meta = {"ws": ws, "profile": profile, "target": r.get("target") or {},
            "max_pages": int(r.get("max_pages", 1))}
    return out, cover, meta


def to_text(d: dict) -> str:
    """Plain-text resume: for paste-in fields and for keyword checks."""
    t = lambda rs: "".join(x["t"] for x in rs) if isinstance(rs, list) else str(rs)
    p = d["person"]
    lines = [p["name"], p["headline"], " | ".join(x for x in (p["location"], p["phone"], p["email"]) if x),
             " | ".join(l["url"] for l in p["links"]), ""]
    if d["summary"]:
        lines += ["SUMMARY", t(d["summary"]), ""]
    if d["skills"]:
        lines += ["SKILLS"] + [f"{s['label']}: {', '.join(s['items'])}" for s in d["skills"]] + [""]
    if d["experience"]:
        lines.append("EXPERIENCE")
        for e in d["experience"]:
            lines += [f"{e['title']} - {e['employer']} ({e['dates']})", t(e["scope"])] + [f"- {t(b)}" for b in e["bullets"]] + [""]
    if d["projects"]:
        lines.append("PROJECTS")
        for pr in d["projects"]:
            lines += [f"{pr['name']} ({pr['meta']})"] + [f"- {t(b)}" for b in pr["bullets"]] + [""]
    for head, key in (("EDUCATION", "education"), ("CERTIFICATIONS", "credentials")):
        if d[key]:
            lines += [head] + [t(x) for x in d[key]] + [""]
    return "\n".join(l for l in lines if l is not None).strip() + "\n"


def keyword_report(packet: Path, text: str, rep: Report):
    post = packet / "posting.md"
    if not post.exists():
        rep.note("No posting.md in the packet, so no keyword check.")
        return
    kw = frontmatter(post).get("keywords") or {}
    low = text.lower()
    for tier in ("must", "nice"):
        words = kw.get(tier) or []
        if not words:
            continue
        hit = [w for w in words if w.lower() in low]
        miss = [w for w in words if w.lower() not in low]
        rep.note(f"Keywords ({tier}-have): {len(hit)}/{len(words)} on the page."
                 + (f" Missing: {', '.join(miss)}." if miss else ""))
        if tier == "must" and miss:
            rep.warn("Missing must-have keywords. Add them only where a pool bullet backs them; "
                     "otherwise they are gaps, so leave them out and say so in the cover letter.")


# --------------------------------------------------------------------------- typst
def typst_run(kind: str, src: Path, data_rel: str, out: Path | None, query: bool = False):
    cli = shutil.which("typst")
    args = dict(root=str(REPO), font_paths=[str(FONTS)], sys_inputs={"data": data_rel})
    if cli:
        base = ["--root", str(REPO), "--font-path", str(FONTS), "--input", f"data={data_rel}"]
        if query:
            res = subprocess.run([cli, "query", *base, str(src), "<page-count>", "--field", "value", "--one"],
                                 capture_output=True, text=True)
            if res.returncode:
                raise RuntimeError(res.stderr)
            return json.loads(res.stdout)
        res = subprocess.run([cli, "compile", *base, str(src), str(out)], capture_output=True, text=True)
        if res.returncode:
            raise RuntimeError(res.stderr)
        return None
    try:
        import typst  # the pip package bundles the compiler
    except ImportError:
        sys.exit("No Typst found. Run:  pip install -r requirements.txt   (or install the typst CLI)")
    if query:
        return json.loads(typst.query(str(src), "<page-count>", field="value", one=True, **args))
    typst.compile(str(src), output=str(out), **args)
    return None


def render(packet: Path, data: dict, kind: str, stem: str) -> tuple[Path, int]:
    build = packet / ".build"
    build.mkdir(exist_ok=True)
    jpath = build / f"{kind}.json"
    jpath.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    rel = "/" + jpath.resolve().relative_to(REPO).as_posix()
    src = TEMPLATES / f"{kind}.typ"
    outdir = packet / "out"
    outdir.mkdir(exist_ok=True)
    pdf = outdir / f"{stem}_{'Resume' if kind == 'resume' else 'CoverLetter'}.pdf"
    typst_run(kind, src, rel, pdf)
    pages = typst_run(kind, src, rel, None, query=True)
    return pdf, int(pages)


# --------------------------------------------------------------------------- commands
def cmd_check(packet: Path, render_pdfs: bool) -> int:
    packet = packet.resolve()
    try:
        packet.relative_to(REPO)
    except ValueError:
        sys.exit(f"The packet must live inside this repo ({REPO}) so Typst can read it.")
    rep = Report()
    resume, cover, meta = resolve(packet, rep)
    text = to_text(resume)
    (packet / "out").mkdir(exist_ok=True)
    (packet / "out" / "resume.txt").write_text(text, encoding="utf-8")
    keyword_report(packet, text + "\n" + json.dumps(cover or {}), rep)

    built = []
    if render_pdfs and not rep.fails:
        company = meta["target"].get("company") or "Base"
        stem = f"{slugify(resume['person']['name']).title().replace('-', '')}_{slugify(company).title().replace('-', '')}"
        try:
            pdf, pages = render(packet, resume, "resume", stem)
            built.append(pdf)
            if pages > meta["max_pages"]:
                rep.fail(f"resume is {pages} pages; budget is {meta['max_pages']} (set max_pages in resume.yml to change it)")
            else:
                rep.note(f"Resume: {pages} page(s).")
            if cover:
                cpdf, cpages = render(packet, cover, "cover", stem)
                built.append(cpdf)
                if cpages > 1:
                    rep.fail(f"cover letter is {cpages} pages; keep it to one")
        except RuntimeError as e:
            rep.fail(f"Typst failed:\n{e}")

    lines = [f"# Check: {packet.name}", "",
             f"**{'FAIL' if rep.fails else 'PASS'}**  ({len(rep.fails)} fail, {len(rep.warns)} warn)", ""]
    for head, items in (("Fails", rep.fails), ("Warnings", rep.warns), ("Notes", rep.notes)):
        if items:
            lines += [f"## {head}"] + [f"- {i}" for i in items] + [""]
    if built:
        lines += ["## Built"] + [f"- out/{p.name}" for p in built] + ["- out/resume.txt"]
    report = "\n".join(lines) + "\n"
    (packet / "out" / "check.md").write_text(report, encoding="utf-8")
    print(report)
    return 1 if rep.fails else 0


def cmd_new(company: str, role: str, base: str | None, ws: Path) -> int:
    slug = f"{dt.date.today().isoformat()}-{slugify(company)}-{slugify(role)}"
    dest = ws / "03-Building" / slug
    if dest.exists():
        sys.exit(f"{dest} already exists")
    src = (ws / "05-Resume_Library" / "base" / base) if base else (TEMPLATES / "packet")
    if not src.exists():
        sys.exit(f"No base '{base}' in 05-Resume_Library/base/")
    shutil.copytree(src, dest, ignore=shutil.ignore_patterns("out", ".build"))
    for f in dest.glob("*.yml"):
        txt = f.read_text(encoding="utf-8").replace("{{COMPANY}}", company).replace("{{ROLE}}", role)
        if f.name == "resume.yml":  # a base line carries its own target; point it at this job
            txt = re.sub(r"(?m)^(\s*company:).*$", lambda m: f'{m.group(1)} "{company}"', txt, count=1)
            txt = re.sub(r"(?m)^(\s*role:).*$", lambda m: f'{m.group(1)} "{role}"', txt, count=1)
        f.write_text(txt, encoding="utf-8")
    print(dest.relative_to(ws).as_posix())
    return 0


def cmd_pool(ws: Path, tag: str | None, as_json: bool) -> int:
    profile = load_profile(ws)
    pool, roles, projects = load_pool(ws, profile)
    rows = [b for b in pool.values() if not tag or tag in b["tags"]]
    if as_json:
        print(json.dumps(rows, indent=1, ensure_ascii=False))
        return 0
    for b in rows:
        print(f"{b['id']:<24} [{b['owner']}] {{{', '.join(b['tags'])}}}\n    {b['text']}")
    print(f"\n{len(rows)} bullet(s) · {len(roles)} role(s) · {len(projects)} project(s)")
    return 0


def cmd_send(packet: Path, ws: Path) -> int:
    dest = ws / "05-Resume_Library" / "sent" / packet.name
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(packet), str(dest))
    print(dest.relative_to(ws).as_posix())
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    n = sub.add_parser("new", help="start a packet in 03-Building/")
    n.add_argument("company"); n.add_argument("role"); n.add_argument("--base")
    n.add_argument("--ws", default=".", help="workspace folder (default: current)")
    p = sub.add_parser("pool", help="list every bullet you can use")
    p.add_argument("--tag"); p.add_argument("--json", action="store_true"); p.add_argument("--ws", default=".")
    for name in ("build", "check", "send"):
        s = sub.add_parser(name)
        s.add_argument("packet", type=Path)
    a = ap.parse_args()
    if a.cmd == "new":
        return cmd_new(a.company, a.role, a.base, find_workspace(Path(a.ws)))
    if a.cmd == "pool":
        return cmd_pool(find_workspace(Path(a.ws)), a.tag, a.json)
    if a.cmd == "send":
        return cmd_send(a.packet.resolve(), find_workspace(a.packet))
    return cmd_check(a.packet, render_pdfs=(a.cmd == "build"))


if __name__ == "__main__":
    sys.exit(main())
