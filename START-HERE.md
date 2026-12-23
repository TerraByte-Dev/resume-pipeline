# Start here

For the person whose resume this is. Three steps, and only the last one repeats.

## 1. Install

You need Python 3.9 or newer ([python.org](https://www.python.org/downloads/); on Windows, tick
"Add python.exe to PATH"). In a terminal, in this folder:

```bash
python -m pip install -r requirements.txt
python 04-Utilities/scripts/rp.py status
```

On macOS and Linux it may be `python3`. If you'd rather not touch a terminal, open the folder in an
AI that can run commands and say "install what this needs".

Want to see what comes out first? Open the PDFs in `examples/`.

## 2. Get interviewed (once)

**If your AI can open folders,** open this one and say *"Set me up."*

**If you use a chat website,** run `python 04-Utilities/scripts/rp.py brief setup`, paste the contents
of `brief-setup.md` into the chat, and answer the questions. Save its final message as `reply.md` in
this folder and run `python 04-Utilities/scripts/rp.py accept setup reply.md`.

Useful to have nearby: an old resume or your LinkedIn page, dates, certificates, and one or two
paragraphs you've written, so letters can sound like you. "I have nothing written down" is fine.

Be picky here. Everything later is only as good as these answers, and a number you can't defend
will come up in an interview.

## 3. Apply (every time)

**In a folder AI:** *"Apply to this: <link or pasted posting>"*

**In a chat:** save the posting as `job.txt`, then

```bash
python 04-Utilities/scripts/rp.py new "Company" "Job title" --posting job.txt
python 04-Utilities/scripts/rp.py brief 03-Building/<the folder it made>
```

Paste `brief.md` into the chat, save the answer as `reply.md`, and run `accept` with the same folder.

Either way you end up with a folder in `03-Building/`, and in its `out/`:

| File | |
|---|---|
| `..._Resume.pdf`, `..._CoverLetter.pdf` | What you send |
| `resume.txt` | For "paste your resume here" boxes |
| `check.md` | **Read this.** What they asked for and where you prove it, and every reworded line next to your original |

Then read the PDF, top third first, and apply. `05-Resume_Library/00-APPLY-CHEATSHEET.md` has your
answers to the questions every form asks.

## If something goes wrong

- **"FAIL"** in the report means a line says something your records don't. If it's true, add it to your
  records. If it isn't, that's the check doing its job.
- **"Can't read the YAML"** names a file and a line. It's nearly always a colon inside text that isn't
  in "quotes".
- **Anything else:** paste the message to your AI. It has the instructions.
