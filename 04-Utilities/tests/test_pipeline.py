"""python -m unittest discover 04-Utilities/tests

Every case under Honesty is a way a tailored resume can drift. If one of these passes the check,
the check is broken, whatever the resume looks like.
"""
import io
import re
import shutil
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "04-Utilities" / "scripts"))
import claims  # noqa: E402
import rp  # noqa: E402

SOURCE = "**Cut p95 latency from 1.8 s to 240 ms** with two covering indexes; pages per week fell from 11 to 3"


class Claims(unittest.TestCase):
    def missing(self, text, source=SOURCE):
        return claims.new_numbers(text, source)[0]

    def test_same_numbers_pass_however_they_are_written(self):
        for ok in ("Took p95 from 1.8s to 240ms", "Pages a week went from eleven to three", "Added 2 indexes"):
            self.assertEqual(self.missing(ok), [], ok)
        self.assertEqual(self.missing("4k users", "4,000 users"), [])
        self.assertEqual(self.missing("a two-hour task", "a manual 2-hour task"), [])
        self.assertEqual(self.missing("twelve clinics", "a 12-clinic network"), [])
        self.assertEqual(self.missing("$1.2M saved", "saved $1,200,000"), [])
        self.assertEqual(self.missing("cut 5 percent", "cut 5%"), [])

    def test_new_numbers_fail(self):
        for bad in ("Cut latency 240x", "Pages fell from 11 to 2", "Pages went from 3 to 11", "Tripled throughput", "Halved latency", "240 s",
                    "Thousands of users", "Saved $240", "Cut latency 60%", "twenty engineers"):
            self.assertTrue(self.missing(bad), bad)

    def test_double_counting_is_not_doubling(self):
        self.assertEqual(self.missing("stopped double-counting", "no more double-counting"), [])
        self.assertTrue(self.missing("doubled revenue", "stopped double-counting"))

    def test_number_moved_to_something_else_is_flagged(self):
        _, moved = claims.new_numbers("Hired 11 engineers in Boston", SOURCE)
        self.assertTrue(moved)

    def test_terms_match_whole_words(self):
        self.assertFalse(claims.has("Go", "good going at Google, ready to go"))
        self.assertTrue(claims.has("Go", "wrote it in Go."))
        self.assertFalse(claims.has("C", "C++ and C#"))
        self.assertFalse(claims.has("Java", "JavaScript"))
        self.assertTrue(claims.has("event pipelines", "one event pipeline"))
        self.assertTrue(claims.has("PostgreSQL", "a Postgres table"))
        self.assertTrue(claims.has("C++", "in C++, mostly"))
        self.assertTrue(claims.has("P&L", "owned the P&L"))

    def test_names(self):
        new = lambda t: claims.new_names(t, SOURCE, ["Kubernetes"])
        self.assertEqual(new("Cut p95 latency. Added indexes."), [])
        self.assertEqual(new("Cut latency for Google"), ["Google"])
        self.assertEqual(new("**Kubernetes operators** that cut latency"), ["Kubernetes"])
        self.assertEqual(new("Cut p99 latency"), ["p99"])


class Workspace(unittest.TestCase):
    """Runs against a throwaway copy of an example, inside the repo so Typst can read it."""
    example = "backend-engineer"
    packet_glob = "*acme*"

    def setUp(self):
        self.ws = REPO / ".build" / "test-ws"
        shutil.rmtree(self.ws, ignore_errors=True)
        shutil.copytree(REPO / "examples" / self.example, self.ws)
        self.packet = next((self.ws / "03-Building").glob(self.packet_glob))
        self.addCleanup(shutil.rmtree, self.ws, True)

    def edit(self, name, change):
        path = self.packet / name
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        change(data)
        path.write_text(yaml.safe_dump(data, allow_unicode=True, sort_keys=False), encoding="utf-8")

    def profile(self, old, new):
        path = self.ws / "PROFILE.md"
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new), encoding="utf-8")

    def run_check(self, build=False):
        with redirect_stdout(io.StringIO()) as out:
            code = rp.cmd_check(self.packet, build)
        return code, out.getvalue()

    def assertStops(self, *words, build=False):
        code, out = self.run_check(build)
        fixes = re.search(r"## Fix these\n(.*?)(?=\n## |\Z)", out, re.S)
        self.assertEqual(code, 1, "should have been stopped:\n" + out)
        for w in words:
            self.assertIn(w, fixes.group(1))

    def assertFlags(self, *words):
        code, out = self.run_check()
        self.assertEqual(code, 0, out)
        for w in words:
            self.assertIn(w, re.search(r"## Look at these\n(.*?)(?=\n## |\Z)", out, re.S).group(1))


def bullets(d, i=0):
    return d["experience"][i]["bullets"]


class Honesty(Workspace):
    def reword(self, src, text):
        self.edit("resume.yml", lambda d: bullets(d).append({"from": src, "text": text}))

    def test_untouched_example_passes(self):
        self.assertEqual(self.run_check()[0], 0)

    def test_invented_tool(self):
        self.reword("nw-mentor", "**Mentored two junior engineers** on Kubernetes operators")
        self.assertStops("Kubernetes")

    def test_invented_client(self):
        self.reword("nw-mentor", "**Mentored two junior engineers** on a project for Google")
        self.assertStops("Google")

    def test_invented_number_word(self):
        self.reword("nw-mentor", "**Mentored two junior engineers** and tripled uptime")
        self.assertStops("tripled")

    def test_number_with_another_unit(self):
        self.edit("resume.yml", lambda d: d.update(summary="Backend engineer who made pages 240x faster."))
        self.assertStops("240x")

    def test_invented_skill(self):
        self.edit("resume.yml", lambda d: d["skills"][0]["items"].extend(["Kubernetes", "C"]))
        self.assertStops("Kubernetes", "C")

    def test_stretched_credential(self):
        self.edit("resume.yml", lambda d: d.update(credentials=[
            "AWS Certified Developer – Associate and Solutions Architect Professional"]))
        self.assertStops("architect", "professional")

    def test_credential_in_progress(self):
        self.edit("resume.yml", lambda d: d.update(credentials=["CKA (Certified Kubernetes Administrator)"]))
        self.assertStops("CKA")
        self.edit("resume.yml", lambda d: d.update(credentials=["CKA (in progress, expected April 2027)"]))
        self.assertEqual(self.run_check()[0], 0)

    def test_expired_credential(self):
        path = self.ws / "01-Project_Index" / "CREDENTIALS.md"
        path.write_text(path.read_text(encoding="utf-8").replace("2027-05", "2020-05"), encoding="utf-8")
        self.assertStops("expired")

    def test_title_and_scope(self):
        self.edit("resume.yml", lambda d: d["experience"][0].update(title="VP Engineering", scope="Led 500 engineers"))
        self.assertStops("VP Engineering", "500")

    def test_confirmed_title_is_fine(self):
        self.edit("resume.yml", lambda d: d["experience"][0].update(title="Backend Engineer"))
        self.assertEqual(self.run_check()[0], 0)

    def test_headline_rank(self):
        self.edit("resume.yml", lambda d: d.update(headline="Principal Backend Engineer"))
        self.assertStops("principal")

    def test_bullet_under_the_wrong_job(self):
        self.edit("resume.yml", lambda d: bullets(d, 1).append("nw-pg"))
        self.assertStops("nw-pg")

    def test_invented_degree(self):
        self.edit("resume.yml", lambda d: d.update(education=["PhD, MIT, 2020"]))
        self.assertStops("PhD")

    def test_untraced_bullet(self):
        self.edit("resume.yml", lambda d: bullets(d).append({"text": "Did a thing"}))
        self.assertStops("from:")

    def test_letter(self):
        self.edit("cover.yml", lambda d: d["paragraphs"].append("I also ran 900 servers at Netflix."))
        self.assertStops("900", "Netflix")

    def test_letter_quoting_the_posting_is_flagged(self):
        self.edit("cover.yml", lambda d: d["paragraphs"].append("Your 4,000 robots are the interesting part."))
        self.assertFlags("4,000")

    def test_bigger_verb_is_flagged(self):
        self.reword("nw-mentor", "**Led two junior engineers** through their first production launches")
        self.assertFlags("led")

    def test_borrowed_word_is_flagged_until_confirmed(self):
        self.reword("nw-ingest", "**Rebuilt carrier ingest** with observability built in")
        self.assertFlags("observability")

    def test_keyword_only_in_the_letter_does_not_count(self):
        self.edit("cover.yml", lambda d: d["paragraphs"].append("I have not used Kubernetes in production."))
        _, out = self.run_check()
        self.assertIn("| Kubernetes | nice | GAP |", out)

    def test_leftover_blank(self):
        self.edit("resume.yml", lambda d: d.update(headline="{{HEADLINE}}"))
        self.assertStops("{{HEADLINE}}")


class Building(Workspace):
    def test_every_example_builds(self):
        for p in sorted((REPO / "examples").glob("*/03-Building/*/")):
            ws = REPO / ".build" / "test-ws"
            shutil.rmtree(ws, ignore_errors=True)
            shutil.copytree(p.parents[1], ws)
            self.packet = ws / "03-Building" / p.name
            code, out = self.run_check(build=True)
            self.assertEqual(code, 0, out)
            self.assertIn("every line is there, in order", out)
            self.assertEqual(len(list((self.packet / "out").glob("*.pdf"))), 2)

    def test_accents_a4_and_special_characters(self):
        self.profile('full_name: "Nathan Reed"', 'full_name: "Façade Ñandú-Café"')
        self.edit("resume.yml", lambda d: d.update(style={"paper": "a4"}, headline="Backend Engineer *#$_@ <b>"))
        code, out = self.run_check(build=True)
        self.assertEqual(code, 0, out)
        self.assertIn("FacadeNanduCafe_AcmeRobotics_Resume.pdf", out)

    def test_long_resume_shrinks_then_fails_and_leaves_no_stale_pdf(self):
        self.run_check(build=True)
        self.edit("resume.yml", lambda d: bullets(d).extend(["nw-pg"] * 8))
        code, out = self.run_check(build=True)
        self.assertEqual(code, 0, out)
        self.assertRegex(out, r"9(\.\d+)?pt \(down from 10pt")
        self.edit("resume.yml", lambda d: bullets(d).extend(["nw-pg"] * 40))
        self.assertStops("pages", build=True)
        self.assertFalse(list((self.packet / "out").glob("*_Resume.pdf")))
        self.edit("resume.yml", lambda d: d.update(max_pages=3))
        self.assertEqual(self.run_check(build=True)[0], 0)

    def test_new_from_base_keeps_a_letter_and_the_posting(self):
        base = self.ws / "05-Resume_Library" / "base" / "backend"
        base.mkdir(parents=True)
        shutil.copy(self.packet / "resume.yml", base)
        job = self.ws / "job.txt"
        job.write_text('We need "Python": now', encoding="utf-8")
        with redirect_stdout(io.StringIO()):
            rp.cmd_new('Bob\'s "Best" Burgers: East', "Cook #1", "backend", job, self.ws)
        made = next(p for p in (self.ws / "03-Building").iterdir() if "burgers" in p.name)
        target = yaml.safe_load((made / "resume.yml").read_text(encoding="utf-8"))["target"]
        self.assertEqual(target, {"company": 'Bob\'s "Best" Burgers: East', "role": "Cook #1"})
        self.assertTrue((made / "cover.yml").exists())
        self.assertEqual(rp.Posting(made).raw, 'We need "Python": now')
        self.assertEqual(rp.Posting(made).company, 'Bob\'s "Best" Burgers: East')

    def test_send(self):
        shutil.rmtree(self.packet / "out")
        with self.assertRaises(SystemExit):
            rp.cmd_send(self.packet)
        self.run_check(build=True)
        with redirect_stdout(io.StringIO()):
            rp.cmd_send(self.packet)
        self.assertTrue((self.ws / "05-Resume_Library" / "sent" / self.packet.name / "resume.yml").exists())


class AnyChat(Workspace):
    def brief(self, target):
        with redirect_stdout(io.StringIO()):
            rp.cmd_brief(target, self.ws)

    def test_brief_keeps_private_things_out(self):
        self.brief(str(self.packet))
        text = (self.packet / "brief.md").read_text(encoding="utf-8")
        for private in ("555", "nreed@", "$135k", "Denver", "Nathan Reed"):
            self.assertNotIn(private, text)
        for needed in ("nw-ingest", "4,000", "Postgres", "FILE: resume.yml", "lying"):
            self.assertIn(needed, text)

    def test_reply_becomes_files_and_builds(self):
        resume = (self.packet / "resume.yml").read_text(encoding="utf-8")
        cover = (self.packet / "cover.yml").read_text(encoding="utf-8")
        reply = self.ws / "reply.md"
        reply.write_text(f"Sure! Here you go.\n\n**FILE: resume.yml**\n```yaml\n{resume}```\n\n### FILE: `cover.yml`\n\n"
                         f"```\n{cover}```\nFILE: keywords.yml\n```yaml\nmust: [Python]\nnice: [Go]\n```\n"
                         "FILE: ../../PROFILE.md\n```\nowned\n```\nFILE: posting.md\n```\nowned\n```\n", encoding="utf-8")
        before = (self.ws / "PROFILE.md").read_text(encoding="utf-8")
        with redirect_stdout(io.StringIO()) as out:
            self.assertEqual(rp.cmd_accept(str(self.packet), str(reply), self.ws), 0, out.getvalue())
        self.assertEqual((self.ws / "PROFILE.md").read_text(encoding="utf-8"), before)
        self.assertEqual(out.getvalue().count("skipped"), 2)
        self.assertEqual(rp.Posting(self.packet).must, ["Python"])
        self.assertIn("4,000", rp.Posting(self.packet).raw)

    def test_letter_that_denies_a_real_skill_is_flagged(self):
        path = self.packet / "cover.yml"
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        for text, flagged in (("I don't have experience with TypeScript or Kubernetes.", True), ("I don't have Kubernetes yet.", False)):
            path.write_text(yaml.safe_dump({**data, "paragraphs": [text]}), encoding="utf-8")
            rep = rp.Report()
            rp.resolve(self.packet, rep)
            self.assertEqual(any("says you lack TypeScript" in w for w in rep.warns), flagged, rep.warns)

    def test_extras_filed_in_the_wrong_place_still_land(self):
        profile = {"extras": [{"id": "languages"}, {"id": "volunteering"}]}
        got = rp.shelve({"projects": [{"project": "volunteering", "bullets": ["volunteering"]}, {"project": "real"}],
                         "extras": [{"project": "languages"}, "unknown"]}, profile)
        self.assertEqual(got["projects"], [{"project": "real"}])
        self.assertEqual(got["extras"], ["volunteering", "languages", "unknown"])

    def test_years_of_experience_come_from_the_job_dates(self):
        path = self.packet / "resume.yml"
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        for text, ok in (("Engineer with 7 years of experience.", True), ("Engineer with 25 years of experience.", False),
                         ("Cut costs over 7 years.", False)):
            path.write_text(yaml.safe_dump({**data, "summary": text}), encoding="utf-8")
            rep = rp.Report()
            rp.resolve(self.packet, rep)
            self.assertEqual(not [f for f in rep.fails if f.startswith("summary")], ok, text)

    def test_any_shape_an_ai_writes_gets_an_answer_not_a_crash(self):
        path, cover = self.packet / "resume.yml", self.packet / "cover.yml"
        good, letter = (yaml.safe_load(p.read_text(encoding="utf-8")) for p in (path, cover))
        junk = [None, "text", 7, ["x"], [None], [7], {"a": 1}, [{"a": 1}], [{"project": "x", "bullets": ["y"]}],
                [{"role": ["x"], "bullets": 3}], [{"project": "queuewatch", "bullets": [{"from": ["q"], "text": "t"}]}],
                [{"label": "L", "items": "Python"}]]
        for file, data in ((path, good), (cover, letter)):
            for key in data:
                for bad in junk:
                    file.write_text(yaml.safe_dump({**data, key: bad}), encoding="utf-8")
                    with self.subTest(key=key, value=bad), redirect_stdout(io.StringIO()):
                        rp.cmd_check(self.packet, render_pdfs=False)
            file.write_text(yaml.safe_dump(data), encoding="utf-8")

    def test_setup_reply_with_fences_inside_a_file(self):
        want = {n: (self.ws / n).read_text(encoding="utf-8") for n in (
            "PROFILE.md", "01-Project_Index/SKILLS.md", "01-Project_Index/PresentableProjects/ledgerline.md")}
        fresh = REPO / ".build" / "test-fresh"
        shutil.rmtree(fresh, ignore_errors=True)
        self.addCleanup(shutil.rmtree, fresh, True)
        fresh.mkdir(parents=True)
        shutil.copy(REPO / "PROFILE.md", fresh)
        reply = fresh / "reply.md"
        reply.write_text("Done.\n" + "\n".join(f"FILE: {n}\n```markdown\n{t}```\n" for n, t in want.items()) +
                         "FILE: 04-Utilities/scripts/rp.py\n```\nimport os\n```\n", encoding="utf-8")
        with redirect_stdout(io.StringIO()) as out:
            rp.cmd_accept("setup", str(reply), fresh)
        for n, t in want.items():
            self.assertEqual((fresh / n).read_text(encoding="utf-8").strip(), t.strip())
        self.assertIn("Setup: done", out.getvalue())
        self.assertFalse((fresh / "04-Utilities").exists())

    def test_failed_answer_goes_into_the_next_brief(self):
        self.edit("resume.yml", lambda d: d.update(headline="Principal Engineer"))
        self.run_check()
        self.brief(str(self.packet))
        self.assertRegex((self.packet / "brief.md").read_text(encoding="utf-8"), r"(?s)second attempt.*Fix these\n- headline.*principal")


class Kit(unittest.TestCase):
    """The empty kit itself, as a stranger gets it."""

    def test_status_on_a_fresh_copy(self):
        with redirect_stdout(io.StringIO()) as out:
            rp.cmd_status(REPO)
        self.assertIn("Setup:", out.getvalue())

    def test_claude_pointers_match_the_playbooks(self):
        front = lambda p: rp.frontmatter(p)
        real = {p.parent.name: front(p) for p in (REPO / ".agents" / "skills").glob("*/SKILL.md")}
        stubs = {p.parent.name: front(p) for p in (REPO / ".claude" / "skills").glob("*/SKILL.md")}
        self.assertEqual(real, stubs)
        for name, meta in real.items():
            self.assertEqual(meta["name"], name)
            self.assertLessEqual(len(meta["description"]), 1024)

    def test_agents_md_fits_the_smallest_reader(self):
        self.assertLess(len((REPO / "AGENTS.md").read_text(encoding="utf-8")), 6000)  # Windsurf's limit per file

    def test_paths_in_the_docs_exist(self):
        docs = [REPO / "AGENTS.md", REPO / "README.md", REPO / "START-HERE.md", *(REPO / ".agents").rglob("*.md"),
                *(p for d in REPO.glob("0*-*") for p in d.rglob("CONTEXT.md"))]
        made_later = ("reply.md", "brief.md", "brief-setup.md", "check.md", "posting.md", "resume.yml", "cover.yml")
        for doc in docs:
            for path in re.findall(r"`((?:\.\./)*[\w.+-]+(?:/[\w.+-]+)+)`", doc.read_text(encoding="utf-8")):
                if path.endswith(made_later) or "example" in path and "/" not in path:
                    continue
                if not path.startswith(("..", "0", ".agents", ".claude", "examples", "docs")):
                    continue
                self.assertTrue((doc.parent / path).exists() or (REPO / path).exists(), f"{doc.name} mentions {path}")


if __name__ == "__main__":
    unittest.main()
