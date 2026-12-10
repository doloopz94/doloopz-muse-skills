# deck-design skill

A reusable skill for building polished, Canva-like 16:9 slide decks
from free PPT templates, rebuilding the content natively with editable
text instead of shipping baked-in pictures as the content.

## Source

Catalog: https://github.com/ai-ppt-template/free-ppt-template.git
Commit checked: 79d9ac6a472b4c4cddac056c675fb7e2f33f581d (2026-10-31)
595 free templates, 19 categories, `.pptx` 16:9, CC BY 4.0.
See `references/ATTRIBUTION.md` for the credit line and terms.

## What is inside

- `SKILL.md` — the method. It carries YAML frontmatter (`name` +
  `description`) on purpose, so OpenCode discovers it the same way
  the starter-kit skills do. The Muse descriptor lives in
  `skill.yaml` beside it.
- `skill.yaml` — Muse skill descriptor.
- `references/catalog-index.json` — trimmed catalog (595 entries:
  slug, title, description, category, slide count, colors, tags,
  page URL, direct `.pptx` URL).
- `references/verified-templates.md` — the 3 templates verified by
  rendering on 2026-10-31, with palettes and best-fit notes.
- `references/ATTRIBUTION.md` — license and credit line.
- `templates/` — the 3 verified `.pptx` files, ready to use as
  design reference and image assets.

## The finding that shapes this skill

The catalog templates are image decks: every slide is one full-bleed
picture with its text baked in. There is no editable text to replace.
So the skill's workflow is: pick a template for its look, use its
pictures as cover and section backgrounds, and rebuild every content
slide natively with real text boxes in the template's colors. The
method, the checks, and the attribution rule are all in `SKILL.md`.

## How to use it

- With Muse: the skill is found through skill search ("deck design",
  "presentation", "slide deck"). Ask for a good-looking deck and the
  skill applies.
- With OpenCode or another agent: add this folder to the agent's
  skills directories (for OpenCode, add the folder path to the
  `skills` array in `opencode.json` and restart from the project
  root), then ask the agent to use the `deck-design` skill.
- To use a template beyond the 3 bundled ones: pick it from
  `references/catalog-index.json`, download its single `.pptx`, run
  the verification in `SKILL.md`, and record it in
  `references/verified-templates.md` before building the deck.
