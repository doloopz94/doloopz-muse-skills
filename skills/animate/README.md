# Skill `animate`

Skill animasi prosedural dari repo `cth9191/animate` — satu `<canvas>`,
digambar dan diberi skor prosedural, deterministik frame demi frame,
dirender ke MP4 dengan headless browser + ffmpeg. Gaya bawaan: cut paper,
crosshatch ink, riso print, sketchbook, math (ala Manim), pixel, isometric,
plus gaya baru dari referensi pengguna.

## Yang disalin

Seluruh isi `plugins/animate/skills/animate/` dari repo upstream, tanpa edit:
`SKILL.md`, `craft.md`, `intake.md`, `new-style.md`, `grammar/`, `kit/`,
`styles/`, `templates/`, `examples/`. Lihat `ATTRIBUTION.md` untuk sumber
dan lisensi.

## Yang belum terpasang di VM ini

Render butuh Node 18+, Playwright + Chromium, dan ffmpeg. ffmpeg sudah ada;
Playwright/Chromium **belum diinstal**. Bila mau dipakai, jalankan:

```bash
npm i -g playwright && npx playwright install chromium
```

Voice-over memakai ElevenLabs (opsional) + `faster-whisper` untuk pewaktuan
kata. Alur skill memakai tiga check-in (cerita, tampilan, storyboard)
sebelum animasi dibuat — ikuti itu, jangan lompat langsung ke render.
