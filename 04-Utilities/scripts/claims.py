"""claims.py - does this sentence say more than its source does?

Used by rp.py. Nothing in here knows about files or PDFs: text in, problems out.

It compares a written line with the records it came from and looks for the ways a tailored
resume usually drifts: a new number, a number with a different unit, a "tripled", a tool or
client nobody recorded, a bigger verb. It is pattern matching, not understanding. It can't
catch an exaggeration made of ordinary words, which is why rp.py also prints every reworded
line next to its original for a person to read.
"""
from __future__ import annotations

import re
import unicodedata

# ------------------------------------------------------------------------- text basics
STOP = set("""a an and are as at be been but by for from had has have i in into is it its me my no not of on or
our out over so than that the their them then there these they this to up us was we were what when which who with
you your per about after all also any each every how more most new now off only other own same some such through
under until very via where while within without would could should will can do did does""".split())


def clean(text) -> str:
    """Plain text: no **bold**, one kind of dash, quote and space."""
    t = unicodedata.normalize("NFKC", str(text or "")).replace("**", "")
    t = re.sub(r"[‐‑‒–—−]", "-", t).replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", t).strip()


def stem(word: str) -> str:
    w = word.lower().strip("'")
    if w.endswith("'s"):
        w = w[:-2]
    for suffix in ("ings", "ing", "ies", "ed", "es", "s", "e"):
        if w.endswith(suffix) and len(w) - len(suffix) >= 3:
            w = w[: -len(suffix)]
            break
    return w[:-1] if len(w) > 4 and w[-1] == w[-2] else w


def content_stems(text) -> set[str]:
    return {stem(w) for w in re.findall(r"[A-Za-z][A-Za-z'+#]*", clean(text)) if w.lower() not in STOP and len(w) > 2}


# ------------------------------------------------------------------------- finding a term
ALIASES = [
    {"postgres", "postgresql"}, {"kubernetes", "k8s"}, {"javascript", "js"}, {"typescript", "ts"},
    {"go", "golang"}, {"node", "node.js", "nodejs"}, {"react", "react.js", "reactjs"},
    {"aws", "amazon web services"}, {"gcp", "google cloud", "google cloud platform"},
    {"ci/cd", "continuous integration"}, {"machine learning", "ml"}, {"p&l", "profit and loss", "p and l"},
    {"pos", "point of sale", "point-of-sale"}, {"a/b testing", "a/b tests", "ab testing"},
]
# Everyday words that are also product names: only the capitalised form counts as the product.
CASED = set("""go r c excel word access react spark swift rust spring flask ruby express node vue dart scala chef
puppet salt helm argo jest cypress looker slack teams zoom notion asana square toast stripe segment snowflake
sheets outlook oracle sage""".split())


def _pattern(term: str) -> re.Pattern:
    words = re.escape(clean(term)).replace(r"\ ", r"[\s-]").replace(r"\-", r"[\s-]")
    plural = r"(?:s|es)?" if re.search(r"[A-Za-z]$", term) and len(term) > 2 else ""
    if plural and term[-1:] == "s" and term[-2:] not in ("ss", "us", "is"):
        words, plural = words[:-1], "s?"
    cased = term.lower() in CASED or (len(term) <= 3 and term != term.lower())
    return re.compile(r"(?<![A-Za-z0-9])" + words + plural + r"(?![A-Za-z0-9+#])", 0 if cased else re.I)


_cache: dict[str, re.Pattern] = {}


def has(term: str, text: str) -> bool:
    """Whole-word match, plural-tolerant, with a few aliases. `Go` never matches `go` or `Google`."""
    term = clean(term)
    if not term:
        return False
    forms = [term]
    for group in ALIASES:
        if term.lower() in group:
            forms += [t.title() if t in CASED else t for t in group if t != term.lower()]
    text = clean(text)
    for f in forms:
        if f not in _cache:
            _cache[f] = _pattern(f)
        if _cache[f].search(text):
            return True
    return False


# ------------------------------------------------------------------------- numbers
_ONES = dict(zip("two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen "
                 "seventeen eighteen nineteen".split(), range(2, 20)))
_TENS = dict(zip("twenty thirty forty fifty sixty seventy eighty ninety".split(), range(20, 100, 10)))
_UNITS = {"%": "%", "percent": "%", "pct": "%", "x": "x", "×": "x", "times": "x", "fold": "x",
          "ms": "ms", "millisecond": "ms", "s": "s", "sec": "s", "second": "s",
          "min": "min", "minute": "min", "h": "h", "hr": "h", "hour": "h", "day": "day", "week": "week", "wk": "week",
          "month": "month", "mo": "month", "year": "year", "yr": "year"}
_SCALE = {"k": 1e3, "thousand": 1e3, "m": 1e6, "mm": 1e6, "million": 1e6, "b": 1e9, "bn": 1e9, "billion": 1e9,
          "hundred": 1e2}
_QTY = re.compile(
    r"(?P<cur>[$€£])?(?<![A-Za-z0-9.,])(?P<num>\d[\d,]*(?:\.\d+)?)"
    r"(?:[\s-]?(?P<scale>k|K|M|MM|B|bn|hundred|thousand|million|billion)(?![A-Za-z0-9]))?"
    r"\+?(?:[\s-]?(?P<unit>%|×|x(?![A-Za-z])|(?:percent|pct|times|fold|ms|milliseconds?|secs?|seconds?|s|mins?|minutes?|"
    r"hrs?|hours?|h|days?|weeks?|wks?|months?|mos?|years?|yrs?)(?![A-Za-z0-9])))?")
_MULTI = [(re.compile(r"\b(?:doubl(?:e|ed|es|ing)\b(?!-)|twofold\b|twice (?:as|the)\b)", re.I), "doubled"),
          (re.compile(r"\b(?:tripl(?:e|ed|es|ing)|threefold|thrice)\b(?!-)", re.I), "tripled"),
          (re.compile(r"\bquadrupl\w+\b", re.I), "quadrupled"),
          (re.compile(r"\b(?:halv(?:e|ed|es|ing)|half)\b(?!-)", re.I), "halved"),
          (re.compile(r"\btenfold\b", re.I), "tenfold"),
          (re.compile(r"\bdozens\b", re.I), "dozens"), (re.compile(r"\bhundreds\b", re.I), "hundreds"),
          (re.compile(r"\bthousands\b", re.I), "thousands"), (re.compile(r"\bmillions\b", re.I), "millions"),
          (re.compile(r"\bbillions\b", re.I), "billions")]


def _digits(text: str) -> str:
    """'twenty-five staff' -> '25 staff'. 'one' is left alone: it is nearly always just a word."""
    tens, ones = "|".join(_TENS), "|".join(["one", *_ONES])
    val = {**_ONES, "one": 1}
    text = re.sub(rf"\b({tens})-({ones})\b", lambda m: str(_TENS[m[1].lower()] + val[m[2].lower()]), text, flags=re.I)
    text = re.sub(rf"\b({tens})\b", lambda m: str(_TENS[m[1].lower()]), text, flags=re.I)
    text = re.sub(rf"\b({'|'.join(_ONES)})\b", lambda m: str(_ONES[m[1].lower()]), text, flags=re.I)
    text = re.sub(r"\b(?:a |one )?dozen\b", "12", text, flags=re.I)
    return re.sub(r"\b(?:a|one) (hundred|thousand|million|billion)\b", r"1 \1", text, flags=re.I)


def quantities(text) -> list[dict]:
    t = _digits(clean(text))
    found = []
    for m in _QTY.finditer(t):
        value = float(m["num"].replace(",", "").rstrip("."))
        if m["scale"]:
            value *= _SCALE[m["scale"].lower()]
        unit = (m["unit"] or "").lower()
        unit = _UNITS.get(unit) or _UNITS.get(unit.rstrip("s"), unit)
        before, after = re.split(r"[;:.,]\s", t[:m.start()])[-1], re.split(r"[;:.,](?:\s|$)", t[m.end():])[0]
        near = " ".join(before.split()[-6:] + after.split()[:6])  # same clause only
        found.append({"value": value, "unit": unit, "cur": m["cur"] or "", "near": content_stems(near),
                      "shown": m.group(0).strip(), "start": m.start(), "end": m.end(), "text": t})
    for a, b in zip(found, found[1:]):  # "from 3 to 5 days": the 3 is days too
        if not a["unit"] and b["unit"] and re.fullmatch(r"\s*(?:-|to|or|and)\s*", t[a["end"]:b["start"]]):
            a["unit"] = b["unit"]
    return found


def _pairs(found: list[dict]) -> dict[tuple, str]:
    """'from 11 to 3' as one fact, so neither end can be swapped for a number from elsewhere."""
    key = lambda q: (q["value"], q["unit"], q["cur"])
    return {(key(a), key(b)): f"{a['shown']} to {b['shown']}" for a, b in zip(found, found[1:])
            if re.fullmatch(r"\s*(?:-|to)\s*", a["text"][a["end"]:b["start"]])}


def new_numbers(text, source) -> tuple[list[str], list[str]]:
    """(numbers the source doesn't have, numbers it has but about something else)."""
    src, src_text = quantities(source), clean(source)
    missing, moved = [], []
    known = _pairs(src)
    for (a, b), shown in _pairs(quantities(text)).items():
        if (a, b) not in known and any(a in k or b in k for k in known):
            missing.append(shown)
    for q in quantities(text):
        same = [s for s in src if abs(s["value"] - q["value"]) < 1e-9 and s["unit"] == q["unit"]
                and (s["cur"] == q["cur"])]
        if not same:
            missing.append(q["shown"])
        elif not q["unit"] and q["near"] and not any(q["near"] & s["near"] for s in same):
            missing_context = " ".join(q["text"][q["start"]:].split()[:4])
            moved.append(missing_context)
    for rx, word in _MULTI:
        if rx.search(clean(text)) and not rx.search(src_text):
            missing.append(word)
    return missing, moved


# ------------------------------------------------------------------------- named things
TECH = """Kubernetes Docker Terraform Ansible Jenkins AWS Azure GCP Lambda Kafka RabbitMQ Redis Postgres MySQL MongoDB
DynamoDB Cassandra Elasticsearch Snowflake BigQuery Redshift Databricks Spark Hadoop Airflow dbt Python Java
JavaScript TypeScript Go Rust Ruby PHP Scala Kotlin Swift React Angular Vue Svelte Django Flask FastAPI Rails Laravel
Spring GraphQL gRPC PyTorch TensorFlow LangChain OpenAI Anthropic Google Microsoft Amazon Meta Netflix Uber Salesforce
HubSpot Marketo Workday SAP Oracle NetSuite QuickBooks Excel Tableau Looker Figma Photoshop Illustrator AutoCAD
SolidWorks Revit Epic Cerner Jira Asana Notion Shopify WordPress SOC2 HIPAA GDPR PCI""".split()
_TOKEN = re.compile(r"\.?[A-Za-z][A-Za-z0-9+#]*(?:[./&'-][A-Za-z0-9+#]+)*")
_PLAIN_CAPS = set("""i i'd i'm i've i'll monday tuesday wednesday thursday friday saturday sunday january february march
april may june july august september october november december ok q1 q2 q3 q4 am pm""".split())


def _named(tok: str) -> bool:
    return bool(re.search(r"\d", tok) or re.search(r"[a-z.][A-Z]|[A-Z]{2}", tok) or tok[:1].isupper())


def named_terms(text, vocab=()) -> list[str]:
    """Names of tools, companies, certificates and places in a line.

    A capital in mid-sentence is a name. A capital that merely starts a sentence is only a name
    if it is in `vocab` (the posting's own terms, plus a list of common tools).
    """
    raw = unicodedata.normalize("NFKC", str(text or ""))
    # Every bold lead, sentence, clause after a colon or separator starts fresh.
    raw = re.sub(r"\*\*", "", raw)
    out, seen = [], set()
    for m in _TOKEN.finditer(raw):
        tok = re.sub(r"'s$", "", m.group(0).replace("’", "'"))
        if tok.lower() in _PLAIN_CAPS:
            continue
        before = raw[:m.start()].rstrip()
        starts = not before or before[-1] in ".!?:;·|•—–\"“("
        shaped = re.search(r"\d", tok) or re.search(r"[a-z][A-Z]|[A-Z]{2}", tok)
        if not shaped and (not tok[0].isupper() or starts):
            continue
        if tok.lower() not in seen:
            seen.add(tok.lower())
            out.append(tok)
    for v in vocab:
        if v.lower() not in seen and _named(v) and has(v, raw):
            seen.add(v.lower())
            out.append(v)
    return out


def new_names(text, allowed: str, vocab=()) -> list[str]:
    out = []
    for term in named_terms(text, vocab):
        if has(term, allowed):
            continue
        parts = [p for p in re.split(r"[-/&]", term) if p]
        if len(parts) > 1 and all(has(p, allowed) or not _named(p) for p in parts):
            continue
        out.append(term)
    # "Amazon Web Services" and its pieces: keep the longest form only.
    return [t for t in out if not any(t != o and has(t, o) for o in out)]


# ------------------------------------------------------------------------- bigger claims
_OWN = {"led": r"\bled\b", "managed": r"\bmanag(?:ed|es|ing)\b", "owned": r"\bown(?:ed|s|ing)\b",
        "directed": r"\bdirect(?:ed|s|ing)\b", "headed": r"\bheaded\b", "architected": r"\barchitect(?:ed|ing)\b",
        "spearheaded": r"\bspearhead\w*\b", "founded": r"\bfounded\b", "oversaw": r"\boversaw\b|\boverseeing\b",
        "drove": r"\bdrove\b", "single-handedly": r"\bsingle-?handed\w*\b|\bsolely\b"}
_RANK = ["senior", "principal", "director", "manager", "vp", "vice president", "cto", "ceo", "coo", "cfo", "founder",
         "architect", "supervisor"]
# Ordinary words unless they sit in front of a title: "Staff Engineer", "Head of Data".
_RANK_CASED = {"staff": r"\bStaff [A-Z]", "lead": r"\bLead [A-Z]", "head of": r"\bHead of\b", "chief": r"\bChief [A-Z]",
               "executive": r"\bExecutive [A-Z]"}


def bigger_verbs(text, source) -> list[str]:
    t, s = clean(text), clean(source)
    return [w for w, rx in _OWN.items() if re.search(rx, t, re.I) and not re.search(rx, s, re.I)]


def new_rank(text, allowed) -> list[str]:
    t, ok = clean(text), clean(allowed)
    return [r for r in _RANK if re.search(rf"\b{r}\b", t, re.I) and not re.search(rf"\b{r}\b", ok, re.I)] + \
           [r for r, rx in _RANK_CASED.items() if re.search(rx, t) and not re.search(rx, ok)]


CLICHES = ["i am writing to", "i'm writing to", "passionate about", "team player", "results-driven", "results-oriented",
           "proven track record", "detail-oriented", "hard-working", "hardworking", "fast-paced environment",
           "self-starter", "think outside the box", "synergy", "synergies", "leverage my", "perfect fit",
           "dynamic professional", "seasoned professional", "excited to apply", "thrilled to apply",
           "responsible for", "best-in-class", "cutting-edge", "world-class"]


def cliches(text) -> list[str]:
    low = clean(text).lower()
    return [c for c in CLICHES if c in low]
