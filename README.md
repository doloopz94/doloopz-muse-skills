# Doloopz Muse Skills — Agent Skills for Creators & Academics 🇮🇩

🇬🇧 **English** · 🇮🇩 [Bahasa Indonesia](README.id.md)

> **Your AI agent is smart, but without skills it only talks.**
> This repo is a collection of ready-to-use skills for [Muse](https://muse.ai) — the personal AI assistant that actually *gets work done*: cutting viral news statements into Reels, polishing thesis prose, verifying journal rankings, and building slide decks that don't look "AI-generated".

These skills were born from real daily use: posting Facebook/Instagram content every day, supervising undergraduate theses, teaching practicum classes, and running university office work. No theory — every skill here has been used, corrected, and sharpened against real results. The angle is distinctly Indonesian: the language, Sinta journal rankings, thesis formats, and the rhythm of local creators.

## ⚡ Install (5 minutes)

A Muse skill is a folder containing a `SKILL.md` (plus supporting files) placed in your Muse workspace. Once installed, Muse automatically knows when to use it.

1. **Clone this repo** (or download the ZIP from the green *Code* button):
   ```bash
   git clone https://github.com/doloopz94/doloopz-muse-skills.git
   ```
2. **Copy the skills you want** into your Muse custom-skills folder:
   ```bash
   mkdir -p ~/workspace/custom-skills
   cp -r doloopz-muse-skills/skills/autoclipper_aman ~/workspace/custom-skills/
   ```
   Want them all? `cp -r doloopz-muse-skills/skills/* ~/workspace/custom-skills/`
3. **Start a new chat in Muse** and ask for the task as usual — or name the skill directly:
   > "Use the autoclipper_aman skill to cut the most viral statement from this news video into a 45-second Reel."
4. **Make it yours.** These skills encode their owner's workflow; open the `SKILL.md` and change any rule that doesn't fit you (account names, watermark, tone of voice). A good skill is a skill *you* control.

> 💡 Don't have Muse yet? Sign up with referral code **`DQD5OE`** — you get bonus tokens, I get a bonus too. Win-win, and this repo stays free.

## 🎬 Content creators

| Skill | What it does | Example prompt |
|---|---|---|
| **autoclipper_aman** | Cuts one viral 30–60 second statement from a news video into a portrait Reel with subtitles + watermark, no third-party code | "Clip this figure's statement — pick the hook most likely to spark comments" |
| **reels_production_rules** | Reels production rules: dramatic thumbnail, watermark, no hanging endings, frame QC | Works automatically as guardrails on every Reels production |
| **reels-explainer-presenter** | GitHub repo / AI tool explainer Reels with a presenter character | "Make an explainer of this repo, presenter in the corner, real screenshots" |
| **flat-ui-explainer** | Portrait news video in flat-UI style, one idea per scene | "Turn this news into a 40-second flat-UI video" |
| **higgsfield-news-story** | Vertical 9:16 news & GitHub story videos | "Make a vertical story from this news" |
| **social_publishing_auto_post** | Keeps scheduled posting running, explains the one-tap approval honestly | "Post this morning's carousel, I'll just approve it" |
| **flyer-ai-image** | Flyer/banner as one whole AI image, text checked item by item | "Make a menu flyer, 28 items, prices must not be wrong" |
| **flyer-exact** | Flyers with text rendered natively in code — names & prices exact, easy to revise | "Promo flyer, the text must match this list exactly" |
| **photo-edit** | Photo editing one small instruction at a time, faces & identity unchanged, natural result | "Beautify her face, don't make it look edited" |
| **bang-motion** *(MIT, Bang Tutorial)* | Cinematic motion graphics in the browser: promos, openers, bumpers | "Make a 5-second cinematic opener" |
| **muse-video-skill** *(MIT, LuoJiangYong)* | Video pre-production: script, storyboard, per-model prompts (Veo/Wan/MiniMax) with 6 virtual crew roles | "Build a storyboard + prompts for a 30-second anime short" |

## 🎓 Academics & students

| Skill | What it does | Example prompt |
|---|---|---|
| **humanizer-id** *(MIT, Hafizh Muzani)* | Polishes Indonesian academic prose: EYD spelling, KBBI dictionary, removes the "AI-translated" feel, without changing content or numbers | "Humanize this Chapter I, strict academic style" |
| **journal_shortlist_verification** | Verifies journal rankings (Sinta/Scopus) against accreditation validity periods — not just claims | "Check whether this journal is really Sinta 3 or has dropped" |
| **practicum_module_design** | Practicum teaching package: module + student project + native editable deck | "Prepare meeting 14: module, project, deck" |
| **data-report** | Spreadsheet/CSV into a 2–5 slide report or infographic, every number traceable to the source | "Turn this data into a report, charts must match" |
| **academic-writing** *(MIT, Bima Januri)* | Writing & revising English academic manuscripts | "Outline this systematic review paper" |
| **paper-review** *(MIT, Bima Januri)* | Verifiable literature synthesis matrix | "Build a state-of-the-art table from these journals" |
| **deck-design** | Polished 16:9 decks from free CC BY PPT templates, text stays editable | "Make a deck from this material, don't let it look templated" |
| **diagram-design** *(MIT, cathrynlavery)* | 54 types of editorial-style HTML+SVG diagrams | "Architecture diagram of this system — make it beautiful" |

## 🛠️ Developers & designers

| Skill | What it does | Example prompt |
|---|---|---|
| **impeccable** *(Apache 2.0, pbakaus)* | 23 frontend design commands + a 61-rule "AI slop" detector | "Audit this page — what looks AI-generated?" |
| **hallmark** *(MIT, Hallmark contributors)* | Web design that looks human-designed, not generated | "Redesign this landing page, anti-template" |
| **ui-references** | Anti-slop design references: services & template catalogs to borrow design language from | "Find me a smooth dashboard reference" |
| **frontend-design** *(Apache 2.0, Anthropics)* | Distinctive, production-grade frontend interfaces; anti-slop design guidance | "Design this landing page so it doesn't look AI-generated" |
| **design** *(MIT, NextLevelBuilder)* | Unified design skill: brand, tokens, UI, logo, CIP, slides, banners, social photos, icons | "Design a brand package for this startup" |
| **design-system** *(MIT, NextLevelBuilder)* | Design tokens & component specs: three-layer tokens, CSS variables, spacing/typography scales | "Build design tokens for this brand" |
| **brand** *(MIT, NextLevelBuilder)* | Brand identity, voice, messaging frameworks, asset management, consistency | "Define the brand identity for this product" |
| **brand-guidelines** *(Apache 2.0, Anthropics)* | Applies Anthropic's official brand colors and typography to artifacts | "Style this deck with Anthropic's brand look" |
| **pptx** *(Apache 2.0, Anthropics)* | Create, edit and read PowerPoint presentations with design guidance, palettes & typography pairings | "Build a deck from this outline" |

## 🧭 Agent operations & office (MIT, Awesome Muse Skills)

26 battle-tested general skills redistributed under MIT from [aicodedecode/awesome-muse-skills](https://github.com/aicodedecode/awesome-muse-skills) — each folder keeps its `ATTRIBUTION.md` + `LICENSE`:

`agent-management` · `agent-manager-skill` · `agent-messaging` · `agent-orchestration` · `planning` · `memory-search` · `docs-search` · `skill-creator` · `skill-curator` · `daily-briefing` · `task-manager` · `meeting-notes-ai` · `email-triage` · `calendar-guardian` · `scheduling-assistant` · `weekly-review` · `document-parser` · `docx-pro` · `pdf-pro` · `presentation-designer` · `forms-pro` · `survey-designer` · `citation-manager` · `content-strategist` · `social-media-manager` · `newsletter-pro`

> "Use daily-briefing to summarize my morning" · "Triage my inbox with email-triage"

## ⚡ Superpowers — development methodology (MIT, Jesse Vincent / obra)

The complete 15-skill [Superpowers](https://github.com/obra/superpowers) framework: `brainstorming` · `writing-plans` · `executing-plans` · `subagent-driven-development` · `dispatching-parallel-agents` · `test-driven-development` · `systematic-debugging` · `diagnosing-superpowers` · `requesting-code-review` · `receiving-code-review` · `verification-before-completion` · `using-git-worktrees` · `finishing-a-development-branch` · `writing-skills` · `using-superpowers`

> "Brainstorm this feature with me before writing any code"

## 🎨 More design & animation

| Skill | What it does | Example prompt |
|---|---|---|
| **taste-skill** *(MIT, Leonxlnx)* | Anti-slop frontend taste: art direction + real-browser check (binary photo assets omitted — see upstream) | "Build a company site that doesn't look AI-generated" |
| **animate** *(MIT, cth9191)* | Short procedural canvas animations rendered to MP4, many visual styles | "Animate this explainer in cut-paper style" |
| **banner-design** *(MIT, NextLevelBuilder)* | High-impact banners, posters, billboards, headers, thumbnails, social creatives (22 styles) | "Design a banner for this event, 3540×1080" |
| **canvas-design** *(Apache 2.0, Anthropics)* | Visually-driven poster/art artifacts from a design philosophy, as PDF/PNG (fonts not included — get them upstream) | "Create a poster as a piece of art" |

## 🚀 From ECC (MIT, affaan-m)

12 skills adopted 13 Dec 2026 from [affaan-m/ECC](https://github.com/affaan-m/ECC) — the agent-harness system (328 skills) — chosen for teaching, content, and thesis work. Each folder keeps its `LICENSE` + attribution:

| Skill | What it does |
|---|---|
| **kotlin-patterns** | Idiomatic Kotlin: null safety, coroutines/Flow, sealed classes, DSL builders |
| **android-clean-architecture** | Android/KMP module structure, UseCases, Repositories, data layer |
| **content-engine** | Platform-native content systems without flattening your voice |
| **crosspost** | Multi-platform distribution, never identical copy per platform |
| **short-video-distribution** | Ship one vertical video to TikTok/Shorts/Reels with native captions + approval |
| **article-writing** | Long-form writing in a distinctive voice, proof over adjectives |
| **market-research** | Source-attributed research that ends in a decision |
| **security-review** | Auth, input, secrets, API and payment security checklist |
| **mysql-patterns** | MySQL/MariaDB schema, indexing, transactions, pooling |
| **dashboard-builder** | Monitoring dashboards that answer operator questions, not vanity boards |
| **frontend-patterns** | React/Next.js component, state, and performance patterns |
| **accessibility** | WCAG 2.2 AA across web, iOS, Android |

**Total: 85 skills** in this collection.

## 📜 License & attribution

- Skills **made by the repo owner** (no license tag in the tables): **MIT** — use, modify, redistribute, just keep the attribution.
- **Third-party** skills remain their original authors' work and are redistributed under their licenses, with the original `LICENSE` file in each folder:
  - bang-motion — MIT © Bang Tutorial — https://github.com/bangtutorial/bang-motion
  - humanizer-id — MIT © Hafizh Muzani (editorial patterns adapted from Siqi Chen) — https://github.com/apissaj/humanizer-id
  - academic-writing & paper-review — MIT © Bima Januri
  - hallmark — MIT © Hallmark contributors — https://github.com/Nutlope/hallmark
  - diagram-design — MIT © cathrynlavery — https://github.com/cathrynlavery/diagram-design
  - impeccable — Apache 2.0 © pbakaus — https://github.com/pbakaus/impeccable
  - muse-video-skill — MIT © Jiang Yong Luo — https://github.com/LuoJiangYong/muse-video-skill
  - 26 agent/office skills — MIT © Awesome Muse Skills contributors — https://github.com/aicodedecode/awesome-muse-skills
  - Superpowers (15 skills) — MIT © Jesse Vincent — https://github.com/obra/superpowers
  - taste-skill — MIT © Leonxlnx — https://github.com/Leonxlnx/taste-skill
  - animate — MIT © cth9191 — https://github.com/cth9191/animate
  - banner-design, design, brand, design-system — MIT © Next Level Builder — https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
  - frontend-design, canvas-design, pptx, brand-guidelines — Apache 2.0 © Anthropic — https://github.com/anthropics/skills
- Binary files (fonts, images, PPT templates) are not included in this repo; get them from the source repos if needed.
- Skills with unclear licenses or no-redistribution terms were **deliberately left out** — this collection only contains license-clean material.

## 🤝 Contributing & support

Have a Muse skill that proved itself in real use? Open an *issue* or *pull request* — include its license, please. If this repo helps you, give it a ⭐ and share it with creator/academic friends whose agents still only talk.

Don't use Muse yet? Start with referral code **`DQD5OE`**.

## 📚 Full catalog — the whole setup, honestly labeled

This Muse setup was catalogued at **119 skills** on 5 Dec 2026 (57 built-in + 47 custom + 15 Superpowers) and has grown since. Verified today: **147 entries** — **85 skills included in full in this repo** (the tables above, under `skills/`) plus **62 catalog-only entries** below. Catalog-only means the name is listed here, but the skill's contents are **not** copied into this repo — get them from their official source.

### Catalog-only: custom skills held back for license reasons (5)

| Skill | Category | Why catalog-only | Official source |
|---|---|---|---|
| academic-research-skills | Academic research | CC BY-NC 4.0 (noncommercial) | https://github.com/Imbad0202/academic-research-skills |
| anything2explainer | Explainer video | PolyForm Noncommercial | https://github.com/Vincentwei1021/anything2explainer |
| supervisor-skills | Thesis supervision | CC BY-NC-SA 4.0 + personal supervision context | https://github.com/HKUSTDial/Supervisor-Skills |
| recovered-skill-notes | Internal notes | Internal, unverified — not a public skill | — |
| awesome-muse-skills | Install notes | Local install notes; its 26 MIT skills are in this repo above | https://github.com/aicodedecode/awesome-muse-skills |

### Catalog-only: Muse built-in skills (57)

These ship with Muse itself (Meta's own work), so they are not redistributed here. Every Muse user already has them — no install needed. Official home: https://muse.ai

- **Travel & going out** (9): `flight-booking` · `flight-tracking` · `hotel-booking` · `trip-planning` · `trip-transport` · `event-tickets` · `restaurant-reservations` · `home-search` · `place-discovery`
- **Food & shopping** (4): `food-ordering` · `groceries` · `shopping` · `marketplaces`
- **Money & business** (6): `financial-planning` · `mortgage-comparison` · `business-finance` · `advertising-campaigns` · `customer-outreach` · `store-operations`
- **Health & fitness** (4): `health-review` · `fitness-tracking` · `workout-planning` · `wearables-comms`
- **Work & productivity** (14): `documents` · `email-management` · `meeting-follow-up` · `scheduling` · `task-management` · `form-design` · `file-hosting` · `translation` · `image-search` · `media-library` · `live-page-checks` · `wide-research` · `transcribe-recordings` · `knowledge-organization`
- **Social & communication** (7): `messaging` · `social-content-performance` · `social-publishing` · `smb-product-shots` · `spoken-audio` · `generate_podcast` · `music-discovery`
- **Muse itself** (13): `custom-connector-setup` · `device-data` · `forget` · `goals` · `home-control` · `muse-early-access` · `muse-feedback` · `muse_db` · `proactive-work` · `remember-products` · `self-awareness` · `share-ideas` · `subscription-status`

> **New skills keep coming:** whenever a new skill is installed or created in this setup, it gets pushed to this repo after a license check — own work / MIT / Apache in full, noncommercial or Meta built-ins as catalog entries with source links like the ones above.
