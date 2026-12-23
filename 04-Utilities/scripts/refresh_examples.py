#!/usr/bin/env python3
"""Rebuild every example packet and the picture in the README.

Run it after changing the layout, or after changing `full_name` in an example's PROFILE.md.
Needs Pillow as well as the usual requirements:  python -m pip install pillow
"""
import subprocess
import sys
from pathlib import Path

import typst
from PIL import Image

REPO = Path(__file__).resolve().parents[2]
RP = REPO / "04-Utilities" / "scripts" / "rp.py"
TEMPLATES = REPO / "05-Resume_Library" / "templates"

packets = sorted(p.parent for p in (REPO / "examples").glob("*/03-Building/*/resume.yml"))
for p in packets:
    if subprocess.run([sys.executable, str(RP), "build", str(p)], stdout=subprocess.DEVNULL).returncode:
        sys.exit(f"{p} did not pass. See its out/check.md")

shots = []
for p in [p for p in packets if p.parents[1].name == "backend-engineer"][:2]:
    png = p / ".build" / "resume.png"
    typst.compile(str(TEMPLATES / "resume.typ"), output=str(png), format="png", ppi=144, root=str(REPO),
                  font_paths=[str(TEMPLATES / "fonts")],
                  sys_inputs={"data": "/" + (p / ".build" / "resume.json").relative_to(REPO).as_posix()})
    shots.append(Image.open(png).convert("RGB"))
gap, w, h = 40, sum(s.width for s in shots), max(s.height for s in shots)
sheet = Image.new("RGB", (w + gap * (len(shots) + 1), h + gap * 2), "#cbd5e1")
x = gap
for s in shots:
    sheet.paste(s, (x, gap))
    x += s.width + gap
sheet.quantize(64).save(REPO / "docs" / "assets" / "one-person-two-jobs.png", optimize=True)
print(f"Rebuilt {len(packets)} packets and docs/assets/one-person-two-jobs.png")
