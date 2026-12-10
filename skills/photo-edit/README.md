# photo-edit skill

A reusable skill for editing a photo the user uploads: one small
instruction-based pass at a time, faces and detail kept intact, and
the result looking natural rather than AI-generated. It was built
2026-10-31 after searching Hugging Face and GitHub for the best
instruction-based image editing models, because pengguna asked for a
good photo editing skill and then tested it on a graduation photo.

## What is inside

- `SKILL.md` — the method. It carries YAML frontmatter (`name` +
  `description`) on purpose, so OpenCode discovers it the same way
  the starter-kit, deck-design, and data-report skills do. The Muse
  descriptor lives in `skill.yaml` beside it.
- `skill.yaml` — Muse skill descriptor.
- `references/models.md` — the models found in the 2026-10-31
  search, with licences, strengths, and limits, and the sources
  each claim came from.

## How to use it

- With Muse: the skill is found through skill search ("photo edit",
  "edit foto"). Send the photo and say what should change, in one
  change per message.
- With OpenCode or another agent: add this folder to the agent's
  skills directories (for OpenCode, add the folder path to the
  `skills` array in `opencode.json` and restart from the project
  root), then ask the agent to use the `photo-edit` skill.
- The built-in Muse image edit is the default for a quick edit in
  chat. The models in `references/models.md` are for when the user
  wants a local, free, or hosted route outside chat.

## Rules that matter most

- One change per pass. Chain short passes instead of one compound
  request, and resume the previous result for the next pass.
- Faces stay unchanged, facial detail stays intact, skin is never
  darkened, and the result must look like a real photo.
- An instruction edit re-synthesizes the image. For an area that
  must stay byte-exact, use a mask or crop and stitch, not words.
- Check the result visually before delivery: faces, skin tone,
  hands, clothing, and text against the source photo.
