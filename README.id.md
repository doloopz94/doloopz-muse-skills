# Doloopz Muse Skills — Koleksi Skill Agent untuk Kreator & Akademisi Indonesia 🇮🇩

🇬🇧 [English](README.md) · 🇮🇩 **Bahasa Indonesia**

> **Agent AI-mu pintar, tapi tanpa skill dia cuma pintar ngobrol.**
> Repo ini berisi skill siap pakai untuk [Muse](https://muse.ai) — asisten AI personal yang bisa benar-benar *mengerjakan* tugas: motong klip berita viral jadi Reels, merapikan bahasa skripsi, memverifikasi peringkat jurnal, sampai bikin deck presentasi yang tidak kelihatan "buatan AI".

Koleksi ini lahir dari pemakaian harian nyata: konten Facebook/Instagram tiap hari, bimbingan skripsi, mengajar praktikum, dan kerja kantoran kampus. Bukan teori — semua skill di sini sudah dipakai, dikoreksi, dan dipertajam dari hasil nyata. Sudutnya khas Indonesia: bahasa, jurnal Sinta, format skripsi, dan ritme kreator lokal.

## ⚡ Cara pasang (5 menit)

Skill Muse adalah folder berisi `SKILL.md` (+ file pendukung) yang ditaruh di workspace Muse kamu. Begitu terpasang, Muse otomatis tahu kapan skill itu dipakai.

1. **Clone repo ini** (atau unduh ZIP dari tombol hijau *Code*):
   ```bash
   git clone https://github.com/doloopz94/doloopz-muse-skills.git
   ```
2. **Salin skill yang kamu mau** ke folder custom skills Muse kamu:
   ```bash
   mkdir -p ~/workspace/custom-skills
   cp -r doloopz-muse-skills/skills/autoclipper_aman ~/workspace/custom-skills/
   ```
   Mau semuanya? `cp -r doloopz-muse-skills/skills/* ~/workspace/custom-skills/`
3. **Mulai chat baru di Muse**, lalu minta tugasnya seperti biasa — atau sebut skill-nya langsung:
   > "Pakai skill autoclipper_aman, potong pernyataan paling viral dari video berita ini jadi Reels 45 detik."
4. **Sesuaikan dengan gayamu.** Skill di repo ini ditulis dari workflow pemiliknya; buka `SKILL.md`-nya dan ubah aturan yang tidak cocok (nama akun, watermark, gaya bahasa). Skill yang bagus adalah skill yang *kamu* atur.

> 💡 Belum punya Muse? Daftar pakai kode referral **`DQD5OE`** — kamu dapat bonus token, saya dapat bonus juga. Sama-sama untung, dan repo ini tetap gratis.

## 🎬 Kreator konten

| Skill | Fungsinya | Contoh pakai |
|---|---|---|
| **autoclipper_aman** | Potong satu pernyataan viral 30–60 detik dari video berita jadi Reels portrait + subtitle + watermark, tanpa kode pihak ketiga | "Clipper pernyataan tokoh ini, hook-nya yang paling memancing komentar" |
| **reels_production_rules** | Aturan produksi Reels: thumbnail dramatis, watermark, akhir video tidak menggantung, QC frame | Otomatis jadi pagar setiap produksi Reels |
| **reels-explainer-presenter** | Reels explainer repo GitHub/tools AI dengan karakter presenter | "Bikin explainer repo ini, presenter di pojok, screenshot aslinya" |
| **flat-ui-explainer** | Video berita portrait gaya UI datar, satu ide per scene | "Jelaskan berita ini jadi video 40 detik gaya flat UI" |
| **higgsfield-news-story** | Video story berita & GitHub vertikal 9:16 | "Bikin story vertikal dari berita ini" |
| **social_publishing_auto_post** | Posting terjadwal tetap jalan, persetujuan satu ketukan dijelaskan jujur | "Posting carousel pagi ini, saya tinggal approve" |
| **flyer-ai-image** | Flyer/banner satu gambar AI utuh, teks dicek item per item | "Bikin flyer menu, 28 item, harga jangan sampai salah" |
| **flyer-exact** | Flyer dengan teks dirender native di kode — nama & harga persis, gampang direvisi | "Flyer promo, teksnya harus persis seperti daftar ini" |
| **photo-edit** | Edit foto satu instruksi kecil per langkah, wajah & identitas tidak berubah, hasil natural | "Percantik wajahnya, jangan sampai kelihatan diedit" |
| **bang-motion** *(MIT, Bang Tutorial)* | Motion graphic sinematik di browser: promo, opener, bumper | "Bikin opener 5 detik gaya sinematik" |
| **muse-video-skill** *(MIT, LuoJiangYong)* | Pra-produksi video: naskah, storyboard, prompt per model (Veo/Wan/MiniMax) dengan 6 kru virtual | "Susun storyboard + prompt untuk anime short 30 detik" |

## 🎓 Akademisi & mahasiswa

| Skill | Fungsinya | Contoh pakai |
|---|---|---|
| **humanizer-id** *(MIT, Hafizh Muzani)* | Rapikan prosa Indonesia akademik: EYD, KBBI, hilangkan rasa "terjemahan AI", tanpa mengubah isi & angka | "Humanize Bab I ini, gaya akademik ketat" |
| **journal_shortlist_verification** | Verifikasi peringkat jurnal (Sinta/Scopus) per masa berlaku akreditasi — bukan sekadar klaim | "Cek jurnal ini benar Sinta 3 atau sudah turun?" |
| **practicum_module_design** | Paket mengajar praktikum: modul + project mahasiswa + deck native editable | "Siapkan pertemuan 14: modul, project, deck" |
| **data-report** | Spreadsheet/CSV jadi laporan 2–5 slide atau infografis, angka bisa ditelusur ke sumber | "Olah data ini jadi laporan, grafiknya harus cocok" |
| **academic-writing** *(MIT, Bima Januri)* | Menulis & merevisi manuskrip akademik bahasa Inggris | "Susun outline paper systematic review ini" |
| **paper-review** *(MIT, Bima Januri)* | Matriks sintesis literatur yang bisa diverifikasi | "Buat tabel state of the art dari jurnal-jurnal ini" |
| **deck-design** | Deck 16:9 polished dari template PPT gratis CC BY, teks tetap editable | "Bikin deck materi ini, jangan kelihatan template" |
| **diagram-design** *(MIT, cathrynlavery)* | 54 jenis diagram HTML+SVG gaya editorial | "Diagram arsitektur sistem ini, yang bagus ya" |

## 🛠️ Pengembang & desainer

| Skill | Fungsinya | Contoh pakai |
|---|---|---|
| **impeccable** *(Apache 2.0, pbakaus)* | 23 perintah desain frontend + detektor "AI slop" 61 aturan | "Audit halaman ini, mana yang kelihatan buatan AI?" |
| **hallmark** *(MIT, Hallmark contributors)* | Desain web yang kelihatan dirancang manusia, bukan digenerate | "Redesign landing page ini, anti-template" |
| **ui-references** | Referensi desain anti-slop: layanan & katalog template untuk di-ATM bahasa desainnya | "Cari referensi dashboard yang halus" |
| **frontend-design** *(Apache 2.0, Anthropics)* | Interface frontend khas kelas produksi; panduan desain anti-slop | "Desain landing page ini supaya tidak kelihatan buatan AI" |
| **design** *(MIT, NextLevelBuilder)* | Skill desain terpadu: brand, token, UI, logo, CIP, slide, banner, foto sosmed, ikon | "Desainkan paket brand untuk startup ini" |
| **design-system** *(MIT, NextLevelBuilder)* | Token desain & spesifikasi komponen: token tiga lapis, variabel CSS, skala spasi/tipografi | "Bangun design token untuk brand ini" |
| **brand** *(MIT, NextLevelBuilder)* | Identitas brand, voice, framework pesan, manajemen aset, konsistensi | "Tentukan identitas brand produk ini" |
| **brand-guidelines** *(Apache 2.0, Anthropics)* | Menerapkan warna & tipografi resmi brand Anthropic ke artefak | "Gayakan deck ini dengan tampilan brand Anthropic" |
| **pptx** *(Apache 2.0, Anthropics)* | Buat, edit, dan baca presentasi PowerPoint dengan panduan desain, palet & pasangan tipografi | "Bikin deck dari outline ini" |

## 🧭 Operasional agent & kantor (MIT, Awesome Muse Skills)

26 skill umum yang terbukti kepakai, didistribusikan ulang di bawah lisensi MIT dari [aicodedecode/awesome-muse-skills](https://github.com/aicodedecode/awesome-muse-skills) — tiap folder menyertakan `ATTRIBUTION.md` + `LICENSE`:

`agent-management` · `agent-manager-skill` · `agent-messaging` · `agent-orchestration` · `planning` · `memory-search` · `docs-search` · `skill-creator` · `skill-curator` · `daily-briefing` · `task-manager` · `meeting-notes-ai` · `email-triage` · `calendar-guardian` · `scheduling-assistant` · `weekly-review` · `document-parser` · `docx-pro` · `pdf-pro` · `presentation-designer` · `forms-pro` · `survey-designer` · `citation-manager` · `content-strategist` · `social-media-manager` · `newsletter-pro`

> "Pakai daily-briefing buat ringkasan pagiku" · "Saring inbox-ku pakai email-triage"

## ⚡ Superpowers — metodologi pengembangan (MIT, Jesse Vincent / obra)

Framework [Superpowers](https://github.com/obra/superpowers) lengkap 15 skill: `brainstorming` · `writing-plans` · `executing-plans` · `subagent-driven-development` · `dispatching-parallel-agents` · `test-driven-development` · `systematic-debugging` · `diagnosing-superpowers` · `requesting-code-review` · `receiving-code-review` · `verification-before-completion` · `using-git-worktrees` · `finishing-a-development-branch` · `writing-skills` · `using-superpowers`

> "Brainstorming dulu fitur ini sebelum nulis kode"

## 🎨 Desain & animasi tambahan

| Skill | Fungsinya | Contoh prompt |
|---|---|---|
| **taste-skill** *(MIT, Leonxlnx)* | Selera frontend anti-slop: art direction + cek browser nyata (aset foto biner tidak disertakan — lihat upstream) | "Bikin situs perusahaan yang tidak kelihatan buatan AI" |
| **animate** *(MIT, cth9191)* | Animasi canvas prosedural singkat jadi MP4, banyak gaya visual | "Animasikan explainer ini gaya cut-paper" |
| **banner-design** *(MIT, NextLevelBuilder)* | Banner, poster, billboard, header, thumbnail, kreatif sosmed berdampak tinggi (22 gaya) | "Desain banner acara ini, 3540×1080" |
| **canvas-design** *(Apache 2.0, Anthropics)* | Poster/karya seni visual dari filosofi desain, jadi PDF/PNG (font tidak disertakan — ambil dari upstream) | "Bikin poster sebagai karya seni" |

## 🚀 Dari ECC (MIT, affaan-m)

12 skill diadopsi 13 Des 2026 dari [affaan-m/ECC](https://github.com/affaan-m/ECC) — sistem agent-harness (328 skill) — dipilih untuk mengajar, konten, dan skripsi. Tiap folder menyimpan `LICENSE` + atribusi:

| Skill | Fungsinya |
|---|---|
| **kotlin-patterns** | Kotlin idiomatik: null safety, coroutines/Flow, sealed class, DSL builder |
| **android-clean-architecture** | Struktur modul Android/KMP, UseCase, Repository, data layer |
| **content-engine** | Sistem konten native per platform tanpa menghilangkan suara penulis |
| **crosspost** | Distribusi multi-platform, tidak pernah copy identik per platform |
| **short-video-distribution** | Kirim satu video vertikal ke TikTok/Shorts/Reels, caption native + persetujuan |
| **article-writing** | Tulisan panjang bersuara khas, bukti mengalahkan kata sifat |
| **market-research** | Riset ber-atribusi sumber yang berakhir pada keputusan |
| **security-review** | Checklist keamanan auth, input, secret, API, pembayaran |
| **mysql-patterns** | Skema, indeks, transaksi, pooling MySQL/MariaDB |
| **dashboard-builder** | Dashboard monitoring yang menjawab pertanyaan operator |
| **frontend-patterns** | Pola komponen, state, performa React/Next.js |
| **accessibility** | WCAG 2.2 AA untuk web, iOS, Android |

**Total: 85 skill** di koleksi ini.

## 📜 Lisensi & atribusi

- Skill **buatan pemilik repo** (tanpa tanda lisensi di tabel): **MIT** — pakai, ubah, sebarkan, cukup cantumkan atribusi.
- Skill **pihak ketiga** tetap milik pembuat aslinya dan didistribusikan ulang sesuai lisensinya, dengan file `LICENSE` asli di tiap folder:
  - bang-motion — MIT © Bang Tutorial — https://github.com/bangtutorial/bang-motion
  - humanizer-id — MIT © Hafizh Muzani (pola editorial adaptasi Siqi Chen) — https://github.com/apissaj/humanizer-id
  - academic-writing & paper-review — MIT © Bima Januri
  - hallmark — MIT © Hallmark contributors — https://github.com/Nutlope/hallmark
  - diagram-design — MIT © cathrynlavery — https://github.com/cathrynlavery/diagram-design
  - impeccable — Apache 2.0 © pbakaus — https://github.com/pbakaus/impeccable
  - muse-video-skill — MIT © Jiang Yong Luo — https://github.com/LuoJiangYong/muse-video-skill
  - 26 skill agent/kantor — MIT © Awesome Muse Skills contributors — https://github.com/aicodedecode/awesome-muse-skills
  - Superpowers (15 skill) — MIT © Jesse Vincent — https://github.com/obra/superpowers
  - taste-skill — MIT © Leonxlnx — https://github.com/Leonxlnx/taste-skill
  - animate — MIT © cth9191 — https://github.com/cth9191/animate
  - banner-design, design, brand, design-system — MIT © Next Level Builder — https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
  - frontend-design, canvas-design, pptx, brand-guidelines — Apache 2.0 © Anthropic — https://github.com/anthropics/skills
- File biner (font, gambar, template PPT) tidak disertakan di repo ini; ambil dari repo sumbernya bila perlu.
- Skill yang lisensinya tidak jelas atau melarang redistribusi **sengaja tidak dimasukkan** — koleksi ini hanya berisi yang bersih secara lisensi.

## 🤝 Kontribusi & dukungan

Punya skill Muse yang terbukti kepakai? Buka *issue* atau *pull request* — sertakan lisensinya ya. Kalau repo ini membantumu, kasih ⭐ dan bagikan ke teman kreator/akademisi yang agent-nya masih cuma bisa ngobrol.

Belum pakai Muse? Mulai dengan kode referral **`DQD5OE`**.

## 📚 Katalog lengkap — seluruh setup, ditandai jujur

Setup Muse ini terkatalog **119 skill** pada 5 Des 2026 (57 bawaan + 47 custom + 15 Superpowers) dan bertambah sejak itu. Terverifikasi hari ini: **147 entri** — **85 skill disertakan penuh di repo ini** (tabel-tabel di atas, di folder `skills/`) plus **62 entri katalog saja** di bawah. Katalog saja artinya namanya tercantum di sini, tapi isi skill-nya **tidak** disalin ke repo ini — ambil dari sumber resminya.

### Katalog saja: skill custom yang ditahan karena lisensi (5)

| Skill | Kategori | Kenapa hanya katalog | Sumber resmi |
|---|---|---|---|
| academic-research-skills | Riset akademik | CC BY-NC 4.0 (nonkomersial) | https://github.com/Imbad0202/academic-research-skills |
| anything2explainer | Video explainer | PolyForm Noncommercial | https://github.com/Vincentwei1021/anything2explainer |
| supervisor-skills | Bimbingan skripsi | CC BY-NC-SA 4.0 + konteks bimbingan pribadi | https://github.com/HKUSTDial/Supervisor-Skills |
| recovered-skill-notes | Catatan internal | Internal, belum terverifikasi — bukan skill publik | — |
| awesome-muse-skills | Catatan instalasi | Catatan instalasi lokal; 26 skill MIT-nya ada di repo ini di atas | https://github.com/aicodedecode/awesome-muse-skills |

### Katalog saja: skill bawaan Muse (57)

Skill-skill ini bawaan Muse itu sendiri (karya Meta), jadi tidak didistribusikan ulang di sini. Semua pengguna Muse sudah memilikinya — tidak perlu pasang. Rumah resminya: https://muse.ai

- **Perjalanan & keluar rumah** (9): `flight-booking` · `flight-tracking` · `hotel-booking` · `trip-planning` · `trip-transport` · `event-tickets` · `restaurant-reservations` · `home-search` · `place-discovery`
- **Makanan & belanja** (4): `food-ordering` · `groceries` · `shopping` · `marketplaces`
- **Keuangan & bisnis** (6): `financial-planning` · `mortgage-comparison` · `business-finance` · `advertising-campaigns` · `customer-outreach` · `store-operations`
- **Kesehatan & kebugaran** (4): `health-review` · `fitness-tracking` · `workout-planning` · `wearables-comms`
- **Kerja & produktivitas** (14): `documents` · `email-management` · `meeting-follow-up` · `scheduling` · `task-management` · `form-design` · `file-hosting` · `translation` · `image-search` · `media-library` · `live-page-checks` · `wide-research` · `transcribe-recordings` · `knowledge-organization`
- **Sosial & komunikasi** (7): `messaging` · `social-content-performance` · `social-publishing` · `smb-product-shots` · `spoken-audio` · `generate_podcast` · `music-discovery`
- **Muse itu sendiri** (13): `custom-connector-setup` · `device-data` · `forget` · `goals` · `home-control` · `muse-early-access` · `muse-feedback` · `muse_db` · `proactive-work` · `remember-products` · `self-awareness` · `share-ideas` · `subscription-status`

> **Skill baru terus berdatangan:** setiap ada skill baru yang terpasang atau dibuat di setup ini, skill itu di-push lagi ke repo ini setelah cek lisensi — buatan sendiri / MIT / Apache masuk penuh, nonkomersial atau bawaan Meta cukup entri katalog + tautan sumber seperti di atas.
