#!/usr/bin/env python3
"""rp.py - the resume pipeline's one tool.

    python 04-Utilities/scripts/rp.py status                     # where am I, what's next?
    python 04-Utilities/scripts/rp.py new "Acme" "Backend Engineer" [--base backend] [--posting job.txt]
    python 04-Utilities/scripts/rp.py match <packet>             # your bullets, ranked for this posting
    python 04-Utilities/scripts/rp.py build <packet>             # check, then render the PDFs
    python 04-Utilities/scripts/rp.py check <packet>             # the check on its own
    python 04-Utilities/scripts/rp.py send  <packet>             # file it in 05-Resume_Library/sent/
    python 04-Utilities/scripts/rp.py pool [--tag x] [--json]    # every bullet you can use

  For an AI that can't open files or run commands (a chat window):
    python 04-Utilities/scripts/rp.py brief <packet|setup>       # one file to paste into any chat
    python 04-Utilities/scripts/rp.py accept <packet|setup> reply.md   # turn its answer into files

(`python3` on macOS/Linux.) Run from anywhere: paths resolve from this file.

THE MODEL
    Everything true about you lives upstream, once:
      PROFILE.md               yaml block: identity, links, roles (+ their bullets), education
      01-Project_Index/**.md   frontmatter: one project per file, with its bullets
    Together those bullets are "the pool". Each bullet has an id.

    A packet is one job: a folder with posting.md, resume.yml and cover.yml. resume.yml selects
    bullets by id, and may reword one with `from: <id>`. This script compares the selection with
    the records, and hands the result to Typst. You never edit layout per job.

    What the check catches, and what it can't, is in 03-Building/CONTEXT.md.

REQUIREMENTS
    pip install -r requirements.txt     (PyYAML, typst, pypdf)
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import shutil
import subprocess
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import claims  # noqa: E402

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("PyYAML is missing. Run:  python -m pip install -r requirements.txt")

REPO = Path(__file__).resolve().parents[2]
TEMPLATES = REPO / "05-Resume_Library" / "templates"
FONTS = TEMPLATES / "fonts"
TOKEN_RE = re.compile(r"\{\{[^}]*\}\}")
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
SECTIONS = ["summary", "skills", "experience", "projects", "education", "credentials", "extras"]
MIN_SIZE = 9.0


# --------------------------------------------------------------------------- loading
def find_workspace(start: Path) -> Path:
    """The nearest folder at or above `start` that holds a PROFILE.md, else this repo."""
    p = start.resolve()
    for cand in [p, *p.parents]:
        if (cand / "PROFILE.md").exists():
            return cand
    return REPO


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig")


def parse_yaml(text: str, where: str) -> dict:
    try:
        data = yaml.safe_load(text)
    except yaml.YAMLError as e:
        mark = getattr(e, "problem_mark", None)
        at = f" (line {mark.line + 1})" if mark else ""
        sys.exit(f"Can't read the YAML in {where}{at}: {getattr(e, 'problem', e)}\n"
                 "Usual cause: a line with a colon or a # in it that isn't in \"quotes\".")
    if data is None:
        return {}
    if not isinstance(data, dict):
        sys.exit(f"{where} should be a list of `key: value` lines")
    return data


FRONT = re.compile(r"(\s*(?:<!--.*?-->\s*)?)---[ \t]*\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n|$)", re.S)


def frontmatter(path: Path) -> dict:
    m = FRONT.match(read(path))
    return parse_yaml(m.group(2), str(path)) if m else {}


def load_profile(ws: Path) -> dict:
    m = re.search(r"```ya?ml\s*\n(.*?)\n```", read(ws / "PROFILE.md"), re.S)
    if not m:
        sys.exit("PROFILE.md has no ```yaml block")
    return parse_yaml(m.group(1), "PROFILE.md")


def section(ws: Path, title: str) -> str:
    """What the person wrote under `## <title>` in PROFILE.md: its > quoted lines if it has any."""
    m = re.search(rf"^## {title}\s*$(.*?)(?=^## |\Z)", read(ws / "PROFILE.md"), re.S | re.M)
    body = re.sub(r"<!--.*?-->", "", m.group(1), flags=re.S) if m else ""
    quoted = [ln for ln in body.splitlines() if ln.startswith(">")]
    lines = [re.sub(r"^>\s?", "", ln) for ln in quoted or body.splitlines()]
    text = "\n".join(lines).strip()
    return "" if TOKEN_RE.search(text) or text == "TODO" else text


def flat(value) -> str:
    """Every value in nested yaml, as one searchable string."""
    if isinstance(value, dict):
        return " . ".join(flat(v) for v in value.values())
    if isinstance(value, (list, tuple)):
        return " . ".join(flat(v) for v in value)
    return "" if value is None else str(value)


class World:
    """Everything the records say, loaded once."""

    def __init__(self, ws: Path):
        self.ws = ws
        self.profile = load_profile(ws)
        self.bullets: dict = {}
        self.roles: dict = {}
        self.projects: dict = {}
        self.owner_text: dict = {}
        for i, r in enumerate(self.profile.get("roles") or []):
            if not isinstance(r, dict) or not r.get("id"):
                sys.exit(f"PROFILE.md: role number {i + 1} has no `id`")
            if r["id"] in self.roles:
                sys.exit(f"PROFILE.md: two roles share the id '{r['id']}'")
            self.roles[r["id"]] = r
            # What a reworded bullet may lean on: the role itself, not its other bullets.
            self.owner_text[r["id"]] = flat({k: v for k, v in r.items() if k != "bullets"})
            for b in r.get("bullets") or []:
                self._add(b, f"PROFILE.md, role {r['id']}", r["id"])
        idx = ws / "01-Project_Index"
        for f in sorted(idx.rglob("*.md")) if idx.exists() else []:
            if f.name.startswith("_") or f.name in ("README.md", "CONTEXT.md"):
                continue
            fm = frontmatter(f)
            slug = fm.get("slug")
            if not slug or slug == "project-slug":
                continue
            if slug in self.projects or slug in self.roles:
                sys.exit(f"Two records share the id '{slug}' ({f.relative_to(ws).as_posix()})")
            fm["_path"] = f.relative_to(ws).as_posix()
            self.projects[slug] = fm
            body = re.sub(r"<!--.*?-->", "", FRONT.sub("", read(f), count=1), flags=re.S)
            facts = {k: v for k, v in fm.items() if k not in ("bullets", "client", "_path")}
            self.owner_text[slug] = flat(facts) + " . " + body
            for b in fm.get("bullets") or []:
                self._add(b, fm["_path"], slug)
        self.skills = skills_list(ws)
        self.held, self.unheld = credentials(ws)
        self.upstream = " . ".join([
            flat({k: v for k, v in self.profile.items() if k not in ("roles", "comp_floor", "comp_ask_range",
                                                                     "target_roles", "style")}),
            section(ws, "Positioning"), *self.owner_text.values(), *(b["text"] for b in self.bullets.values()),
            *(flat(b["also"]) for b in self.bullets.values()), " . ".join(self.skills),
            " . ".join(flat(h) for h in self.held)])

    def _add(self, b, src, owner):
        if not isinstance(b, dict):
            sys.exit(f"{src}: a bullet needs `id:` and `text:` lines, found {b!r}")
        bid, text = b.get("id"), str(b.get("text") or "").strip()
        if not bid or not text:
            return
        if bid in self.bullets:
            sys.exit(f"Duplicate bullet id '{bid}' in {src} and {self.bullets[bid]['src']}")
        self.bullets[bid] = {"id": bid, "text": text, "tags": b.get("tags") or [], "also": b.get("also") or [],
                             "src": src, "owner": owner}


def _rows(text: str, heading: str) -> list[list[str]]:
    m = re.search(rf"^## {heading}[^\n]*$(.*?)(?=^## |\Z)", text, re.S | re.M | re.I)
    rows = [[c.strip() for c in ln.strip().strip("|").split("|")]
            for ln in (m.group(1) if m else "").splitlines() if ln.strip().startswith("|")]
    return [r for r in rows if r[0] and not set(r[0]) <= set("-: ") and r[0] != "Credential" and not r[0].startswith("_(")]


def credentials(ws: Path) -> tuple[list[dict], list[dict]]:
    path = ws / "01-Project_Index" / "CREDENTIALS.md"
    if not path.exists():
        return [], []
    text = read(path)
    held = [{"name": r[0], "issuer": (r + [""] * 4)[1], "earned": (r + [""] * 4)[2], "expires": (r + [""] * 4)[3]}
            for r in _rows(text, "Held")]
    rest = [{"name": r[0], "say": r[3] if len(r) > 3 else ""} for r in _rows(text, "In progress")]
    rest += [{"name": r[0], "say": ""} for r in _rows(text, "Planned")]
    return held, rest


def skills_list(ws: Path) -> list[str]:
    """Every item named in SKILLS.md, split on the separators people actually use."""
    p = ws / "01-Project_Index" / "SKILLS.md"
    out: list[str] = []
    if not p.exists():
        return out
    for line in read(p).splitlines():
        s = line.strip()
        if not s or s[0] in "#>_<" or set(s) <= set("-|: "):
            continue
        s = re.sub(r"^[-*]\s+", "", s).replace("**", "")
        s = re.split(r"\s[-–—]\s", s)[0]  # "Skill - the projects that prove it"
        s = re.sub(r"^[^:,;·|]*:\s", "", s)  # "Languages: Python, SQL"
        out += [x.strip() for x in re.split(r"[,;·|()]", s) if x.strip()]
    return out


# --------------------------------------------------------------------------- helpers
def runs(text: str) -> list[dict]:
    """'**bold** rest' -> [{t:'bold',b:True},{t:' rest',b:False}] (safe for Typst)."""
    parts = re.split(r"(\*\*[^*]+\*\*)", " ".join(str(text).split()))
    return [{"t": p[2:-2], "b": True} if p.startswith("**") else {"t": p, "b": False} for p in parts if p]


def fmt_date(v) -> str:
    if v in (None, "") or str(v).lower() in ("present", "now", "current"):
        return "Present"
    m = re.match(r"(\d{4})-(\d{1,2})", str(v))
    return f"{MONTHS[int(m.group(2)) - 1]} {m.group(1)}" if m and 1 <= int(m.group(2)) <= 12 else str(v)


def slugify(s: str) -> str:
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def pascal(s: str, fallback: str) -> str:
    return "".join(w[:1].upper() + w[1:] for w in slugify(s).split("-")) or fallback


def same(a, b) -> bool:
    return claims.clean(a).lower() == claims.clean(b).lower()


def quote(s) -> str:
    return json.dumps(str(s), ensure_ascii=False)


class Report:
    def __init__(self):
        self.fails, self.warns, self.notes, self.reworded, self.evidence = [], [], [], [], []

    def fail(self, m): self.fails.append(m)
    def warn(self, m): self.warns.append(m)
    def note(self, m): self.notes.append(m)


# --------------------------------------------------------------------------- the posting
class Posting:
    def __init__(self, packet: Path):
        path = packet / "posting.md"
        self.exists = path.exists()
        self.meta = frontmatter(path) if self.exists else {}
        body = read(path) if self.exists else ""
        m = re.search(r"^## Raw posting.*?```[^\n]*\n(.*?)\n```", body, re.S | re.M | re.I)
        self.raw = m.group(1).strip() if m else ""
        kw = self.meta.get("keywords") or {}
        self.must = [str(w) for w in kw.get("must") or []]
        self.nice = [str(w) for w in kw.get("nice") or []]
        self.names = claims.named_terms(self.raw)
        self.company = self.meta.get("company") or ""
        self.vocab = [*self.must, *self.nice, *self.names, *claims.TECH]


# --------------------------------------------------------------------------- resolve + check
# Words a Title Case headline capitalizes that aren't the name of anything.
HEADLINE_WORDS = "experience experienced expertise proven background focus focused specialist professional skilled results building"


def career_years(where: str, text: str, world: World, rep: Report, source: str) -> str:
    """'9 years of experience' is in nobody's bullets, but the job dates can back it. Returns the text without it."""
    starts = [m for m in (re.match(r"(\d{4})(?:-(\d{1,2}))?", str(r.get("start") or "")) for r in world.roles.values()) if m]
    if not starts:
        return text
    y, m = min((int(x[1]), int(x[2] or 1)) for x in starts)
    span = (dt.date.today().year * 12 + dt.date.today().month - y * 12 - m) / 12
    for hit in re.finditer(r"\b(\w+)\+?[\s-]years?\b(?=\s+(?:of|in|as|running|working|leading|managing|building)\b)", text, re.I):
        n = claims.quantities(hit[0])
        if n and n[0]["value"] <= span and claims.new_numbers(hit[0], source)[0]:
            rep.warn(f"{where}: \"{hit[0]}\" fits your job dates overall. Check it's true of what the sentence says")
            text = text.replace(hit[0], "", 1)
    return text


def check_line(where: str, text: str, source: str, world: World, post: Posting, rep: Report,
               also=(), rank_from: str = ""):
    """A line written for this job, against the record it says it came from."""
    allowed = " . ".join([source, *map(str, also)])
    missing, moved = claims.new_numbers(text, source)
    if missing:
        rep.fail(f"{where}: {', '.join(missing)} is not in the source. Use the recorded number or take it out")
    for m in moved:
        rep.warn(f"{where}: \"{m}...\" uses a number the source has, but about something else. Check it")
    names = claims.new_names(text, allowed, post.vocab)
    if names:
        rep.fail(f"{where}: names {', '.join(names)}, which the source doesn't. If it's true, record it upstream "
                 "first (in the bullet, or its `also:` list)")
    soft = [k for k in post.must + post.nice if k not in names and claims.has(k, text) and not claims.has(k, allowed)
            and not any(claims.has(k, n) or claims.has(n, k) for n in names)]
    if soft:
        rep.warn(f"{where}: borrows the posting's words {', '.join(soft)}. Fine if it's the same fact; "
                 "add them to the bullet's `also:` list once you've confirmed that")
    verbs = claims.bigger_verbs(text, source)
    if verbs:
        rep.warn(f"{where}: says \"{', '.join(verbs)}\" and the source doesn't. Is that how it was?")
    for c in world.unheld:
        short = re.sub(r"\s*\(.*?\)", "", c["name"]).strip()
        if short and claims.has(short, text) and not re.search(r"in progress|expected|studying|planned", text, re.I):
            rep.fail(f"{where}: mentions {short}, which CREDENTIALS.md doesn't list as held")


def resolve_bullet(item, owner: str, world: World, post: Posting, rep: Report, where: str):
    if isinstance(item, str):
        src = item
    elif isinstance(item, dict) and item.get("text"):
        src = str(item.get("from") or "")
        if not src:
            rep.fail(f"{where}: a written bullet needs `from: <pool id>`: \"{str(item['text'])[:60]}\"")
            return None
    else:
        rep.fail(f"{where}: can't read bullet {item!r}. Use an id, or `from:` with `text:`")
        return None
    b = world.bullets.get(src)
    if not b:
        rep.fail(f"{where}: '{src}' is not in the pool (see `rp.py pool`)")
        return None
    if b["owner"] != owner:
        rep.fail(f"{where}: '{src}' belongs to {b['owner']}, so it can't be listed under {owner}")
        return None
    rec = world.roles.get(owner) or world.projects.get(owner) or {}
    tech, at = flat(rec.get("tech")), str(rec.get("employer") or rec.get("name") or owner)
    if isinstance(item, str):
        return {"id": src, "text": b["text"], "tech": tech, "at": at, "also": b["also"]}
    text = " ".join(str(item["text"]).split())
    source = b["text"]
    check_line(f"{where} ({src})", text, source, world, post, rep, [world.owner_text[owner], *b["also"]])
    if not same(text, b["text"]):
        rep.reworded.append((src, b["text"], text))
    return {"id": src, "text": text, "tech": tech, "at": at, "also": b["also"]}


def check_credential(c: str, world: World, rep: Report):
    low = claims.clean(c).lower()
    for x in world.unheld:
        if x["say"] and same(x["say"], c):
            return
    for h in sorted(world.held, key=lambda h: -len(h["name"])):
        name = claims.clean(h["name"]).lower()
        if low == name or low.startswith(name):
            extra = set(re.findall(r"[a-z0-9]+", low[len(name):]))
            known = set(re.findall(r"[a-z0-9]+", claims.clean(flat(h)).lower())) | \
                {"earned", "expires", "issued", "by", "valid", "through", "to", *(m.lower() for m in MONTHS)}
            if extra - known:
                rep.fail(f"credentials: '{c}' says more than CREDENTIALS.md does ({', '.join(sorted(extra - known))})")
            m = re.match(r"(\d{4})-(\d{1,2})", h["expires"])
            if m and (int(m[1]), int(m[2])) < (dt.date.today().year, dt.date.today().month):
                rep.fail(f"credentials: '{h['name']}' expired in {h['expires']}")
            return
    rep.fail(f"credentials: '{c}' is not under Held in CREDENTIALS.md")


def person_block(profile: dict, headline) -> dict:
    links = []
    for key, label_key in (("website", "portfolio_domain"), ("github", None), ("linkedin", None)):
        url = str(profile.get(key) or "")
        if url and "{{" not in url and url != "TODO":
            label = profile.get(label_key) if label_key else None
            if not re.match(r"[a-z]+://", url):
                url = "https://" + url
            links.append({"url": url, "label": label or re.sub(r"^https?://(www\.)?", "", url).rstrip("/")})
    get = lambda k: "" if str(profile.get(k) or "") == "TODO" else str(profile.get(k) or "")
    return {"name": get("full_name"), "headline": str(headline) if headline is not None else get("current_title"),
            "location": get("location"), "email": get("email"), "phone": get("phone"), "links": links}


def well_formed(r, rep: Report) -> dict:
    """An AI wrote this file, so expect any shape. Keep what's readable; say plainly what isn't."""
    if not isinstance(r, dict):
        sys.exit("resume.yml should be a list of `name: value` settings. Compare it with 05-Resume_Library/templates/packet/resume.yml")
    r = dict(r)

    def rows(key, kind, like, group=None):
        v = r.get(key)
        v = v if isinstance(v, list) else [] if v in (None, "", "none") else [v]
        good = [x for x in v if isinstance(x, kind) and (not group or isinstance(x.get(group), (list, str, type(None))))]
        if len(good) != len(v):
            rep.fail(f"{key}: can't read part of this list. Write it like `{like}`")
        if group:
            good = [{**x, group: [x[group]] if isinstance(x.get(group), str) else x.get(group) or []} for x in good]
        r[key] = good

    rows("skills", dict, 'skills: [{label: "Data", items: [Postgres, Redis]}]', "items")
    rows("experience", dict, "experience: [{role: role-id, bullets: [bullet-id]}]", "bullets")
    rows("projects", dict, "projects: [{project: project-slug, bullets: [bullet-id]}]", "bullets")
    rows("credentials", str, 'credentials: ["Name as written in CREDENTIALS.md"]')
    rows("extras", str, "extras: [extra-id]")
    rows("order", str, "order: [summary, skills, experience]")
    if r.get("education", "profile") != "profile":
        rows("education", str, "education: profile")
    for key in ("target", "style"):
        if not isinstance(r.get(key) or {}, dict):
            rep.fail(f"{key}: should be a group of settings, like in the template")
            r[key] = {}
    for e in r["experience"] + r["projects"]:
        for key in ("role", "project"):
            if key in e:
                e[key] = str(e[key])
    if not str(r.get("max_pages") or 1).isdigit():
        rep.fail("max_pages: should be a number")
        r["max_pages"] = 1
    return r


def shelve(r: dict, profile: dict) -> dict:
    """Chat models file extras under projects, or wrap them like a job. The text comes from PROFILE.md
    either way, so read the id and put it where it goes."""
    if not isinstance(r, dict):
        return r
    ids = {str(x.get("id")) for x in profile.get("extras") or [] if isinstance(x, dict)}
    found, r = [], dict(r)
    for key in ("projects", "extras"):
        rest = []
        for x in r[key] if isinstance(r.get(key), list) else []:
            hit = x if isinstance(x, str) else next((v for v in x.values() if isinstance(v, str) and v in ids), None) \
                if isinstance(x, dict) else None
            (found if hit in ids else rest).append(hit if hit in ids else x)
        if isinstance(r.get(key), list):
            r[key] = rest
    if found:
        r["extras"] = list(dict.fromkeys(found)) + (r.get("extras") if isinstance(r.get("extras"), list) else [])
    return r


def resolve(packet: Path, rep: Report):
    world = World(find_workspace(packet))
    profile, post = world.profile, Posting(packet)
    rpath = packet / "resume.yml"
    if not rpath.exists():
        sys.exit(f"{rpath} not found. Start a packet with `rp.py new`.")
    r = well_formed(shelve(parse_yaml(read(rpath), str(rpath)), profile), rep)
    style = {**(profile.get("style") or {}), **(r.get("style") or {})}
    target = r.get("target") or {}
    # The company you're writing to is always fair to name.
    everywhere = " . ".join([world.upstream, str(target.get("company") or ""), str(post.company)])
    titles = " . ".join([flat(profile.get("current_title")), *(flat([x.get("title"), x.get("titles")])
                                                              for x in world.roles.values()), section(world.ws, "Positioning")])

    out = {"kind": "resume", "person": person_block(profile, r.get("headline")), "summary": [], "skills": [],
           "experience": [], "projects": [], "education": [], "credentials": [], "extras": [], "style": style}

    for where, text in (("headline", str(r.get("headline") or "")), ("summary", str(r.get("summary") or ""))):
        text = " ".join(text.split())
        if text and not TOKEN_RE.search(text):
            check_line(where, career_years(where, text, world, rep, everywhere), everywhere, world, post, rep,
                       [HEADLINE_WORDS] if where == "headline" else [])
            rank = claims.new_rank(text, titles)
            if rank:
                rep.fail(f"{where}: says \"{', '.join(rank)}\", which none of your recorded titles do")
            stock = claims.cliches(text)
            if stock:
                rep.warn(f"{where}: stock phrase: {', '.join(stock)}")
        if where == "summary" and text:
            out["summary"] = runs(text)

    known = {claims.clean(s).lower() for s in world.skills} | \
            {claims.clean(t).lower() for p in [*world.projects.values(), *world.roles.values()] for t in p.get("tech") or []}
    for row in r.get("skills") or []:
        items = [str(i) for i in row.get("items") or []]
        out["skills"].append({"label": str(row.get("label") or ""), "items": items})
        missing = [i for i in items if claims.clean(i).lower() not in known and not TOKEN_RE.search(i)]
        if missing:
            rep.fail(f"skills: {', '.join(missing)} not in SKILLS.md. Add it there if it's real, or take it out")

    used, lines = set(), []
    for e in r.get("experience") or []:
        rid = e.get("role")
        role = world.roles.get(rid)
        if not role:
            rep.fail(f"experience: role '{rid}' is not in PROFILE.md")
            continue
        used.add(rid)
        bl = [b for b in (resolve_bullet(b, rid, world, post, rep, f"experience/{rid}") for b in e.get("bullets") or []) if b]
        title = str(e.get("title") or role.get("title") or "")
        if e.get("title") and not any(same(title, t) for t in [role.get("title"), *(role.get("titles") or [])]):
            rep.fail(f"experience/{rid}: title '{title}' is not the one in PROFILE.md ('{role.get('title')}'). "
                     "An equivalent title goes in that role's `titles:` list first")
        scope = str(e["scope"] if "scope" in e and e["scope"] is not None else role.get("scope") or "")
        if e.get("scope") and not same(scope, role.get("scope")):
            source = " . ".join([world.owner_text[rid], *(b["text"] for b in world.bullets.values() if b["owner"] == rid)])
            check_line(f"experience/{rid} scope", scope, source, world, post, rep)
            rep.reworded.append((f"{rid} scope", str(role.get("scope") or ""), scope))
        lines += bl
        out["experience"].append({
            "employer": str(role.get("employer") or ""), "title": title, "location": str(role.get("location") or ""),
            "dates": f"{fmt_date(role.get('start'))} – {fmt_date(role.get('end'))}",
            "scope": runs(scope), "bullets": [runs(b["text"]) for b in bl]})
    starts = [str(world.roles[e["role"]].get("start") or "") for e in r.get("experience") or [] if e.get("role") in world.roles]
    if starts != sorted(starts, reverse=True):
        rep.warn("experience: jobs aren't newest first, which is what people expect")
    if len(world.bullets) > 8 and len(lines) + sum(len(p.get("bullets") or []) for p in r.get("projects") or []) >= len(world.bullets):
        rep.warn("This uses every bullet you have. Tailoring is mostly leaving out: cut the ones that answer a different job")
    left = [f"{x.get('employer')} ({fmt_date(x.get('start'))} – {fmt_date(x.get('end'))})"
            for k, x in world.roles.items() if k not in used]
    if left and used:
        rep.note(f"Jobs left off this resume: {'; '.join(left)}. Fine if you mean it; watch for a gap in the dates.")

    for p in r.get("projects") or []:
        slug = p.get("project")
        proj = world.projects.get(slug)
        if not proj:
            rep.fail(f"projects: '{slug}' has no doc in 01-Project_Index")
            continue
        bl = [b for b in (resolve_bullet(b, slug, world, post, rep, f"projects/{slug}") for b in p.get("bullets") or []) if b]
        meta = str(p.get("meta") if p.get("meta") is not None else ", ".join(map(str, proj.get("tech") or [])))
        if p.get("meta"):
            check_line(f"projects/{slug} meta", meta, world.owner_text[slug], world, post, rep)
        lines += bl
        url = proj.get("live") or ("" if proj.get("private") else proj.get("repo")) or ""
        out["projects"].append({"name": str(proj.get("name") or slug), "url": str(url), "meta": meta,
                                "bullets": [runs(b["text"]) for b in bl]})

    edu = r.get("education", "profile")
    listed = [str(x) for x in profile.get("education") or [] if str(x) != "TODO"]
    chosen = listed if edu == "profile" else [str(x) for x in edu or []]
    for x in chosen:
        if not any(same(x, y) for y in listed):
            rep.fail(f"education: '{claims.clean(x)}' is not in PROFILE.md")
    out["education"] = [runs(x) for x in chosen]

    for c in r.get("credentials") or []:
        check_credential(str(c), world, rep)
        out["credentials"].append(runs(str(c)))

    shelf = {x.get("id"): x for x in profile.get("extras") or [] if isinstance(x, dict)}
    for x in r.get("extras") or []:
        if x not in shelf:
            rep.fail(f"extras: '{x}' is not in PROFILE.md's `extras:` list")
            continue
        out["extras"].append({"heading": str(shelf[x].get("heading") or x), "items": [runs(i) for i in shelf[x].get("items") or []]})

    order = [str(s) for s in r.get("order") or []]
    bad = [s for s in order if s not in SECTIONS]
    if bad:
        rep.fail(f"order: unknown section(s) {', '.join(bad)}. Use: {', '.join(SECTIONS)}")
    out["order"] = [s for s in order if s in SECTIONS] + [s for s in SECTIONS if s not in order]

    cover = resolve_cover(packet, out, world, post, target, everywhere, rep)
    for label, data in (("resume", out), ("cover", cover)):
        left = sorted(set(TOKEN_RE.findall(json.dumps(data, ensure_ascii=False)))) if data else []
        if left:
            rep.fail(f"{label}: still to fill in: {', '.join(left[:6])}")
    if not out["person"]["name"] or not out["person"]["email"]:
        rep.fail("PROFILE.md needs a full_name and an email")
    evidence(lines, out, post, world, rep)
    return out, cover, {"world": world, "post": post, "target": target, "max_pages": int(r.get("max_pages") or 1),
                        "fit": r.get("fit", True)}


def resolve_cover(packet, resume, world, post, target, everywhere, rep):
    cpath = packet / "cover.yml"
    if not cpath.exists():
        return None
    c = parse_yaml(read(cpath), str(cpath))
    if not isinstance(c, dict):
        sys.exit("cover.yml should be a list of `name: value` settings, like 05-Resume_Library/templates/packet/cover.yml")
    paras = c.get("paragraphs") or []
    paras = [" ".join(str(p).split()) for p in (re.split(r"\n\s*\n", paras) if isinstance(paras, str) else paras if isinstance(paras, list) else [paras])]
    if not isinstance(c.get("recipient") or {}, dict):
        c["recipient"] = {"name": str(c["recipient"])}
    if not paras:
        return None
    date = c.get("date") or "auto"
    if date == "auto":
        t = dt.date.today()
        date = f"{t.strftime('%B')} {t.day}, {t.year}"
    theirs = " . ".join([post.raw, str(target.get("role") or ""), flat(c.get("recipient")), flat(post.meta.get("research"))])
    whole = " ".join(paras)
    for i, para in enumerate(paras, 1):
        if TOKEN_RE.search(para):
            continue
        plain = re.sub(r"\b(?:30|60|90|thirty|sixty|ninety)[\s-]days?\b", "", para, flags=re.I)
        plain = career_years(f"cover paragraph {i}", plain, world, rep, everywhere)
        missing, _ = claims.new_numbers(plain, everywhere)
        from_them = [m for m in missing if not claims.new_numbers(m, theirs)[0]]
        invented = [m for m in missing if m not in from_them]
        if invented:
            rep.fail(f"cover paragraph {i}: {', '.join(invented)} is in neither your records nor the posting. Use the recorded number or take it out")
        if from_them:
            rep.warn(f"cover paragraph {i}: {', '.join(from_them)} comes from the posting. "
                     "Make sure the sentence is about them, not you")
        names = claims.new_names(para, everywhere, post.vocab)
        strange = claims.new_names(" ".join(names), theirs) if names else []
        strange = [n for n in names if not claims.has(n, theirs)]
        if strange:
            rep.fail(f"cover paragraph {i}: names {', '.join(strange)}, which is in neither your records nor the posting")
        about_them = [n for n in names if n not in strange]
        if about_them:
            rep.warn(f"cover paragraph {i}: {', '.join(about_them)} is in the posting but not in your records. "
                     "Don't let it read as experience")
        for x in world.unheld:
            short = re.sub(r"\s*\(.*?\)", "", x["name"]).strip()
            if short and claims.has(short, para) and not re.search(r"in progress|expected|studying|working toward", para, re.I):
                rep.fail(f"cover paragraph {i}: mentions {short}, which you don't hold yet")
    for line in re.split(r"(?<=[.!?])\s+", whole):
        denies = re.search(r"\b(?:don['’]t have|do not have|haven['’]t (?:used|worked)|not familiar|no experience|never (?:used|worked))\b(.*)", line, re.I)
        have = [k for k in dict.fromkeys([*post.must, *post.nice, *world.skills]) if denies and claims.has(k, denies[1])
                and (any(claims.has(k, x) for x in world.skills) or any(claims.has(k, flat([b["text"], b["also"]])) for b in world.bullets.values()))]
        if have:
            rep.warn(f"cover: says you lack {', '.join(have)}, but your records have it")
    stock = claims.cliches(whole)
    if stock:
        rep.warn(f"cover: stock phrase{'s' if len(stock) > 1 else ''}: {', '.join(stock)}. Say the specific thing instead")
    if post.exists and post.must + post.nice and not any(claims.has(k, whole) for k in post.must + post.nice):
        rep.warn("cover: uses none of the posting's own terms, so it could go to any company")
    words = len(whole.split())
    if words > 400:
        rep.warn(f"cover: {words} words. Under 350 gets read")
    return {"kind": "cover", "person": resume["person"], "style": resume["style"], "date": str(date),
            "recipient": {k: str(v) for k, v in (c.get("recipient") or {}).items() if v},
            "salutation": str(c.get("salutation") or "Dear hiring team,"),
            "paragraphs": [runs(p) for p in paras], "closing": str(c.get("closing") or "Thank you,")}


def evidence(lines: list[dict], out: dict, post: Posting, world: World, rep: Report):
    """For each thing they asked for: which line on this page proves it?"""
    if not post.exists:
        rep.note("No posting.md in the packet, so nothing to compare the resume with.")
        return
    if not post.must + post.nice:
        rep.warn("posting.md has no `keywords:`, so fit can't be measured. Fill in must and nice from the posting")
        return
    skills = " . ".join(i for s in out["skills"] for i in s["items"])
    top = " . ".join([out["person"]["headline"], flat([x["t"] for x in out["summary"]])])
    scopes = " . ".join(claims.clean(flat(e["scope"])) for e in out["experience"])
    page = to_text(out)
    for tier, words in (("must", post.must), ("nice", post.nice)):
        shown = 0
        for w in words:
            proof = [b["id"] for b in lines if claims.has(w, b["text"])]
            also = [b["id"] for b in lines if any(claims.has(w, str(a)) for a in b["also"])]
            used = list(dict.fromkeys(b["at"] for b in lines if claims.has(w, b["tech"])))
            spare = [b["id"] for b in world.bullets.values() if claims.has(w, " . ".join([b["text"], *map(str, b["also"])]))]
            on_page = claims.has(w, page)
            if proof:
                where = ", ".join(proof)
            elif on_page and also:
                where = f"{', '.join(also)} (in other words)"
            elif on_page and used:
                where = f"used at {', '.join(used)}"
            elif claims.has(w, scopes):
                where = "a job's scope line"
            elif claims.has(w, skills):
                where = "skills list only"
            elif on_page or claims.has(w, top):
                where = "mentioned, no bullet"
            elif spare:
                where = f"not on the page, but you can back it: {', '.join(spare)}"
            elif any(claims.has(w, flat(x)) for x in world.profile.get("extras") or []):
                where = "not on the page, but you can back it: `extras:` in PROFILE.md"
            elif any(claims.has(w, x) for x in world.skills):
                where = "not on the page, but you can back it: SKILLS.md"
            else:
                where = "GAP"
            shown += on_page
            rep.evidence.append((w, tier, where))
        if words:
            rep.note(f"Posting terms on the page ({tier}-have): {shown} of {len(words)}.")
    missed = [f"{w} ({where.split(': ')[1]})" for w, t, where in rep.evidence if where.startswith("not on the page")]
    if missed:
        rep.warn(f"You can back these but the page doesn't say them: {', '.join(missed)}")
    gaps = [w for w, t, where in rep.evidence if t == "must" and where == "GAP"]
    if gaps:
        rep.warn(f"Must-haves not on the page: {', '.join(gaps)}. Add one only if a recorded fact backs it; "
                 "otherwise it's an honest gap")
    thin = [w for w, t, where in rep.evidence if t == "must" and where in ("skills list only", "mentioned, no bullet")]
    if thin:
        rep.warn(f"Must-haves claimed without a bullet to prove them: {', '.join(thin)}")
    if post.raw:
        odd = [w for w in post.must + post.nice if not claims.has(w, post.raw)]
        if odd:
            rep.warn(f"Keywords that aren't in the raw posting: {', '.join(odd)}. Copy the posting's exact words")


def to_text(d: dict) -> str:
    """Plain-text resume, for paste-in fields. Same section order as the PDF."""
    t = lambda rs: "".join(x["t"] for x in rs) if isinstance(rs, list) else str(rs)
    p = d["person"]
    lines = [p["name"], p["headline"], " | ".join(x for x in (p["location"], p["phone"], p["email"]) if x),
             " | ".join(l["url"] for l in p["links"]), ""]
    for s in d["order"]:
        if not d[s]:
            continue
        if s == "summary":
            lines += ["SUMMARY", t(d["summary"]), ""]
        elif s == "skills":
            lines += ["SKILLS"] + [f"{x['label']}: {', '.join(x['items'])}" for x in d["skills"]] + [""]
        elif s == "experience":
            lines.append("EXPERIENCE")
            for e in d["experience"]:
                place = f", {e['location']}" if e["location"] else ""
                lines += [f"{e['title']}, {e['employer']}{place} ({e['dates']})"] + ([t(e["scope"])] if e["scope"] else [])
                lines += [f"- {t(b)}" for b in e["bullets"]] + [""]
        elif s == "projects":
            lines.append("PROJECTS")
            for pr in d["projects"]:
                lines += [pr["name"] + (f" ({pr['meta']})" if pr["meta"] else "") + (f" {pr['url']}" if pr["url"] else "")]
                lines += [f"- {t(b)}" for b in pr["bullets"]] + [""]
        elif s == "extras":
            for x in d["extras"]:
                lines += [x["heading"].upper()] + [t(i) for i in x["items"]] + [""]
        else:
            lines += ["EDUCATION" if s == "education" else "CERTIFICATIONS"] + [t(x) for x in d[s]] + [""]
    return "\n".join(lines).strip() + "\n"


# --------------------------------------------------------------------------- typst
def typst_run(src: Path, inputs: dict, out: Path | None):
    """Compile to `out`, or with out=None return the page count and how full the last page is."""
    try:
        import typst  # the pip package bundles the compiler
    except ImportError:
        typst = None
    cli = None if typst else shutil.which("typst")
    if not typst and not cli:
        sys.exit("No Typst found. Run:  python -m pip install -r requirements.txt")
    if typst:
        args = dict(root=str(REPO), font_paths=[str(FONTS)], sys_inputs=inputs)
        if out is None:
            return json.loads(typst.query(str(src), "<extent>", field="value", one=True, **args))
        return typst.compile(str(src), output=str(out), **args)
    base = ["--root", str(REPO), "--font-path", str(FONTS)]
    for k, v in inputs.items():
        base += ["--input", f"{k}={v}"]
    cmd = [cli, "query", *base, str(src), "<extent>", "--field", "value", "--one"] if out is None \
        else [cli, "compile", *base, str(src), str(out)]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    if res.returncode:
        raise RuntimeError(res.stderr)
    return json.loads(res.stdout) if out is None else None


def render(packet: Path, data: dict, kind: str, stem: str, budget: int, fit: bool) -> tuple[Path, dict]:
    """Use the page: the loosest spacing that fits, then tighter, then smaller type (never under 9pt)."""
    build = packet / ".build"
    build.mkdir(exist_ok=True)
    jpath = build / f"{kind}.json"
    src = TEMPLATES / f"{kind}.typ"
    size = float(data["style"].get("size") or (10 if kind == "resume" else 10.5))
    steps = [(size, 1.0)]
    if fit:
        steps = [(size, air) for air in (1.4, 1.2, 1.0, 0.8)]
        while steps[-1][0] - 0.25 >= MIN_SIZE:
            steps.append((steps[-1][0] - 0.25, 0.8))
    for s, air in steps:
        data["style"] = {**data["style"], "size": s, "air": air}
        jpath.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
        inputs = {"data": "/" + jpath.resolve().relative_to(REPO).as_posix()}
        extent = typst_run(src, inputs, None)
        if extent["pages"] <= budget:
            break
    outdir = packet / "out"
    outdir.mkdir(exist_ok=True)
    pdf = outdir / f"{stem}_{'Resume' if kind == 'resume' else 'CoverLetter'}.pdf"
    typst_run(src, inputs, pdf)
    return pdf, {**extent, "size": s, "asked": size}


def check_pdf_text(pdf: Path, data: dict, rep: Report):
    """Read the PDF back the way application software does: is everything there, and in order?"""
    try:
        from pypdf import PdfReader
    except ImportError:
        rep.note("pypdf isn't installed, so the PDF's text wasn't read back.")
        return
    squash = lambda s: re.sub(r"[\s\u00ad]+", "", claims.clean(s)).lower()
    got = squash(" ".join(page.extract_text() or "" for page in PdfReader(str(pdf)).pages))
    want = [data["person"]["name"], data["person"]["email"]]
    text = lambda rs: "".join(x["t"] for x in rs)
    for s in data["order"]:
        if s == "summary" and data[s]:
            want.append(text(data[s]))
        elif s == "skills":
            want += [f"{x['label']}: {', '.join(x['items'])}" if x["label"] else ", ".join(x["items"]) for x in data[s]]
        elif s == "experience":
            for e in data[s]:
                want += [e["title"], e["employer"], e["dates"], *map(text, e["bullets"])]
        elif s == "projects":
            for p in data[s]:
                want += [p["name"], *map(text, p["bullets"])]
        elif s == "extras":
            for x in data[s]:
                want += [x["heading"], *map(text, x["items"])]
        elif data[s]:
            want += map(text, data[s])
    pos, bad = 0, []
    for w in filter(None, want):
        at = got.find(squash(w), pos)
        if at < 0:
            bad.append(w)
        else:
            pos = at + len(squash(w))
    if bad:
        rep.fail(f"The PDF's text doesn't read back in order. First problem: \"{bad[0][:70]}\"")
    else:
        rep.note("Read the PDF's text back: every line is there, in order.")


# --------------------------------------------------------------------------- commands
def packet_dir(p: Path) -> Path:
    for cand in (p, REPO / p):
        if cand.is_dir():
            q = cand.resolve()
            try:
                q.relative_to(REPO)
            except ValueError:
                sys.exit(f"The packet must be inside {REPO} so Typst can read it.")
            return q
    sys.exit(f"No folder {p}")


def cmd_check(packet: Path, render_pdfs: bool) -> int:
    packet = packet_dir(packet)
    rep = Report()
    resume, cover, meta = resolve(packet, rep)
    outdir = packet / "out"
    outdir.mkdir(exist_ok=True)
    (outdir / "resume.txt").write_text(to_text(resume), encoding="utf-8")
    built = []
    if render_pdfs:
        for old in outdir.glob("*.pdf"):  # a failed build must not leave last time's PDF looking current
            old.unlink()
    if render_pdfs and not rep.fails:
        stem = f"{pascal(resume['person']['name'], 'My')}_{pascal(meta['target'].get('company') or packet.name, 'Resume')}"
        try:
            pdf, ext = render(packet, resume, "resume", stem, meta["max_pages"], bool(meta["fit"]))
            if ext["pages"] > meta["max_pages"]:
                rep.fail(f"The resume runs to {ext['pages']} pages even at {ext['size']:g}pt; the budget is "
                         f"{meta['max_pages']}. Cut the weakest bullet, or raise max_pages in resume.yml")
                pdf.unlink()
            else:
                built.append(pdf)
                size = f"{ext['size']:g}pt" + (f" (down from {ext['asked']:g}pt to fit)" if ext["size"] < ext["asked"] else "")
                rep.note(f"Resume: {ext['pages']} page{'s' * (ext['pages'] > 1)}, {size}, last page {ext['full']:.0f}% full.")
                if ext["full"] < (65 if ext["pages"] == 1 else 25):
                    rep.warn(f"The last page is only {ext['full']:.0f}% full. There's room for another bullet that helps")
                check_pdf_text(pdf, resume, rep)
            if cover:
                cpdf, cext = render(packet, cover, "cover", stem, 1, True)
                if cext["pages"] > 1:
                    rep.fail("The cover letter runs past one page. Cut it")
                    cpdf.unlink()
                else:
                    built.append(cpdf)
        except Exception as e:  # typst raises its own error types
            rep.fail(f"Typst failed:\n{e}")

    verdict = "FAIL" if rep.fails else "PASS"
    lines = [f"# Check: {packet.name}", "", f"**{verdict}** ({len(rep.fails)} to fix, {len(rep.warns)} to look at)", ""]
    for head, items in (("Fix these", rep.fails), ("Look at these", rep.warns), ("Notes", rep.notes)):
        if items:
            lines += [f"## {head}"] + [f"- {i}" for i in items] + [""]
    if rep.evidence:
        lines += ["## What they asked for, and where you prove it", "| Posting term | | On your resume |", "|---|---|---|"]
        lines += [f"| {w} | {t} | {where} |" for w, t, where in rep.evidence] + [""]
    if rep.reworded:
        lines += ["## Reworded lines: is each still true?",
                  "A script can't judge meaning. Read each pair."]
        for bid, a, b in rep.reworded:
            lines += ["", f"**{bid}**", f"- on record: {claims.clean(a)}", f"- on resume: {claims.clean(b)}"]
        lines.append("")
    if built:
        lines += ["## Built"] + [f"- out/{p.name}" for p in built] + ["- out/resume.txt"]
    report = "\n".join(lines).rstrip() + "\n"
    (outdir / "check.md").write_text(report, encoding="utf-8")
    print(report)
    return 1 if rep.fails else 0


def cmd_new(company: str, role: str, base: str | None, posting: Path | None, ws: Path) -> int:
    dest = ws / "03-Building" / f"{dt.date.today().isoformat()}-{slugify(company) or 'company'}-{slugify(role) or 'role'}"
    if dest.exists():
        sys.exit(f"{dest} already exists")
    src = (ws / "05-Resume_Library" / "base" / base) if base else (TEMPLATES / "packet")
    if not (src / "resume.yml").exists():
        have = sorted(p.parent.name for p in (ws / "05-Resume_Library" / "base").glob("*/resume.yml"))
        sys.exit(f"No base line '{base}'. You have: {', '.join(have) or 'none yet'}")
    if posting and not posting.exists():
        sys.exit(f"No file {posting}")
    dest.mkdir(parents=True)
    cover = src / "cover.yml" if (src / "cover.yml").exists() else TEMPLATES / "packet" / "cover.yml"
    for name, f in (("resume.yml", src / "resume.yml"), ("cover.yml", cover)):
        txt = read(f).replace('"{{COMPANY}}"', quote(company)).replace('"{{ROLE}}"', quote(role))
        if name == "resume.yml":  # a base line carries its own target; point it at this job
            txt = re.sub(r"(?m)^(\s+company:).*$", lambda m: f"{m.group(1)} {quote(company)}", txt, count=1)
            txt = re.sub(r"(?m)^(\s+role:).*$", lambda m: f"{m.group(1)} {quote(role)}", txt, count=1)
        (dest / name).write_text(txt, encoding="utf-8")
    text = read(posting) if posting else ""
    if FRONT.match(text):  # already normalized by the intake skill
        (dest / "posting.md").write_text(text, encoding="utf-8")
    else:
        t = read(TEMPLATES / "packet" / "posting.md")
        t = t.replace('"{{COMPANY}}"', quote(company)).replace('"{{ROLE}}"', quote(role))
        t = t.replace("{{CAPTURED}}", dt.date.today().isoformat())
        t = t.replace("{{RAW_POSTING}}", text.strip().replace("```", "'''") or "(paste the posting here, untouched)")
        (dest / "posting.md").write_text(t, encoding="utf-8")
    print(dest.relative_to(REPO).as_posix() if REPO in dest.resolve().parents else dest)
    return 0


def cmd_pool(ws: Path, tag: str | None, as_json: bool) -> int:
    w = World(ws)
    rows = [b for b in w.bullets.values() if not tag or tag in b["tags"]]
    if as_json:
        print(json.dumps(rows, indent=1, ensure_ascii=False))
        return 0
    for b in rows:
        print(f"{b['id']:<24} [{b['owner']}] {{{', '.join(map(str, b['tags']))}}}\n    {b['text']}")
    print(f"\n{len(rows)} bullet(s), {len(w.roles)} role(s), {len(w.projects)} project(s)")
    return 0


def rank(world: World, post: Posting) -> list[tuple[float, dict, list[str]]]:
    """Order the pool for one posting: must-have terms first, then nice, then shared wording."""
    wording = claims.content_stems(post.raw)
    scored = []
    for b in world.bullets.values():
        said = " . ".join([b["text"], *map(str, b["also"])])
        near = " . ".join([world.owner_text[b["owner"]], *map(str, b["tags"])])
        score, hits = 0.0, []
        for tier, weight in ((post.must, 3), (post.nice, 1.5)):
            for k in tier:
                if claims.has(k, said):
                    score += weight
                    hits.append(k)
                elif claims.has(k, near):
                    score += weight / 6
        score += 0.15 * len(wording & claims.content_stems(said))
        scored.append((round(score, 2), b, hits))
    return sorted(scored, key=lambda s: -s[0])


def cmd_match(packet: Path) -> int:
    packet = packet_dir(packet)
    world, post = World(find_workspace(packet)), Posting(packet)
    if not post.must + post.nice:
        print("posting.md has no `keywords:` yet, so this ranking only uses shared wording.\n")
    scored = rank(world, post)
    print("Your bullets, most relevant first. This is a starting order, not a verdict: read them.\n")
    for score, b, hits in scored:
        print(f"{score:>5}  {b['id']:<20} {', '.join(hits) or '-'}\n       {claims.clean(b['text'])}")
    print("\nWhat they asked for:")
    for tier, words in (("must", post.must), ("nice", post.nice)):
        for w in words:
            ids = [b["id"] for _, b, hits in scored if w in hits]
            used = [str(r.get("employer") or r.get("name")) for r in [*world.roles.values(), *world.projects.values()]
                    if claims.has(w, flat(r.get("tech")))]
            listed = f"used at {', '.join(used)}" if used else "in SKILLS.md, but no bullet proves it" if any(claims.has(w, s) for s in world.skills) else "GAP: nothing on record"
            print(f"  {tier}  {w:<26} {', '.join(ids) or listed}")
    return 0


def cmd_send(packet: Path) -> int:
    packet = packet_dir(packet)
    ws = find_workspace(packet)
    chk = packet / "out" / "check.md"
    if not chk.exists() or "**PASS**" not in read(chk) or not list((packet / "out").glob("*_Resume.pdf")):
        sys.exit("This packet has no passing build. Run `rp.py build` first.")
    built = chk.stat().st_mtime
    if any((packet / f).exists() and (packet / f).stat().st_mtime > built + 1 for f in ("resume.yml", "cover.yml")):
        sys.exit("The yml changed after the last build. Run `rp.py build` again so the PDF matches.")
    dest = ws / "05-Resume_Library" / "sent" / packet.name
    if dest.exists():
        sys.exit(f"{dest} already exists")
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.rmtree(packet / ".build", ignore_errors=True)
    shutil.move(str(packet), str(dest))
    print(dest.relative_to(ws).as_posix())
    return 0


def cmd_status(ws: Path) -> int:
    print(f"Workspace: {ws}")
    for mod, why in (("typst", "makes the PDFs"), ("pypdf", "reads them back")):
        try:
            __import__(mod)
        except ImportError:
            print(f"  missing: {mod} ({why}). Run: python -m pip install -r requirements.txt")
    world = World(ws)
    left = sorted(set(TOKEN_RE.findall(re.sub(r"(?m)#.*$|<!--.*?-->", "", read(ws / "PROFILE.md")))))
    ready = world.profile.get("setup_complete") is True and not left
    print(f"Setup: {'done' if ready else 'NOT done'}" + (f" ({len(left)} blanks left in PROFILE.md)" if left else ""))
    if not ready:
        if not left:
            print("Every blank is filled. Set `setup_complete: true` in PROFILE.md once the checklist passes.")
        print("Next: follow .agents/skills/setup/SKILL.md\n"
              "      (in a chat with no file access: rp.py brief setup)")
        return 0
    print(f"Pool: {len(world.bullets)} bullets from {len(world.roles)} roles and {len(world.projects)} projects")
    base = sorted(p.parent.name for p in (ws / "05-Resume_Library" / "base").glob("*/resume.yml"))
    print(f"Base lines: {', '.join(base) or 'none yet'}")
    raw = [p.name for p in (ws / "02-Planning+Brainstorming" / "INBOX" / "0-raw").glob("*") if p.is_file() and p.name != "README.md"]
    if raw:
        print(f"Postings waiting for intake: {', '.join(raw)}")
    for p in sorted((ws / "03-Building").glob("*/resume.yml")):
        chk = p.parent / "out" / "check.md"
        text = read(chk) if chk.exists() else ""
        state = "ready to read and send" if "**PASS**" in text else "check found problems" if text else "not built yet"
        print(f"Packet {p.parent.name}: {state}")
    print("Next: give me a job link or a pasted posting (.agents/skills/apply/SKILL.md)")
    return 0


# --------------------------------------------------------------------------- any chat window
REPLY = """## How to reply

Reply with files, nothing else that matters. For each file write a line `FILE: <name>`, then the
whole file in a fenced code block. Example:

FILE: resume.yml
```yaml
headline: "..."
```
"""


def cmd_brief(target: str, ws: Path) -> int:
    if target == "setup":
        steps = read(REPO / "00-Setup" / "CHAT-SETUP.md")
        shapes = "\n\n".join(["## Shape: PROFILE.md", "````markdown\n" + read(REPO / "PROFILE.md").strip() + "\n````",
                              "## Shape: 01-Project_Index/PresentableProjects/<slug>.md",
                              "````markdown\n" + read(REPO / "01-Project_Index" / "_template.md").strip() + "\n````"])
        dest = ws / "brief-setup.md"
        dest.write_text(f"{steps.strip()}\n\n{shapes}\n\n{REPLY}", encoding="utf-8")
        print(f"Wrote {dest}\nPaste it into any AI chat and answer its questions. Save its final answer as reply.md, then:\n"
              "  python 04-Utilities/scripts/rp.py accept setup reply.md")
        return 0
    packet = packet_dir(Path(target))
    world, post = World(find_workspace(packet)), Posting(packet)
    if not post.raw or post.raw.startswith("(paste the posting"):
        sys.exit("Paste the job posting into the bottom of posting.md first.")
    tgt = parse_yaml(read(packet / "resume.yml"), "resume.yml").get("target") or {}
    L = [read(TEMPLATES / "packet" / "brief-rules.md").strip(), "", f"# The job: {tgt.get('role')} at {tgt.get('company')}", "",
         "```", post.raw, "```", ""]
    if post.meta.get("research"):
        L += ["## What we found out about them", "", flat(post.meta["research"]), ""]
    if not post.must + post.nice:
        L += ["No keywords are recorded yet, so also return `FILE: keywords.yml` with two lists, `must:` and `nice:`: the",
              "skills, tools and practices the posting asks for, in its exact words.", ""]
    else:
        L += [f"Must-have terms: {', '.join(post.must)}", f"Nice-to-have terms: {', '.join(post.nice)}", ""]
    L += ["# The person", "", f"Current title: {world.profile.get('current_title')}",
          f"Years of experience: {world.profile.get('years_experience')}", "", section(world.ws, "Positioning"), ""]
    voice = section(world.ws, "Voice")
    if voice:
        L += ["## How they write (copy the sound of this in the letter, not its story)", "", voice, ""]
    owners = {}
    for score, b, hits in rank(world, post):
        owners.setdefault(b["owner"], []).append((score, b, hits))
    L += ["## Roles, newest first, with their bullets (strongest match first)", ""]
    for rid, r in world.roles.items():
        L += [f"### role id `{rid}`: {r.get('title')}, {r.get('employer')} ({fmt_date(r.get('start'))} – {fmt_date(r.get('end'))})"]
        if r.get("titles"):
            L += [f"Titles you may use: {', '.join([str(r.get('title')), *map(str, r['titles'])])}"]
        L += [f"Scope: {r.get('scope')}"] if r.get("scope") else []
        L += [f"- `{b['id']}` {b['text']}" + (f"\n  - other honest words for it, only for rewording: {', '.join(map(str, b['also']))}" if b["also"] else "")
              for _, b, _h in owners.get(rid, [])] + [""]
    if world.projects:
        L += ["## Projects", ""]
        for slug, p in sorted(world.projects.items(), key=lambda kv: -max([s for s, _, _ in owners.get(kv[0], [])] or [0])):
            L += [f"### project id `{slug}`: {p.get('name')} ({', '.join(map(str, p.get('tech') or []))})"]
            L += [f"- `{b['id']}` {b['text']}" for _, b, _h in owners.get(slug, [])] + [""]
    allowed = dict.fromkeys([*world.skills, *(str(t) for p in [*world.projects.values(), *world.roles.values()] for t in p.get("tech") or [])])
    L += ["## Skills you may list (exact spelling, nothing else)", "", ", ".join(allowed), "",
          "## Certifications you may list", "", ", ".join(h["name"] for h in world.held) or "none", ""]
    extras = [x for x in world.profile.get("extras") or [] if isinstance(x, dict)]
    if extras:
        L += ["## Extra sections you may include, by id, like `extras: [%s]`" % extras[0].get("id"), ""] + [f"- `{x.get('id')}` {x.get('heading')}: {flat(x.get('items'))}" for x in extras] + [""]
    chk, retry = packet / "out" / "check.md", []
    if chk.exists() and "**FAIL**" in read(chk):
        retry = ["", "# This is a second attempt", "",
                 "Your files above failed. Change every line named here, then return both files whole.", "", "## Fix these",
                 re.search(r"## Fix these\n(.*?)(?=\n## (?!Look)|\Z)", read(chk), re.S).group(1).strip(), ""]
        L += ["# The last attempt, which failed", "", "```yaml", read(packet / "resume.yml").strip(), "```", ""]
        if (packet / "cover.yml").exists():
            L += ["```yaml", read(packet / "cover.yml").strip(), "```", ""]
    def shape(name):  # comments and settings only give a chat model something to trip on
        text = re.sub(r"(?m)^#.*\n|[ \t]+#.*$", "", read(TEMPLATES / "packet" / name) + "\n")
        text = re.sub(r"(?ms)^(?:target:\n(?:[ ]+.*?\n)+|(?:max_pages|date):.*?\n)", "", text)
        text = text.replace('"{{COMPANY}}"', quote(tgt.get("company") or ""))
        if not world.projects:
            text = re.sub(r"(?ms)^projects:.*?(?=^\w)", "projects: []\n", text)
        return re.sub(r"\n{2,}", "\n", text).strip()

    L += ["# What to return", "", "`resume.yml` and `cover.yml`, in these shapes. Replace every `{{...}}`. Repeat a block for each "
          "job, bullet or skill row you use, and write `[]` for a list you leave empty. A reworded bullet looks like this:", "",
          "```yaml", "      - from: the-bullet-id", '        text: "**The same fact**, in the posting\'s words"', "```", "",
          "resume.yml:", "", "```yaml", shape("resume.yml"), "order: [summary, skills, experience, projects, education, credentials, extras]",
          "```", "", "cover.yml:", "", "```yaml", shape("cover.yml"), "```", "", REPLY, *retry]
    dest = packet / "brief.md"
    dest.write_text("\n".join(L), encoding="utf-8")
    print(f"Wrote {dest}\nIt leaves out your phone, email, address and pay. Paste it into any AI chat, save the answer as\n"
          f"reply.md, then:  python 04-Utilities/scripts/rp.py accept {target} reply.md")
    return 0


def reply_files(text: str) -> dict[str, str]:
    """{'resume.yml': '...'} from an AI's answer. Tolerates **FILE:**, `name`, # headings, and a file
    that has fences of its own: each file runs to the last fence before the next FILE line."""
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.S)  # some models show their drafts
    label = re.compile(r"^[#*\s>-]*FILE:?[*\s]*`?([^\s`*]+)`?[*:\s]*$", re.M | re.I)
    marks, out = list(label.finditer(text)), {}
    for m, nxt in zip(marks, [*marks[1:], None]):
        body = re.search(r"^[ \t]*(`{3,}|~{3,})[^\n]*\n(.*)\n[ \t]*\1[ \t]*$",
                         text[m.end():nxt.start() if nxt else len(text)], re.S | re.M)
        if body:
            out[m.group(1).replace("\\", "/")] = body.group(2).strip("\n") + "\n"
    return out


def cmd_accept(target: str, reply: str, ws: Path) -> int:
    text = sys.stdin.read() if reply == "-" else read(Path(reply))
    files = reply_files(text)
    if not files:
        sys.exit("Found no files in that reply. Each needs a line `FILE: <name>` followed by a fenced code block.")
    if target == "setup":
        root = ws
        ok = re.compile(r"PROFILE\.md|01-Project_Index/(SKILLS|CREDENTIALS|PROJECTS)\.md|"
                        r"01-Project_Index/(PresentableProjects|rawdump)/[a-z0-9][a-z0-9-]*\.md")
    else:
        root = packet_dir(Path(target))
        ok = re.compile(r"(resume|cover|keywords)\.yml")
    done = []
    for name, body in files.items():
        if not ok.fullmatch(name):
            print(f"  skipped {name}: not a file this step may write")
            continue
        if name.endswith(".yml"):
            try:
                data = parse_yaml(body, name)
            except SystemExit as e:
                sys.exit(f"{e}\nNothing was built. Paste this message back into the chat and ask for the file again.")
            if name == "resume.yml" and "target" not in data:  # keep the job this packet is for
                tgt = parse_yaml(read(root / name), name).get("target") or {}
                body = f"target:\n  company: {quote(tgt.get('company') or '')}\n  role: {quote(tgt.get('role') or '')}\n" + body
        if name == "keywords.yml":
            path = root / "posting.md"
            kw = data.get("keywords") or data
            row = lambda k: "[" + ", ".join(quote(w) for w in kw.get(k) or []) + "]"
            block = f"keywords:\n  must: {row('must')}\n  nice: {row('nice')}\n"
            new, n = re.subn(r"(?m)^keywords:.*\n(?:[ \t]+.*\n)*", lambda m: block, read(path), count=1)
            path.write_text(new if n else read(path).replace("---\n", "---\n" + block, 1), encoding="utf-8")
        else:
            path = root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            if path.exists():
                shutil.copy2(path, path.with_name(path.name + ".bak"))
            path.write_text(body, encoding="utf-8")
        done.append(name)
        print(f"  wrote {name}")
    if not done:
        return 1
    if target == "setup":
        return cmd_status(ws)
    code = cmd_check(root, render_pdfs=True)
    if code:
        print("Paste the \"Fix these\" and \"Look at these\" lists back into the same chat and ask for corrected files, or run `brief` again\n"
              "for a fresh chat: it will include them.")
    return code


def main() -> int:
    for stream in (sys.stdout, sys.stderr):  # Windows consoles default to a legacy code page
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    n = sub.add_parser("new", help="start a packet in 03-Building/")
    n.add_argument("company")
    n.add_argument("role")
    n.add_argument("--base", help="start from a base line in 05-Resume_Library/base/")
    n.add_argument("--posting", type=Path, help="the posting: raw text, or a normalized doc from intake")
    p = sub.add_parser("pool", help="list every bullet you can use")
    p.add_argument("--tag")
    p.add_argument("--json", action="store_true")
    s = sub.add_parser("status", help="is setup done, what's in progress, what's next")
    for name, text in (("match", "rank your bullets for this posting"), ("check", "check without building"),
                       ("build", "check, then render the PDFs"), ("send", "file a packet you sent")):
        sub.add_parser(name, help=text).add_argument("packet", type=Path)
    b = sub.add_parser("brief", help="write one file to paste into any AI chat")
    b.add_argument("target", help="a packet folder, or `setup`")
    a = sub.add_parser("accept", help="turn that chat's reply into files, then build")
    a.add_argument("target", help="the same packet folder, or `setup`")
    a.add_argument("reply", help="the saved reply, or - to read it from stdin")
    for x in (n, p, s, b, a):
        x.add_argument("--ws", default=".", help="workspace folder (default: the one you're in)")
    o = ap.parse_args()
    ws = find_workspace(Path(getattr(o, "ws", ".")))
    if o.cmd == "new":
        return cmd_new(o.company, o.role, o.base, o.posting, ws)
    if o.cmd == "pool":
        return cmd_pool(ws, o.tag, o.json)
    if o.cmd == "status":
        return cmd_status(ws)
    if o.cmd == "match":
        return cmd_match(o.packet)
    if o.cmd == "send":
        return cmd_send(o.packet)
    if o.cmd == "brief":
        return cmd_brief(o.target, ws)
    if o.cmd == "accept":
        return cmd_accept(o.target, o.reply, ws)
    return cmd_check(o.packet, render_pdfs=(o.cmd == "build"))


if __name__ == "__main__":
    sys.exit(main())
