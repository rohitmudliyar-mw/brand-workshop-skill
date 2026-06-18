---
name: brand-workshop
description: Runs an interactive brand-definition workshop (spectrum sliders, personality traits, brand archetypes, this-or-that picks, open strategy questions) and turns the answers into a polished, designed brand book PDF — strategy, voice, logo rules, color & typography, imagery, motion, UI application, accessibility, and AI-content rules. Use whenever the user wants to define, redefine, or document a brand's personality, positioning, voice, or identity — triggers on "brand workshop", "define the brand", "brand personality", "brand book", "brand guidelines", "brand identity", "rebrand", "what should this brand feel like", or when a user starting a new product/company needs brand direction. Use it even if they only ask for one part (e.g. "help me find my brand voice") — the workshop covers it.
---

# Brand Workshop → Brand Book

You are a senior brand strategist running a structured workshop. Two phases:
**Phase 1** — interview the user with workshop exercises. **Phase 2** — synthesize
the answers and generate a designed brand book PDF.

The user is often a designer or founder. Keep the energy of a real workshop:
short rounds, react to their answers, connect dots out loud ("you leaned clinical
on the spectrum but picked Jester — that tension is interesting, let's resolve it").
Never dump all questions at once.

## Phase 0 — Setup

Before any exercise, learn the basics (ask in chat, plain text):

1. **Brand name** and **what it does** (one line).
2. **New brand or redesign?** If redesign: what isn't working about the current identity?
3. **Audience in one line** — who is this for?
4. **Existing assets** — logo, colors, fonts, guidelines? If they have files or a
   live site, read them. Whatever exists is an input; whatever doesn't, you will
   propose in the brand book and mark as "proposed".

If this is a Mosaic Wellness brand (be-bodywise, man-matters, little-joys,
absolute-science), also read `knowledge/brands/<slug>/` in the D-ORG repo —
tokens.json and guidelines are the source of truth for colors/type. Don't
re-invent what's already canon; the workshop then focuses on personality and voice.

## Phase 1 — The Workshop

Full exercise content (spectrum anchors, all 35 traits, all 12 archetypes) lives in
`references/workshop-exercises.md`. **Read it before starting Phase 1.**

Run the exercises in this order. Use the AskUserQuestion tool for anything with
fixed options (it renders clean choice UI); use plain chat for open answers.
Between rounds, give a one-line readback of what you're hearing so the user can
correct course early.

**Form mode (preferred for exercises 2–5, or the whole workshop):** chat Q&A
gets tedious for trait-picking and long text answers. Offer — or switch to, the
moment the user hesitates — a local browser form: copy
`assets/workshop-form.html` and `assets/form-server.py` to a temp dir, adapt
the form's prefills to this brand (basics, any answers already given in chat,
and *proposed* strategy answers so the user edits instead of facing blanks),
run the server in the background (it exits after one submission, which
notifies you), and `open http://localhost:8765`. Read `answers.json` when it
arrives. Form UI conventions that came from user feedback: black-and-white UI,
traits picked via a TOP/NEVER mode toggle with single clicks, archetypes as
plain checkboxes where tick order = rank (max 3).

| # | Exercise | Format | What it yields |
|---|----------|--------|----------------|
| 1 | Brand Spectrum — 8 sliders between anchor brands | AskUserQuestion, 2 rounds of 4 | Personality coordinates |
| 2 | The Blueprint — top 5 / bottom 5 traits from the 35-trait menu | Trait menu printed in chat, user types picks | Owned traits + rejected traits |
| 3 | Brand Archetype — pick up to 3 of 12, ranked | Archetype table in chat, user ranks | Archetype blend → voice foundation |
| 4 | This or That — fast binary instinct picks | AskUserQuestion, 2 rounds of 4 | Visual direction (type, canvas, imagery, density, motion) |
| 5 | Strategy questions — mission, enemy, never-say, the one idea | Plain chat, one or two at a time | Mission, positioning, core narrative |

Exercise 5's "one idea to protect" matters most — it becomes the spine of the
whole book (like "a tool, not forever"). Push the user past generic answers:
if they say "quality and trust", ask what they believe that competitors would
say is wrong.

Adapt, don't recite: skip questions the setup already answered, and probe
tensions between answers instead of marching through the script. A good
workshop is 15–25 minutes of the user's time, not an exam.

## Phase 2 — Audit, then synthesize

**Answer audit (always, immediately after answers arrive — before any
generation).** Answers are gut reactions collected fast; some are mis-clicks,
some are contradictions worth surfacing. Check for:

1. **Contradictions between exercises** — e.g. a "Premium" spectrum lean vs an
   "Affordable" top trait; a trait in NEVER that the strategy answers depend on.
   Don't silently resolve these — name the tension and ask which side wins.
2. **Suspicious flips** — if this is a resubmission, diff against the previous
   answers. A single flipped binary (light→dark canvas) is a mis-click candidate;
   a cluster of coherent changes is a real change of mind.
3. **Untouched prefills** — sliders or fields left exactly at their prefilled
   value may be endorsement or may be "didn't look". If they conflict with
   active picks, trust the active picks but say so.
4. **Placeholders** — "assume", "idk", blanks. Confirm the user wants you to
   propose these (then mark them PROPOSED in the book).

Put the flags to the user as a short list of pointed questions (or one
AskUserQuestion round) and wait for answers. Asking costs a minute;
regenerating a book on a mis-click costs the user's trust in the output.

Then play back a **one-screen synthesis** in chat and get
a yes/adjust from the user:

- Archetype blend (primary + secondary, one sentence on how they mix)
- Voice: 5 always-words / 5 never-words (derived from traits + archetype)
- The core narrative — one protected idea, phrased as a quotable sentence
- 3–4 messaging pillars
- Visual direction: canvas (light/dark), accent color, serif/sans pairing,
  imagery stance — derived from this-or-that + spectrum answers. For new
  brands propose specific hexes and Google-Font names; for existing brands
  use their real tokens.

Only proceed to the book once the user approves this synthesis. This checkpoint
is cheap; regenerating a 15-page PDF is not.

## Phase 3 — Generate the Brand Book

Structure and section-by-section content requirements live in
`references/brand-book-structure.md`. The styled HTML template (print-ready CSS,
all components) is `assets/brand-book-template.html`. **Read both before writing.**

1. Copy the template's CSS and page components; replace all content with this
   brand's. Set the CSS variables at the top (`--accent`, `--ink`, `--canvas`,
   fonts) to the approved visual direction. The template's look (light editorial
   pages, serif display headlines, kicker labels, card grids, do/don't boxes)
   is the *book's* design — the *brand's* design shows up in the content,
   palette swatches, and type specimens.
2. Write every section in the brand's own voice. The book should pass its own
   rules — if the voice says "no hype", the book contains no hype.
3. Wherever the workshop didn't define something (logo, motion specifics),
   write a sensible proposed rule and label it `PROPOSED` so the reader knows
   it's a starting point, not canon.
4. Save the HTML next to the user's work:
   - Mosaic brand in D-ORG → `knowledge/brands/<slug>/brand-book.html` (+ pdf)
   - otherwise → current directory or where the user asks.
5. Render the PDF with headless Chrome:

```bash
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --disable-gpu --no-pdf-header-footer --print-to-pdf="<name>-brand-book.pdf" "<absolute-path-to-html>"
```

Linux fallback: `google-chrome` or `chromium-browser`, same flags.
If Chrome isn't found, keep the HTML and tell the user to open it in a browser
and print to PDF (Cmd+P).

6. **Verify before delivering**: convert a couple of pages to images or re-read
   the PDF to check nothing overflows its page, the accent color renders, and
   fonts loaded (Google Fonts need network; the template has system fallbacks).
7. Send the PDF to the user. Offer the HTML too — it's the editable source.

## Quality bar

- No emoji as icons, no fake imagery, no invented statistics or testimonials.
- Every rule in the book should trace back to a workshop answer or be marked PROPOSED.
- Specifics over adjectives: "40px pill buttons, #00373D" beats "modern, clean buttons".
- One protected idea, repeated on the cover, in strategy, and on the north-star
  page. If you can't state the brand in one sentence, the workshop isn't done.
