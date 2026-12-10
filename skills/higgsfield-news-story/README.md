# Higgsfield News Story

Skill untuk membuat video story vertikal 9:16 (30–60 detik) dari berita
terverifikasi atau informasi GitHub, memakai Higgsfield (higgsfield.ai).

## Yang bisa dilakukan skill ini

- Storyboard 4–6 scene: hook, konteks, angka/bukti, dampak, penutup.
- Prompt Inggris per scene + gerakan kamera Cinema Studio + pilihan model.
- Narasi Bahasa Indonesia (suara `vg_id_m22`) dan teks layar besar.
- Anggaran biaya per story sebelum generate apa pun.

## Yang TIDAK bisa dilakukan skill ini

- **Tidak bisa generate gratis.** Paket Free Higgsfield tidak bisa membuat
  video. Generate butuh langganan berbayar (mulai ±US$15–19/bulan) atau
  saldo API (bayar per generate, perlu kartu + top-up).
- **Belum terhubung di Muse.** Tidak ada konektor Higgsfield di sini.
  Rute manual: user generate di higgsfield.ai mengikuti storyboard.
  Rute API: pasang konektor sendiri setelah user punya akun + saldo
  (ikuti skill `custom_connector_setup`, kunci lewat Secure Vault).
- **Belum teruji dari wilayah user.** Generate video AI sebelumnya
  terblokir 403 untuk akun/wilayah user. Uji satu generate termurah dulu;
  kalau gagal, pakai fallback gratis (`bang-motion`, diorama voxel, atau
  flat UI explainer).
- **Tidak boleh mengakali blokir wilayah** dan tidak boleh membujuk user
  membayar.

## Cara pakai

1. Minta topik: satu berita (dengan sumber) atau satu repo GitHub.
2. Skill menyiapkan storyboard + total biaya, lalu minta persetujuan user.
3. Generate (manual di web / via API bila sudah terhubung), rakit, periksa,
   serahkan MP4.

## File

- `SKILL.md` — aturan main lengkap.
- `references/prompt-template.md` — template storyboard + contoh prompt.
- `references/cost-guide.md` — tarif dan contoh anggaran (per Nov 2026).
