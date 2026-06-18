# Brand Workshop → Brand Book

A Claude Code / Claude skill that runs an interactive brand-definition workshop
(spectrum sliders, personality traits, brand archetypes, this-or-that picks,
strategy questions) and turns the answers into a polished, designed **brand book
PDF** — strategy, voice, logo rules, color & typography, imagery, motion, UI
application, accessibility, and AI-content rules.

## What's inside

```
SKILL.md                         the skill manifest + workshop instructions
references/
  workshop-exercises.md          full exercise content (sliders, traits, archetypes)
  brand-book-structure.md        section-by-section brand book requirements
assets/
  brand-book-template.html       print-ready styled brand book template
  workshop-form.html             optional local browser form for the workshop
  form-server.py                 tiny server that collects the form's answers
```

## Install

Skills live in `~/.claude/skills/<skill-name>/`. To install this one:

```bash
git clone https://github.com/rohitmudliyar-mw/brand-workshop-skill.git ~/.claude/skills/brand-workshop
```

Then start a new Claude Code session and run:

```
/brand-workshop
```

To update later:

```bash
cd ~/.claude/skills/brand-workshop && git pull
```

## Usage

Just invoke `/brand-workshop` (or ask Claude to "run a brand workshop" / "define
the brand"). It will interview you in short rounds, then generate the brand book
PDF. Rendering the PDF uses headless Google Chrome.
