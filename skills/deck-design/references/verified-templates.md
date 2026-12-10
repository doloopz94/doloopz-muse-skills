# Verified templates (checked 2026-10-31)

How they were checked: each `.pptx` was downloaded from its catalog
`pptx_url`, confirmed as a valid zip, slide-counted from
`ppt/slides/slide*.xml`, measured from `ppt/presentation.xml`, and
rendered with LibreOffice headless to PDF. Cover and sample content
pages were looked at as rendered images.

Key finding for all three: every slide is a single full-bleed picture.
All visible text is baked into the picture. There are no native
editable text shapes on the slides. Treat these templates as a visual
design system plus image assets, and rebuild content slides natively
with real text boxes. Never promise the user that template text can be
edited by clicking it.

## 1. ai-product-update-deck

- Title: AI Product Update Deck
- Slides: 10, 16:9 (12191695 x 6858000 EMU)
- Palette: dark navy background, cyan accent
- Cover: "AI Product Update Deck" with a glowing circuit globe and the
  subtitle "Clear briefings for fast-moving technology".
- Content pages seen: agenda list (01-04) and a three-card section
  ("Faster workflows", "Smarter recommendations", "Broader team
  adoption") with a bottom banner line.
- Best for: dark technology and AI topic decks, close in spirit to the
  dark class decks already in use.
- Download: https://cdn.ppttemplate.ai/templates/ai-product-update-deck/v3/ai-product-update-deck.pptx

## 2. ai-innovation-workshop-deck

- Title: AI Innovation Workshop Deck
- Slides: 15, 16:9 (12191695 x 6858000 EMU)
- Palette: purple gradients, dark violet panels, white text
- Cover: "AI Innovation Workshop Deck" with the subtitle "Explore
  ideas, applications, and responsible choices" beside a photo-style
  figure pointing at a network graphic.
- Best for: workshop and seminar decks where a lighter, friendlier
  purple look fits better than a dark tech look.
- Download: https://cdn.ppttemplate.ai/templates/ai-innovation-workshop-deck/v3/ai-innovation-workshop-deck.pptx

## 3. emergency-preparedness-classroom-deck

- Title: Emergency Preparedness Classroom Deck
- Slides: 10, 16:9 (12191695 x 6858000 EMU)
- Palette: navy and light blue-grey, white text, safety icons
- Cover: "Emergency Preparedness Classroom Deck" with the subtitle
  "Teach calm, clear action with visual safety lessons." and three
  safety icons (warning, checklist, first aid).
- Best for: clean, light, instructional classroom decks.
- Download: https://cdn.ppttemplate.ai/templates/emergency-preparedness-classroom-deck/v3/emergency-preparedness-classroom-deck.pptx

## Adding another template

Download one `.pptx` from its catalog `pptx_url` into `templates/`,
run the same checks (zip validity, slide count, 16:9 size, LibreOffice
render, look at the pages), and record the result here before using it
for a user deck. Update the catalog index only from a fresh clone of
the source repo so entries stay in sync with the published catalog.
