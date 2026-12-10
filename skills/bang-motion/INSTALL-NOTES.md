# Catatan instalasi — bang-motion

- Tanggal: 6 November 2026, atas permintaan Rifki ("supaya bisa OP motion
  graphicnya untuk konten").
- Sumber: `https://github.com/bangtutorial/bang-motion.git` (clone `--depth 1`,
  4,4 MB) → disalin verbatim ke `~/workspace/custom-skills/bang-motion/`
  (2,4 MB, `.git` dibuang). `README.md` upstream dipertahankan utuh.
- Versi: 1.19.0 (14 September 2026). Lisensi: MIT.
- Yang dipasang: `SKILL.md` + `references/` (8 dokumen) + `assets/`
  (7 starter HTML) + `scripts/` (serve.py, snap.mjs, export-frames.mjs,
  vo-pauses.html, kepala-ekspresi.py, ae/) + `docs/gallery/` + icon.
- Tidak ada yang dieksekusi saat instalasi — hanya penyalinan berkas.
  Tidak ada kredensial, tidak ada panggilan jaringan saat pasang.
- Prasyarat runtime (sesuai SKILL.md): hanya browser + internet (CDN GSAP
  dan font) untuk menonton. Node + puppeteer opsional (verifikasi frame
  `snap.mjs`, export MP4 `export-frames.mjs`); ffmpeg opsional (gabung PNG
  ke MP4). Di VM ini: Node v24.22.1 dan ffmpeg tersedia; puppeteer/Chromium
  BELUM terpasang (perlu `npx puppeteer browsers install chrome` bila mau
  verifikasi otomatis / export MP4).
- Jembatan After Effects (Higgsfield MCP) TIDAK tersedia di VM ini —
  abaikan jalur itu.
- Proyek demo pertama: video portrait 9:16 yang menjelaskan skill ini
  sendiri (diminta Rifki 6 Nov 2026).
