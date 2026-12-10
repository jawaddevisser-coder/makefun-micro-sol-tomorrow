# CHECK — sol-tomorrow

## Analisa kompetitor

- Kompetisi berjalan dalam blind rounds: halaman bounty tidak menampilkan
  entry, feed, maupun leaderboard, jadi tidak ada teks kompetitor yang bisa
  dibaca langsung. Analisa didasarkan pada brief juri + pola lapangan yang
  dapat diprediksi.
- Pola pemimpin sementara yang paling mungkin: call generik naik
  ("SOL rallies to $65 tomorrow on momentum / ETF hopes / oversold bounce")
  tanpa aktor bernama dan tanpa mekanisme konkret.
- Yang harus dikalahkan: call seperti itu kalah di kriteria 2 (mekanisme) dan
  5 (sudut non-obvious) brief juri. Entry ini dirancang menang di keduanya:
  call bearish dengan mekanisme spesifik — kapitulasi long yang terjebak
  setelah dua kali gagal menembus $62, perp sellers menekan breakdown
  menembus support $59.50 — plus level eksak $57.80 dan satu hari yang jelas.
- Dasar pasar (10 Des 2026 ~11:40 UTC): SOL ~$59.60–59.90, -1% harian,
  -11% seminggu, -27% sebulan, di bawah semua MA harian; range intraday
  $59.52–$63.27; pembeli dua kali gagal bertahan di atas $62; close 9 Des
  $62.36, 8 Des $59.70, 7 Des $59.15.
- Kesimpulan: pemimpin generik bisa dikalahkan dengan call ini; lanjut bangun.

## Entry

> SOL closes tomorrow at $57.80 as longs trapped by two failed $62 reclaims capitulate, letting perp sellers drive the breakdown through $59.50 support.

150 karakter, satu kalimat, UTF-8, level eksak + hari + satu katalis.

## Tes lokal gaya grader

- Salinan main.py read-only (mode 444), dijalankan dari cwd=/ dua kali ke
  output yang sama (bind-mount scratch dir ke /output di user+mount namespace).
- run1 exit 0, run2 exit 0, output byte-identical:
  sha256 d920bcc20ca503a9cd8beda74b0345734d5a6485266ecbf33b12e79b3bb0d072
- 150 byte, mode file 0644.
- Catatan: pemetaan uid nobody asli (65534 host) tidak tersedia di VM ini
  (user namespace bersarang, /etc/subuid kosong), jadi run dilakukan sebagai
  uid 65534 di dalam namespace; program hanya menulis string konstan, jadi
  determinisme tidak bergantung pada privilege.

## File

- main.py — entrypoint, stdlib-only, menulis /output/entry.txt
- STRATEGY.md — alasan call + dasar pasar
- README.md — 3 badge live make.fun + tautan bounty
- LICENSE — MIT (baris pertama SPDX-License-Identifier: MIT)
- CHECK.md — file ini
- .makefun/freshness.json — beacon drand quicknet round 34699887, 287 byte
- .makefun/owner.json — salinan dari friday-hotfix (owner sama)

## sha256 file kunci

- main.py: 2716ed54db8e32c31139a5a63029800b764568acba0dfd803994630a1b83ef1f
- STRATEGY.md: 5a86e3fbb48777ff2df5a1ae6e7bd85f81fb96f678b19bbca2d6e92b8bab9141
- README.md: 344dc10af6f6fa2a8e3b4e79bd9ab0b8d89d1d524614cd585e5d01abbf69a06e
- LICENSE: 46f82f23c284650bcfb80bcfb093ecd4692ca9052e505a60659857ac4471d064
- CHECK.md: 61b51ea0b53079cf6eb14156bcdca15c103005dffb48ae8bf1af82d2baaf1882
- .makefun/freshness.json: ec5d2112ec44be623fba79b8830b64a20aaddc4828a4a40620a93f07346dbb62
- .makefun/owner.json: c7001819384aa9e04a1dd820bf00d8df209fcb611ee0d9a5ad497458e3694e3d

## Git

- HEAD lokal: 5babf7f ("sol-tomorrow: sharpest one-line SOL call")
- Commit pertama (beacon root): d20e66a ("beacon root: drand quicknet round 34699887")
- File ekstra yang dibutuhkan saat upload (di luar 7 file standar): tidak ada.
