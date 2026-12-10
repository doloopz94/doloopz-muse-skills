# flyer-exact skill

The exact-text flyer skill: a banner or flyer whose words are
rendered natively in code, so prices, dates, and phone numbers are
exact and easy to revise. This is the v2 method from the Kedai
RIFKA story flyer, 1080 by 1920, maroon and cream, 28 menu items
in grouped columns with AI food photos and native text.

## What is inside

- `SKILL.md` — the method. It carries YAML frontmatter (`name` +
  `description`) on purpose, so OpenCode discovers it the same way
  the starter-kit, deck-design, data-report, and photo-edit skills
  do. The Muse descriptor lives in `skill.yaml` beside it.
- `skill.yaml` — Muse skill descriptor.
- `references/decision-guide.md` — when to use this skill and when
  to use `flyer-ai-image` instead.

## How to use it

- With Muse: the skill is found through skill search ("flyer",
  "banner", "exact text flyer"). Send the full list of items,
  prices, date, place, and contact, plus the size and any logo
  or colours.
- With OpenCode or another agent: add this folder to the agent's
  skills directories (for OpenCode, add the folder path to the
  `skills` array in `opencode.json` and restart from the project
  root), then ask the agent to use the `flyer-exact` skill.
- Pictures are generated only as art with no text. Every word on
  the flyer is drawn by code and checked against the user's list
  before delivery.

## Rules that matter most

- Never invent a price, date, or phone number. Keep the user's
  spelling for menu names unless a correction is asked for.
- Count every item and check it against the user's list.
- No text is cut off, overlapped, or hidden behind a photo.
- A personal name goes on a class or announcement graphic only
  when the user explicitly asks for it.

## The other flyer skill

- `flyer-ai-image` builds the same flyer as one single
  AI-generated image, painterly and striking, with the text baked
  into the picture. Use it when visual wow for a social story
  matters most and the text can be verified after generation.
  Do not mix the two methods in one file.
