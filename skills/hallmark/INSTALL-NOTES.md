# INSTALL-NOTES — hallmark

- **Sumber:** https://github.com/Nutlope/hallmark (Nutlope, dibuat oleh Together AI)
- **Versi:** 2.0.0, commit `407fa68` ("Merge pull request #125 from dacheng-lu/fix/theme-crlf-build-hint")
- **Di-clone:** 7 November 2026 ke `~/workspace/video-tools/repos/Nutlope_hallmark` (124 MB, shallow `--depth 1`; besar karena folder `site/` dan `eval/`)
- **Di-install:** 7 November 2026 — salinan verbatim `skills/hallmark/` (7,1 MB, 187 file) ke `~/workspace/custom-skills/hallmark/`; `README.md` repo disalin sebagai `README-upstream.md`; `LICENSE` (MIT) sudah ada di dalam skill.
- **Isi skill:** `SKILL.md` (entry), `references/` (gates, layout, anatomy, craft, imagery, 50 tema di `references/themes/`, 21 macrostructures, genre, dsb.), `scripts/` (`sloplint.mjs`, `theme.mjs`, `capture.mjs`, `photos.json` — daftar foto Wikimedia Commons, tanpa file gambar), `agents/openai.yaml`.
- **Tidak dijalankan:** `scripts/install.mjs` (menarget direktori harness Claude Code, bukan pola custom-skills di sini). Tidak ada kode dari repo yang dieksekusi saat install — hanya disalin.
- **Cara pakai:** sebut "hallmark" saat minta bangun/desain website atau halaman baru; `/hallmark redesign <path>` untuk mendesain ulang halaman yang sudah ada (isi + wiring dipertahankan); `/hallmark audit <path>` hanya melapor.
- **Catatan:** pemeriksaan browser (`sloplint --render`, screenshot) butuh `puppeteer-core` + Chrome — belum diuji dengan Chrome Headless Shell Remotion di VM ini; pemeriksaan statis tetap jalan tanpa itu.
