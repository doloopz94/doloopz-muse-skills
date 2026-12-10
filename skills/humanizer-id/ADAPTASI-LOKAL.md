# ADAPTASI-LOKAL — humanizer-id untuk Rifki di Muse

Skill ini **diterapkan** mulai 10 November 2026: setiap kali Muse menulis
atau menyunting prosa Bahasa Indonesia untuk Rifki, kaidah humanizer-id
dipakai — bukan hanya saat diminta eksplisit.

## Kapan diterapkan

- **Selalu** pada naskah yang ditulis/direvisi: bab skripsi/tesis, paper,
  artikel jurnal, laporan, draf resmi, dan teks panjang lain.
- **Tidak** pada balasan chat sehari-hari — chat tetap memakai gaya santai
  yang sudah berjalan. Skill ini untuk prosa yang disunting, bukan obrolan.

## Mode default

- **Mode Akademik Ketat** untuk skripsi/tesis/jurnal/laporan (impersonal,
  pasif metodologi dipertahankan, EYD V + KBBI, simpulan vs saran dipisah).
- **Mode Esai & Opini Populer** untuk artikel/kolom/blog.
- **Mode Bisnis & Eksekutif** untuk laporan manajemen/memo/proposal.
- **Mode Koreksi Minimal** hanya bila Rifki minta proofread saja.

## Preset kampus

- Skripsi Dian/Izal: jalankan audit dengan `--kampus udinus` dan ikuti
  `data/pedoman-kampus.json` (UDINUS). **Pedoman Tugas Akhir UDINUS 2024
  tetap mengalahkan skill ini** bila bertentangan.
- Naskah jurnal bereputasi: pakai sub-skill `jurnal/` (Scopus/SINTA/
  IEEE/Springer/Elsevier, IMRaD, checklist 28 poin) — bukan preset kampus.

## Batas yang tidak boleh dilanggar

- **Integritas fakta:** angka, persen, p-value, satuan, dan rujukan
  tabel/gambar dipertahankan persis. Modalitas dijaga ("diharapkan"
  tidak boleh jadi "terbukti").
- **Nol fabrikasi:** tidak menambah metode, algoritma, parameter, atau
  sitasi karangan demi kalimat yang terdengar dalam.
- **Zona terlarang disunting:** butir kuesioner/instrumen tervalidasi,
  klausul hukum/kontrak/paten, kutipan harfiah dan nama entitas.
- **Tidak menjanjikan skor lolos detektor AI** (Turnitin/GPTZero) dan
  tidak menyamarkan asal dokumen.
- **Bab 1 Dian KEPT (4 Nov 2026) sampai ada masukan dosbing** — jangan
  disunting ulang dengan skill ini tanpa diminta Rifki.

## Alat audit

- `python3 scripts/audit.py <file.md> [--kampus udinus] [--preset akademik]`
  di `~/workspace/custom-skills/humanizer-id/` — memindai kalke, verba
  ringan, dan istilah lintas bidang; jalankan pada draf sebelum diserahkan
  bila naskahnya panjang.
