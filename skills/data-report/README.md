# data-report skill

A reusable skill for turning data the user supplies into a short,
honest report: 2–5 slides, or a one-page infographic. Every number is
computed from the supplied file and checked against it before
delivery. Nothing is invented to fill a slide.

## What is inside

- `SKILL.md` — the method. It carries YAML frontmatter (`name` +
  `description`) on purpose, so OpenCode discovers it the same way
  the starter-kit and deck-design skills do. The Muse descriptor
  lives in `skill.yaml` beside it.
- `skill.yaml` — Muse skill descriptor.
- `references/chart-guide.md` — which chart fits which shape of data,
  and the rules every chart must follow.
- `scripts/profile_data.py` — reads a CSV or Excel file and prints a
  profile: shape, columns, missing values, numeric summaries, top
  categorical values, and date coverage. Run it before computing
  anything. Needs Python 3 with pandas and openpyxl (both verified
  present on 2026-10-31).

## How to use it

- With Muse: the skill is found through skill search ("data report",
  "laporan data", "infografis data"). Send the data file and say what
  the report must answer.
- With OpenCode or another agent: add this folder to the agent's
  skills directories (for OpenCode, add the folder path to the
  `skills` array in `opencode.json` and restart from the project
  root), then ask the agent to use the `data-report` skill.
- Presentation design follows the `deck-design` skill: varied
  layouts, theme choices (light, dark, soft), and supplied branding
  when the user uploads a template, logo, colors, or fonts.

## Rules that matter most

- The report answers one question per slide, and facts stay separate
  from interpretation.
- Personal data is aggregated by default. Row-level names or
  identifiers appear only when the user explicitly asks for them.
- Data quality problems travel with the report as caveats. Values are
  never fixed silently and gaps are never filled with guesses.
