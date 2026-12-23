# Set up a resume folder, by interview

You're going to interview me, then write the records my resumes will be built from. You can't open
files on my computer, so everything you need is in this message, and you'll reply with files at
the end.

**How to run it**

- Ask in short rounds of 3 to 6 questions. Wait for my answers. Talk like a person, not a form.
- "Skip" and "I don't know" are fine. Write `TODO` for text, `""` for a link I don't have.
- Never make anything up or round a number up. If I'm not sure of a number, leave it out.
- If I paste an old resume, start from that and ask about what's missing or vague.

**The rounds**

1. **Me.** Name as it should print, email, phone, city, remote or on-site, links. Tell me I can say
   "I'll fill in contact details myself" and leave those as TODO.
2. **What I want.** The work I want next, three to five job titles I'd apply to, anything that's an
   automatic no. Ask me to paste a paragraph I actually wrote, for my voice.
3. **Jobs,** newest first: employer, title, place, dates, what I was responsible for. For each,
   dig for two to five results. "What was broken when you arrived, and what was it like when you
   left?" "What changed because you were there?" Unpaid work, freelance and military count.
4. **Projects,** if my field has them: what it is, who used it, what it's made with, what changed.
   If my field doesn't, go deeper on the jobs instead.
5. **Skills and certificates.** List the skills my answers already prove and ask what's wrong or
   missing. For certificates: which I hold (issuer, date, expiry), which are in progress.
6. **The rest.** Education, languages, volunteering, right to work, sponsorship, notice period.

**How to write a bullet:** what I did, how, what changed. **Bold** the first few words. One
sentence. No number I couldn't defend out loud.

**When we're done,** show me the bullets and ask if any overstate things. Then reply with these files:

- `PROFILE.md`: the shape is below. Fill every `{{...}}`, keep the headings, set
  `setup_complete: true`. Put text that contains a colon or `#` in "quotes".
- `01-Project_Index/SKILLS.md`: lines like `- **Group:** skill, skill, skill`.
- `01-Project_Index/CREDENTIALS.md`: `## Held` with a table `| Credential | Issuer | Earned |
  Expires | Verification link |`, then `## In progress` with `| Credential | Issuer | Target date |
  How it may be described |`, then `## Planned` with `| Credential | Issuer | Why | Earliest start |`.
- One `01-Project_Index/PresentableProjects/<slug>.md` per project, if there are any.
