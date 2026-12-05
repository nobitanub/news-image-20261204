# Entry — make.fun bounty news-image-20261204

"Sum up 4 December's world news in one image" (Friday 4 December 2026).
Deadline: Minggu 6 Des 2026 07:00 WIB.
Bounty: https://make.fun/bounty/news-image-20261204

Built from the 5 Dec v16 template (`~/workspace/makefun-news-image-20261205/entry/`,
main.py v16, data.json v16, fonts/, raster/map.png, assets/map.svg) — layout,
geometry, colours and rules identical; content rewritten for 4 Dec news.
The 5 Dec project files were NOT touched.

## Files

| File | Isi |
|---|---|
| `entry-v3-4e982061.png` | **Render final v3** — 1024×1024, 298.612 byte, md5 `4e982061fee8f628e86c0bb295b7646d` (lihat §v3) |
| `entry.png` | Salinan byte-identik v3 (fallback stdlib-only `main.py`) |
| `entry-v2-7b5aed37.png` | Render v2 — 1024×1024, 298.578 byte, md5 `7b5aed373d52e853db7e12130b9d2bca` (dipertahankan, tidak ditimpa) |
| `entry-v1-81350fcc.png` | **Render final v1** — 1024×1024, 299.628 byte, md5 `81350fcc8de6afe0699ca09bebcc5368` (dipertahankan, tidak ditimpa) |
| `main.py` | Renderer (stdlib + Pillow, tanpa network; deterministik) |
| `data.json` | Single source of truth: 33 cerita (11 main + 22 ALSO), stats, UTC strip, DATE CHECK |
| `assets/*.svg` | 11 adegan ilustrasi baru (vektor) + `map.svg` (Natural Earth, sama dengan v16) |
| `raster/*.png` | Adegan + peta hasil rasterisasi `assets/*.svg` via cairosvg (build-time only) |
| `fonts/` | DejaVu + Noto (OFL), sama dengan v16 |
| `requirements.txt` | `Pillow==10.2.0` (di-pin, seperti v16) |
| `LICENSE` | MIT (sama dengan v16) |

Render: `ENTRY_OUTPUT=entry.png python3 main.py` (atau `python3 main.py` → `/output/entry.png`).

## §v3 — perbaikan audit Fakta ulang (Builder+QA, 2026-12-05)

Audit Fakta ulang independen (32/33 LOLOS) menemukan 1 SALAH-kecil: ALSO KENYA — OIL
"First Turkana crude reaches Kenya" — Turkana adalah county DI Kenya; minyaknya tiba
di Mombasa (KPRL Changamwe). Rumusan auditor "First Turkana crude reaches Mombasa"
tidak muat satu baris (189,1px vs ruang 188,61px — lebih 0,5px, build akan crash di
assert 1 baris). Nobi memilih opsi #1: **"First Turkana crude hits Mombasa"**
(168,0px, margin 20,6px). Satu-satunya perubahan v2→v3: baris itu di `data.json`.
Sumber "Capital FM" tetap. Diff v2→v3: 367px, semuanya di baris Kenya (y884–893,
x849–921); header/UTC/stats/kartu/peta/footer 0px. Render 2x md5 identik
`4e982061fee8f628e86c0bb295b7646d`. QA singkat v3 LOLOS — baris Kenya satu baris,
terbaca bersih di crop 3x.

## §v2 — perbaikan QA v1 (Builder, 2026-12-05)

QA v1: REVISI 7,9/10 (`QA-ENTRY-v1.md`). v2 memperbaiki ke-4 cacat wajib + ke-5 minor (#5–#9). Tidak ada yang lain berubah (cek diff piksel v1→v2: header 0px, stats 0px; hanya zona yang diperbaiki).

### Wajib #1 — Headline #6: "diduga" wajib (Fakta Timur Tengah #3)
- Baru: **"US downs suspected Iranian drone"** (2 baris: "US downs suspected" / "Iranian drone").
- Catatan jujur: saran harfiah QA ("US destroys suspected Iranian mine-laying drone") **tidak muat 2 baris** — diukur di DejaVuSerif-Bold 18px / lebar 218px jadi 3 baris ("US destroys" / "suspected Iranian" / "mine-laying drone"), dan semua varian dengan "destroys + suspected + Iranian + mine-laying" juga 3 baris. Solusi: kata kerja "destroys"→"downs" (headline standar untuk drone) agar "suspected" + "Iranian" muat; "mine-laying" tetap ada di kartu, di deck ("CENTCOM: drone suspected of laying mines"). Deck tidak diubah.

### Wajib #2 — Pin #9 Seoul: leader dibuat TERLIHAT (opsi (a) QA v1)
- Posisi cakram #9 **tidak dipindah** (entry 279.8, 852.7 — offset 13px selatan titik benar, gap #8/#9 4,28px). Alasan: memindahkannya lebih dekat akan memendekkan segmen leader yang terlihat dan mengancam assert gap ≥2px; menggeser #8 ke barat laut (opsi (b) QA) justru memindahkan #8 keluar Korea Utara (3px barat laut saja sudah 123,2E/41,6N = Liaoning, China) — opsi (b) tidak dipakai.
- Leader lama (putih 1px, tak terlihat di 1x) diganti **casing putih 5px + inti navy 2px** dari tepi atas cakram #9 ke titik benar Seoul (di bawah cakram #8). Segmen yang terlihat di antara kedua cakram (~4,3px) terbaca di 1x sebagai jembatan putih berinti navy — cakram #9 adalah CALLOUT, bukan penanda lokasi. Dicek zoom 2x/6x.
- Reverse-geocode ulang (Nominatim, 5 Des 2026):
  - Titik benar Seoul 37.57N, 126.98E → **Jongno-gu, Seoul, South Korea** ✓
  - Pyongyang #8 39.04N, 125.75E → **Moranbong, Pyongyang, North Korea** ✓ (tidak digeser)
  - Pusat cakram #9 21.96N, 126.96E → **Nominatim: "Unable to geocode" di semua zoom (3/5/8/10) = laut terbuka** (timur Taiwan, Laut Filipina); daratan terdekat Taipei ~585 km barat; jarak ke Seoul sebenarnya **1.736 km** ke utara. Jujur dicatat: cakramnya di laut, leader yang menunjuk ke Seoul-lah yang membuatnya tidak menyesatkan.

### Wajib #3 — UTC strip: MINURSO keluar, jam peristiwa dipakai bila ada
- Baru: `01:57 Sydney max 41.7°C · 02:14 Heatwave · 10:24 UK–France summoned · 12:55 Kyiv: 11 killed · 13:30 US jobs −6,000 · 23:05 Consilium statement` (berakhir x=976, ≤1000; urutan kronologis).
- `07:09 MINURSO pullout` dihapus — penarikan selesai 1 Des, bukan satu dari 33 cerita. Diganti `01:57 Sydney max 41.7°C` (jam peristiwa: BoM 12:57 AEDT = 01:57 UTC, cerita #11).
- `15:30 US jobs` (jam terbit Al Jazeera) → `13:30` (jam peristiwa: rilis BLS 08:30 EST = 13:30 UTC).
- Sisa tiga entri tetap jam terbit artikel 4 Des (02:14 Guardian, 10:24 Al Jazeera, 12:55 Kyiv Independent) — dicatat jujur di sini, seperti pola v16; tidak ada entri yang harinya salah (semua peristiwa/terbit 4 Des).

| Jam (UTC) | Entri | Jenis jam | Sumber |
|---|---|---|---|
| 01:57 | Sydney max 41.7°C | Jam peristiwa | BoM 12:57 AEDT |
| 02:14 | Heatwave | Jam terbit artikel | The Guardian 02:14 UTC |
| 10:24 | UK–France summoned | Jam terbit artikel | Al Jazeera 10:24 UTC |
| 12:55 | Kyiv: 11 killed | Jam terbit artikel | Kyiv Independent 12:55 UTC |
| 13:30 | US jobs −6,000 | Jam peristiwa | BLS 08:30 EST |
| 23:05 | Consilium statement | Jam peristiwa | Consilium 23:05 |

### Wajib #4 — DATE CHECK: Russia night attack masuk (opsi (a) QA v1)
- Baru (912,9px di 12px, assert ≤976px di `main.py`): `Fujian (5 Dec) · Reko Diq (5 Dec) · Waltz (5 Dec) · Farafra (29 Nov) · Senegal (3 Dec) · UBL (3 Dec) · Russia attack (5 Dec)` — "Bulikula (3 Dec)" ditukar keluar, "Fujian fire"→"Fujian", "Senegal boat"→"Senegal". Tidak ada teks terpotong (dicek 2x).
- "Russia attack (5 Dec)" = serangan besar Rusia malam 4–5 Des (artikel terbit 5 Des). Bulikula tetap ada di daftar lengkap di bawah ini.

### Minor #5–#9 (semua diperbaiki)
- #5 WHY #2: "a rate hike is now expected as job growth stalls" → **"a rate hike is still expected despite stalling job growth"** (2 baris, dicek 2x).
- #6 ALSO Nepal: → **"Nepal toll 5,366; 3,915 missing dead"** (1 baris; versi panjang QA "Nepal flood toll 5,366; 3,915 missing declared dead" tidak muat — 2 baris — jadi "flood" dan "declared" dipangkas, kedua angka dipertahankan).
- #7 ALSO Riyadh: tag "RIYADH — MISSILE"→"RIYADH", teks → **"Saudi intercepts Houthi cruise missile"** (1 baris; "cruise" kini masuk).
- #8 ALSO #1: → **"Ukraine, Europe ready; US joins talks"** (1 baris; AS peserta konsultasi, bukan penandatangan — sesuai Fakta Eropa Timur #1).
- #9 Sydney: termometer di `assets/sydney.svg` diturunkan 10 unit (tabung y54→64, merkuri y58→68, tick 72/82/92→82/92/102; bulb tetap cy=112) lalu `raster/sydney.png` di-raster ulang dengan cairosvg 2.9.1 — terverifikasi byte-identik sebelum edit, diff sesudah edit hanya 233px di area termometer (x397–408, y53–105). Termometer kini utuh di bawah pill OFFICIAL (dicek 3x).

### DATE CHECK — daftar lengkap (footer + README)
Footer v2: Fujian (5 Des) · Reko Diq (5 Des) · Waltz (5 Des) · Farafra (29 Nov) · Senegal boat (3 Des) · UBL (3 Des) · Russia night attack 4–5 Des (artikel 5 Des). Ditambah yang hanya di README: Bulikula Fiji (pengumuman 3 Des); pemadam kebakaran Astana (Geo.tv 5 Des 01:08); Bougainville tolak self-government (3 Des); IMF Sri Lanka $340 jt (2 Des). Aturan: tanggal terbit.

### Verifikasi v2 (Builder, 2026-12-05)
- Render 2× md5 identik: `7b5aed373d52e853db7e12130b9d2bca` (render awal sebelum minor #9: `056f5bf0…`, 2× identik juga).
- 1024×1024, 298.578 byte (<1 MiB), tanpa network, tanpa mockup.
- `main.py` asserts lolos: headline ≤2 baris, deck ≤2 baris, WHY ≤2 baris, ALSO 1 baris/item, gap pin ≥2px, pin #1 overlap darat >0,40, font ≥10px, stats right edge x=1000, ALSO right edge ≤1000, DATE CHECK ≤976px (assert baru v2).
- Cek zoom: headline #6 (3x), WHY #2 (2x), pin #8/#9 (2x + 6x), UTC strip (3x), DATE CHECK (2x), ALSO #1/#20/#22 (3x), kartu #11 Sydney (3x).
- File 5 Des tidak disentuh; `entry-v1-81350fcc.png` utuh (md5 `81350fcc…`).
- Belum submit, belum repo GitHub — menunggu QA v2.

## §v1 — isi & keputusan Builder

### Main 11 (featured #1–3, standar #4–11)

| # | Cerita | Koreksi Fakta yang diterapkan |
|---|---|---|
| 1 | Kyiv — Russia attacks kill 11, injure 77 | Angka = total 24 jam 3–4 Des, snapshot 12:55 UTC; tulis "over past day (Dec 3–4)". Sumber: The Kyiv Independent |
| 2 | US sheds 6,000 jobs; jobless rate falls to 4.0% | Ekspektasi +90.000, revisi Sep–Okt −78.000, Fed 8–9 Des. Sumber: Reuters |
| 3 | RBI hikes repo rate 50bp to 6% | Terbesar sejak Sept 2022, vote 5–1, CPI Okt 6,09%, PDB Q2 7,9%. Sumber: The Hindu |
| 4 | Papua unrest: 64 dead, 11,111 flee | Total 64 = 62 Papua + 2 Kendari; "diduga dipicu hoaks" (kata polisi: "dugaan sementara"). Sumber: BSI/AFU |
| 5 | Nvidia misses 10-Q; shares −7.8% | Tenggat 4 Des terlewat, "material weaknesses", probe sejak 8 Nov, perpanjangan s.d. 9 Des. Sumber: WSJ/TechCrunch |
| 6 | US destroys Iranian mine-laying drone (Hormuz) | Framing "diduga" (klaim CENTCOM) dipertahankan di deck; 21 serangan ditulis "dilaporkan" — tidak masuk kartu karena ruang, lihat README ini. Sumber: Gulf News/Reuters |
| 7 | Storm floods Gaza; UN chief urges aid | Pernyataan Guterres 3 Des (diliput 4 Des); tudingan Board of Peace ke Hamas = klaim (tidak masuk kartu karena ruang). Sumber: Al Jazeera |
| 8 | Kim returns after first China state visit | Kunjungan ke-7 ke China, pertama berstatus state visit; bertemu Xi 1–2 Des, Tianjin; pulang dini hari 4 Des. Sumber: Yonhap/Korea Herald |
| 9 | Yoon sentence cut to 23 years on appeal | 30→23 tahun; putusan banding, bukan final; perkara makar diputus 26 Jan 2027. Sumber: Yonhap |
| 10 | Ethiopia scraps PM post for presidency | Parlemen setujui sistem presidensial 4 Des; Abiy dilantik 9 Apr 2027, bisa berkuasa sampai 2039; Pasal 39 dihapus. Sumber: The Week (AP) |
| 11 | Sydney hits 41.7°C; total fire ban in place | Suhu maks final 41,7°C di Sydney Airport 12:57 AEDT; fire ban berlaku Jumat 4 Des. Sumber: The Guardian/BoM |

ALSO 22: sesuai `research/selection-33.md` (urutan sama; kiri 1–11, kanan 12–22).
Perubahan redaksi vs seleksi (agar muat 1 baris, makna sama): Poland "eastern flank" →
"air defences"; Russia "UK–France ambassadors" → "UK–France envoys"; Germany →
"veto-proof Ukraine aid"; Woolworths → "~14M records breached" (ukuran database,
korban masih dinilai); Japan → "¥70tn defence plan" (BELUM FINAL — kata "weighs");
EgyptAir → "resumes Syria flights"; Gambia → "Barrow seeks third term"; Riyadh →
"Saudi intercepts Houthi missile" (cruise missile — kata "cruise" terpotong ruang,
fakta lengkap di seleksi); Nepal → "declares 3,915 missing dead" (total resmi 5.366
di seleksi).

### UTC strip (6 entri — campuran jam peristiwa + jam terbit, TIDAK ada jam karangan)

| Jam (UTC) | Entri | Jenis jam | Sumber |
|---|---|---|---|
| 02:14 | Heatwave | Jam terbit artikel | The Guardian 02:14 UTC |
| 07:09 | MINURSO pullout | Jam terbit artikel | Maghrebi 07:09 UTC |
| 10:24 | UK–France summoned | Jam terbit artikel | Al Jazeera 10:24 UTC |
| 12:55 | Kyiv: 11 killed | Jam terbit artikel | Kyiv Independent 12:55 UTC |
| 15:30 | US jobs −6,000 | Jam terbit artikel | Al Jazeera 15:30 UTC |
| 23:05 | Consilium statement | Jam peristiwa | Consilium 23:05 |

Strip v16 tanggal 5 memakai pola campuran yang sama (jam terbit + jam peristiwa).

### DATE CHECK — NOT 4 DEC, LEFT OUT

Footer (dipadatkan agar muat 1 baris): Fujian fire (5 Dec) · Reko Diq (5 Dec) ·
Waltz (5 Dec) · Farafra (29 Nov) · Senegal boat (3 Dec) · UBL (3 Dec) · Bulikula (3 Dec).
Daftar lengkap kandidat dari `research/fakta-60.md`: kebakaran terowongan Jikeng,
Fujian (artikel 5 Des); sandera tambang Reko Diq (mayoritas media 5 Des);
penunjukan Mike Waltz sebagai press secretary (AP 5 Des 00:11 EST); permukiman
prasejarah Farafra (29 Nov); kapal migran Senegal (artikel 3 Des); serangan besar
Rusia malam 4–5 Des (artikel 5 Des); pemadam kebakaran Astana (Geo.tv 5 Des 01:08);
UBL Pakistan (Geo.tv 3 Des); Bulikula Fiji (pengumuman 3 Des); Bougainville tolak
self-government (3 Des); IMF Sri Lanka $340 jt (2 Des). Aturan: tanggal terbit.

### Pin peta — reverse-geocode (Nominatim, sebelum render)

Peta equirectangular 600×300 yang sama dengan v16; pusat pin = lat/lon asli,
bukan perkiraan. Semua 11 terverifikasi:

| Pin | Lokasi | Koordinat | Nominatim |
|---|---|---|---|
| 1 | Kyiv | 50.45N, 30.52E | Kyiv, Ukraine |
| 2 | Washington DC | 38.90N, 77.04W | Washington, District of Columbia, United States |
| 3 | Mumbai | 19.08N, 72.88E | Mumbai, Maharashtra, India |
| 4 | Wamena (Papua) | 4.10S, 138.95E | Wamena, Jayawijaya, Highland Papua, Indonesia |
| 5 | Santa Clara, CA | 37.35N, 121.95W | Santa Clara, California, United States |
| 6 | Selat Hormuz | 26.50N, 56.50E | Oman (nearest land — titiknya perairan terbuka selat Iran/Oman) |
| 7 | Gaza | 31.50N, 34.47E | Gaza Governorate, Palestinian Territories |
| 8 | Pyongyang | 39.04N, 125.75E | Moranbong District, P'yŏngyang, North Korea |
| 9 | Seoul | 37.57N, 126.98E | Jongno-gu, Seoul, South Korea |
| 10 | Addis Ababa | 9.01N, 38.75E | Kirkos, Addis Ababa, Ethiopia |
| 11 | Sydney | 33.87S, 151.21E | Sydney, New South Wales, Australia |

Klaster & kompromi (didokumentasikan jujur, bukan disembunyikan):
- #1/#7 16,13px → r7 + r6 (gap 3,13px); #3/#6 15,00px → r6 + r6 (gap 3,00px);
  #7/#10 19,07px → r6 + r7 (gap 6,07px). Semua gap ≥2px, di-assert di `main.py`.
- #8/#9 Pyongyang–Seoul hanya 1,6px di skala entry — dua cakram TIDAK MUNGKIN
  duduk di titik benar (butuh 12px). Kompromi: #8 tepat di Pyongyang; cakram #9
  digeser 13px ke selatan (ke laut) dengan leader putih 1px menuju titik benar
  Seoul (yang tertutup cakram #8 di skala ini). Gap #8/#9 = 4,25px.
- "10" fs11 di r7 (tinta 12px) — terbaca "10" di 1x, cacat v6 tanggal 5
  ("10" jadi "0") tidak terulang. "11" fs16 di r11 (seperti v16).
- Pin #1 (Kyiv, daratan) overlap darat di-assert >0,40 di `main.py`.

### Adegan ilustrasi baru (11 SVG, bukan clip-art generik)

| # | Adegan |
|---|---|
| 1 Kyiv | Kota malam + rudal/asap/api, kubah emas gereja |
| 2 US jobs | Grafik batang pekerjaan turun + panah merah + gedung kantor |
| 3 RBI | Gedung bank berkolom + ₹ emas + batang naik |
| 4 Papua | Desa honai + pegunungan + orang bawa buntalan |
| 5 Nvidia | Chip + grafik saham turun merah |
| 6 Hormuz | Selat diapit tebing + drone boat + kapal patroli |
| 7 Gaza | Badai + hujan + tenda terendam + petir |
| 8 Kim | Kereta hijau + skyline Beijing |
| 9 Yoon | Pengadilan + timbangan keadilan + palu |
| 10 Ethiopia | Parlemen + bendera Ethiopia + akasia |
| 11 Sydney | Opera House + matahari + termometer merkuri tinggi |

Perbaikan setelah cek zoom 2x: kapal patroli Hormuz digeser agar tidak tertutup
pill CONFIRMED; termometer Sydney diturunkan agar tidak tertutup pill OFFICIAL;
bulan Kyiv digeser agar tidak tertutup pill CONFIRMED. Masih vektor, bukan
foto-realistis (keterbatasan template yang sama seperti v16).

### Aturan desain v16 yang dipertahankan

Gap stats→featured 14px; 1 badge/kartu (kanan atas ilustrasi, outline putih 1px);
sumber kartu + ALSO warna MERAH rata kanan; headline DejaVuSerif-Bold (featured
21px, standar 18px); emas (170,100,0); deck leading 14px; label stats leading
11px; footer center vertikal; kicker (235,105,80). Font terkecil yang digambar
10px (pin r5/fs10, badge 10px, sumber 10px) — TIDAK ada font <10px.
Pengecualian yang dicatat: angka stats "−6,000"/"−7,8%" ditulis dengan hyphen
ASCII "-" karena NotoSans-Bold tidak punya glif U+2212 (muncul kotak tofu);
"−" (U+2212) tetap dipakai di headline/deck/subtitle/UTC (DejaVu, render benar).

## Verifikasi v1 (Builder, 2026-12-05)

- Render 3× (sebelum perbaikan adegan) md5 identik; render 2× setelah perbaikan
  adegan md5 identik: `81350fcc8de6afe0699ca09bebcc5368`.
- 1024×1024, 299.628 byte (<1 MiB), tanpa network, tanpa mockup.
- `main.py` asserts lolos: headline ≤2 baris, deck ≤2 baris, WHY ≤2 baris,
  ALSO 1 baris/item, gap pin ≥2px, pin #1 overlap darat >0,40, font ≥10px,
  stats right edge x=1000, ALSO right edge ≤1000.
- Cek zoom 2x per zona (header, stats, kartu featured/standar, peta, ALSO,
  footer) + peta 4x (digit pin 1–11 terbaca, "10" dan "11" utuh).
- raster/map.png md5 identik dengan v16 (`37f7ecaf0f09b0fab97dd919e02b2abe`) —
  peta Natural Earth yang sama, di-render ulang dari `assets/map.svg`.
- Belum submit, belum repo GitHub — menunggu QA.
