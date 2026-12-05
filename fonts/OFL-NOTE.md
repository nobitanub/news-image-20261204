# Vendored fonts — licences
All four fonts in this folder are under the SIL Open Font License 1.1
(OFL-1.1) and may be redistributed with the entry:
- `NotoSerifDisplay-Black.ttf` — Google Fonts / Noto project (OFL-1.1);
  page title only (48px).
- `NotoSerif-Bold.ttf` — Google Fonts / Noto project (OFL-1.1); all
  headlines (featured 21px, standard 18px). v4 (nobi 2026-12-06,
  dipilih setelah diskusi): replaces DejaVuSerif-Bold — tema koran
  tetap, goresan lebih ringan dan lebih terbaca. Semua headline muat
  2 baris (featured #1–3: 2 baris @21px; standar: 2 baris @18px).
- `NotoSans-Regular.ttf` — Google Fonts / Noto project (OFL-1.1);
  decks, ALSO rows, stats labels, UTC strip, footer (10–11px). v4:
  replaces DejaVuSans — lebih bersih dan tidak terlalu lebar (ALSO
  terburuk 307,2px/330 kiri, 302,8px/320 kanan; DATE CHECK 912,9/976).
- `NotoSans-Bold.ttf` — Google Fonts / Noto project (OFL-1.1);
  cats, badges, pin digits, stat numbers, labels (10–21px).
Builder: copy these four files into the entry repo under `fonts/` and
include the OFL-1.1 licence text there. Never rely on the grader image's
system fonts, and never reference absolute font paths. (The Noto files
were copied from this VM's fonts-noto-core package,
/usr/share/fonts/truetype/noto/ — upstream https://github.com/googlei18n/noto-fonts,
SIL OFL 1.1, same files, bundled locally.)
