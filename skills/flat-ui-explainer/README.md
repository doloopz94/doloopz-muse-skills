# Flat UI Explainer

Skill untuk membuat video berita/story vertikal 9:16 (30–60 detik)
gaya flat UI explainer ala reel IG effendidik "Instagram Agent Skill":
navy gelap + grid blueprint, tipografi raksasa putih + aksen biru muda
italic, kartu UI, gauge/counter, radar, progress bar + tracker pill,
hard cut antar scene. Render gratis dari kode Remotion.

## Yang bisa dilakukan skill ini

- Template generik `src/FlatUITemplate.tsx` di proyek Remotion
  (`~/workspace/...`): 5 layout
  (hero, bignumber, split, quote, closing) + komponen gauge, radar,
  kartu UI, header, tracker.
- Storyboard jadi scenes array + narasi `vg_id_m22` + render MP4.
- Dipakai cron prosesor-video-dashboard untuk antrean video Dasbor
  Berita dan Video (menggantikan gaya deck slide yang dihapus 8 Nov 2026).

## Yang TIDAK bisa dilakukan skill ini

- Bukan video AI (Kling/Veo/Sora/Higgsfield) — berbayar dan terblokir
  wilayah; skill ini murni render kode, gratis.
- Bukan kartun berkarakter (pakai `bang-motion`) dan bukan diorama
  voxel 3D (komposisi `QuantumDioramaV2`).

## File

- `SKILL.md` — aturan main lengkap + cara memakai template.
- `skill.yaml` — metadata skill.
