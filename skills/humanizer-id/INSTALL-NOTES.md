# INSTALL-NOTES — humanizer-id

- **Tanggal pasang:** 10 November 2026
- **Sumber:** https://github.com/apissaj/humanizer-id
- **Versi:** 1.5.1 (SKILL.md) / 1.0.0 (paket Python di pyproject.toml)
- **Lisensi:** MIT (Hafizh Muzani; © 2026 Hafizh Muzani, © 2025 Siqi Chen
  untuk pola editorial yang diadaptasi)
- **Ukuran repo asli:** 3.6M (shallow clone di
  `~/workspace/video-tools/repos/apissaj_humanizer-id`)
- **Ukuran terpasang:** 1.5M di `~/workspace/custom-skills/humanizer-id/`

## Yang disalin (verbatim, `.git` dibuang)

- `SKILL.md` (skill utama), `PROMPT.md`, `README.md`, `LICENSE`,
  `pyproject.toml`
- `jurnal/` — sub-skill humanizer-id-jurnal v1.0.0 (naskah Scopus/SINTA/
  IEEE/Springer/Elsevier, struktur IMRaD, checklist 28 poin)
- `humanizer_id/` — paket Python (engine, matchers, audit, cli; stdlib
  saja, tanpa dependensi eksternal)
- `data/` — `kalke-indonesia.json`, `glosarium-lintas-bidang.json`,
  `pedoman-kampus.json` (preset 11 kampus, termasuk UDINUS)
- `references/` — ±70 ekstrak rujukan bahasa Indonesia resmi
  (Kemendikbudristek, Badan Bahasa, Ivan Lanin, dll.)
- `examples/` — 6 contoh naskah (abstrak skripsi informatika, artikel
  fintech, dll.)
- `scripts/` — `audit.py`, `matchers.py` (pemindai kalke/verba ringan/
  istilah)

## Yang TIDAK disalin

- `.git/`, `tests/`, `work/` (naskah contoh mentah/suntingan untuk
  pengujian internal), `uv.lock`, `social-preview.jpg`

## Yang ditambahkan lokal

- `skill.yaml`, `INSTALL-NOTES.md` (file ini), `ATTRIBUTION.md`,
  `ADAPTASI-LOKAL.md` (cara penerapan untuk Rifki di Muse)

## Verifikasi (10 Nov 2026)

- `python3 scripts/audit.py --help` jalan; opsi `--kampus` menerima
  `udinus` dan preset `umum/akademik/dinas/jurnalistik`.
- Uji asap pada contoh kalimat kaku (5 pola AI-slop): audit menemukan
  5 temuan — kalke "menyelami lebih dalam", verba ringan "melakukan
  analisis", pembuka klise "Di era digital yang berkembang pesat saat
  ini" — dan preset kampus UDINUS aktif.
- `python3 -m humanizer_id` TIDAK jalan (tidak ada `__main__.py`);
  CLI resmi adalah console script `humanizer-id` (butuh pip install)
  atau langsung `python3 scripts/audit.py <file> [--kampus udinus]`.
- `muse.skill_search` untuk "humanizer bahasa Indonesia menyunting"
  harus menemukan skill ini setelah pemasangan.
