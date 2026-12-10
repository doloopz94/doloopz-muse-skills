# flyer-ai-image skill

The one-image flyer skill: a banner or flyer generated as a
single AI picture in the ChatGPT/GPT style — brush strokes, food
photography, maroon and cream, striking at first glance. This is
the v3 method from the kedai makanan story flyer, 1152 by 2048,
28 menu items in 6 groups, all checked correct on the first
generation.

## What is inside

- `SKILL.md` — the method. It carries YAML frontmatter (`name` +
  `description`) on purpose, so OpenCode discovers it the same way
  the starter-kit, deck-design, data-report, and photo-edit skills
  do. The Muse descriptor lives in `skill.yaml` beside it.
- `skill.yaml` — Muse skill descriptor.
- `references/prompt-template.md` — the prompt shape that produced
  the proven v3 flyer, with placeholders for a new flyer's facts.
- `references/decision-guide.md` — when to use this skill and when
  to use `flyer-exact` instead. It is the same guide as in
  `flyer-exact`, kept in both folders so either skill stands alone.

## How to use it

- With Muse: the skill is found through skill search ("flyer",
  "banner", "GPT style flyer"). Send the full list of items,
  prices, date, place, and contact, plus the size and any logo
  or colours, and say the flyer should be one AI image.
- With OpenCode or another agent: add this folder to the agent's
  skills directories (for OpenCode, add the folder path to the
  `skills` array in `opencode.json` and restart from the project
  root), then ask the agent to use the `flyer-ai-image` skill.
  The agent also needs an image-generation capability, or the
  skill cannot render the flyer.

## Rules that matter most

- The prompt lists every item and price exactly as the user
  wrote them, and the result is checked word by word before
  delivery. A beautiful flyer with a wrong price is a failed
  flyer.
- The result is a flat picture. Words cannot be edited in place
  afterwards; a revision is a new generation.
- Never invent a price, date, or phone number, and keep the
  user's spelling unless a correction is asked for.

## The other flyer skill

- `flyer-exact` builds the same flyer with text rendered
  natively in code, so every word is exact and revisable. Use it
  for print, for price-critical work, or when the user wants an
  editable version. Do not mix the two methods in one file.
