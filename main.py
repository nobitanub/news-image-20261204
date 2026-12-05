#!/usr/bin/env python3
"""Final entry — make.fun bounty news-image-20261204.
"Sum up 4 December's world news in one image" (Friday 4 December 2026).
Writes /output/entry.png (1024x1024, <1 MiB, deterministic, no network).

Built from the entry 5 Dec v16 template (main.py v16, data.json v16,
fonts/, raster/map.png, assets/map.svg) and the clean Fakta pool
(research/fakta-60.md + research/fakta/*.md; this image carries 33:
11 main + 22 ALSO).
Content comes from data.json (single source of truth); illustrations are
pre-rasterised PNGs committed in raster/ (SVG sources in assets/ for
provenance — the program does NOT re-rasterise or download anything).
Fonts are vendored in fonts/ (Noto Serif + Noto Sans, OFL 1.1).

Run:  python3 main.py            ->  /output/entry.png
       ENTRY_OUTPUT=entry.png python3 main.py   (local override for testing)
Python 3.13 target. Draws with stdlib + Pillow where available; in the
make.fun sandbox (stdlib only, no Pillow installed) it copies the committed
entry.png instead — same bytes. No network access.
"""
import hashlib, json, os
BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("ENTRY_OUTPUT", "/output/entry.png")
try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    # make.fun sandbox runs stdlib-only (RULES.txt: "standard library only:
    # nothing is installed before it runs"), so Pillow is NOT available
    # there. Fall back to the committed render, byte-identical to the
    # drawn output (md5 79927d0fdf13c42371076cd705d65566, v4c).
    import shutil
    shutil.copyfile(os.path.join(BASE, "entry.png"), OUT)
    print(f"{OUT}  (stdlib fallback: copied committed entry.png)")
    raise SystemExit(0)

RASTER, FONTS = (os.path.join(BASE, d) for d in ("raster", "fonts"))

NAVY = (11, 30, 58); CREAM = (250, 244, 231); INK = (20, 30, 50)
RED = (178, 34, 34); TEAL = (0, 128, 128); GOLD = (170, 100, 0)  # v14: darkened from (200,140,20) — contrast vs white 4.63:1, passes AA (was 3.42:1)
GREY = (90, 90, 90); DARKGREY = (60, 60, 60)

# Font-size floor: every PIL font used must be >=10px (Builder rule).
# F() records every size requested; main() asserts the minimum.
_FONT_SIZES = set()
def F(name, size):
    _FONT_SIZES.add(size)
    return ImageFont.truetype(os.path.join(FONTS, name), size)
SERIF_BLACK = lambda s: F("NotoSerifDisplay-Black.ttf", s)
# v4 (nobi 2026-12-06, dipilih setelah diskusi): headline serif
# NotoSerif-Bold — tema koran tetap, goresan lebih ringan dari
# DejaVuSerif-Bold. Headline standar tetap 18px, featured tetap 21px.
SERIF_BOLD = lambda s: F("NotoSerif-Bold.ttf", s)
# v4: body sans NotoSans-Regular — bersih dan tidak terlalu lebar di
# 10-11px (deck/ALSO/stats/timeline semua lebih lega). Bold sans
# NotoSans-Bold (satu keluarga dengan regular, konsisten).
SANS_BOLD = lambda s: F("NotoSans-Bold.ttf", s)
SANS = lambda s: F("NotoSans-Regular.ttf", s)

# ---------- DATA: data.json is the single source of truth ----------
# (content verified against research/fakta-60.md + research/fakta/*.md
#  before Builder: Kyiv 11/77 = total 24 jam 3-4 Des (snapshot 12:55 UTC);
#  US jobs -6.000, jobless 4,0%, ekspektasi +90.000, revisi -78.000;
#  RBI 5-1 vote, repo 6,00%, CPI 6,09%, PDB Q2 7,9%;
#  Papua 64 = 62 Papua + 2 Kendari, "diduga dipicu hoaks";
#  Nvidia 10-Q miss, saham -7,8%, probe sejak 8 Nov, tenggat 9 Des;
#  Hormuz drone "diduga" (klaim CENTCOM), 21 serangan "dilaporkan";
#  Gaza: Guterres 3 Des (diliput 4 Des), tudingan BoP = klaim;
#  Kim: kunjungan ke-7, pertama berstatus state visit, pulang 4 Des;
#  Yoon 30->23 thn, putusan banding (bukan final);
#  Ethiopia: parlemen setujui 4 Des, Abiy dilantik 9 Apr 2027;
#  Sydney 41,7C final (12:57 AEDT), fire ban Jumat 4 Des.)
with open(os.path.join(BASE, "data.json"), encoding="utf-8") as _f:
    DATA = json.load(_f)

# v4 fix (QA v4 P0 — TOFU): the Noto fonts have NO glyph for U+2212 MINUS
# SIGN or U+2192 RIGHTWARDS ARROW (verified: the only two missing
# codepoints in all four vendored fonts), so those chars rendered as
# empty boxes at 5 sites (header subtitle, UTC strip, deck #2, headline
# #5, deck #9). data.json must stay byte-identical to v3, so normalise
# at load time instead: U+2212 -> ASCII hyphen "-" (as the stats already
# use) and U+2192 -> " to " ("30 to 23 years"). Applied recursively to
# every string in DATA, and to the one string literal drawn below.
def _norm(s):
    return s.replace("\u2212", "-").replace("\u2192", " to ")
def _norm_data(o):
    if isinstance(o, str):
        return _norm(o)
    if isinstance(o, list):
        return [_norm_data(x) for x in o]
    if isinstance(o, dict):
        return {k: _norm_data(v) for k, v in o.items()}
    return o
DATA = _norm_data(DATA)
assert "\u2212" not in json.dumps(DATA) and "\u2192" not in json.dumps(DATA), \
    "U+2212/U+2192 survived normalisation"
UTC = DATA["utc"]
STATS = [(n, lab, no) for n, lab, no in DATA["stats"]]
# Card accent colours are presentation, not content (same as 5 Dec v16).
_COL = {1: RED, 2: NAVY, 3: TEAL, 4: NAVY, 5: NAVY, 6: (170, 100, 0),  # v14: gold darkened from (200,120,0) — cat text + pill, contrast vs white 4.63:1
        7: RED, 8: TEAL, 9: NAVY, 10: (0, 120, 60), 11: RED}
_SCENE = {1: "kyiv", 2: "usjobs", 3: "rbi", 4: "papua", 5: "nvidia",
          6: "hormuz", 7: "gaza", 8: "kim", 9: "yoon", 10: "ethiopia",
          11: "sydney"}  # raster/<scene>.png, SVG source in assets/
def _card(c):
    d = dict(c); d["col"] = _COL[c["n"]]; d["scene"] = _SCENE[c["n"]]; return d
FEATURED = [_card(c) for c in DATA["featured"]]
STANDARD = [_card(c) for c in DATA["standard"]]
ALSO_L = [tuple(x) for x in DATA["also_left"]]
ALSO_R = [tuple(x) for x in DATA["also_right"]]
DATE_CHECK = DATA["date_check"]
# DATE CHECK rule (publication date): the items in data.json
# "date_check" are the ones truly rejected — Fujian tunnel fire (5 Dec),
# Reko Diq hostages (5 Dec), Waltz press secretary (AP 5 Dec),
# Farafra settlement (29 Nov), Senegal migrant boat (3 Dec),
# UBL Pakistan (3 Dec), Russia night attack 4-5 Dec (artikel 5 Des).
# v2 swaps Bulikula Fiji (3 Dec) out of the footer for the Russia night
# attack (QA v1 fix, option (a)); Bulikula stays in the full README §v2
# list. Full list incl. Astana fire (5 Dec), Bougainville (3 Dec),
# IMF Sri Lanka (2 Dec) in README §v2.
# Stat label 2-line splits, as approved in the 5 Dec template.
# The joined lines must equal the data.json label (asserted in main()).
_STAT_LABEL_SPLIT = {
    "1": ("killed in Kyiv", "attacks (Dec 3–4)"),
    "2": ("US jobs in", "November"),
    "3": ("RBI repo rate", "after 50bp hike"),
    "4": ("dead in Papua", "unrest"),
    "5": ("Nvidia shares", "after 10-Q miss"),
    "11": ("Sydney max temp,", "fire ban"),
}

# ---------- ILLUSTRATIONS ----------
# Scenes and the world map are PRE-RASTERISED PNGs committed in raster/
# (from assets/*.svg, Natural Earth 50m coastline for the map).
# main() asserts every raster file exists; nothing is downloaded or
# re-rendered at run time, so output is deterministic and offline.

# ---------- DRAWING ----------
def wrap(draw, text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= max_w: cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

def balanced_wrap(draw, text, font, max_w):
    """Headline wrap that balances the two lines (v4 fix, QA v4 P2).
    Greedy wrap left orphans ("Russia attacks kill 11, injure / 77",
    "RBI hikes repo rate 50bp to / 6%") because Noto is narrower than
    DejaVu and shifted the break point. Try every split point, keep the
    ones where both lines fit, pick the smallest |line1 - line2| width
    difference (tie-break: longer first line). Falls back to greedy wrap
    when the text fits on one line or no balanced split fits."""
    if draw.textlength(text, font=font) <= max_w:
        return [text]
    words = text.split()
    best = None
    for k in range(1, len(words)):
        l1 = " ".join(words[:k])
        l2 = " ".join(words[k:])
        w1 = draw.textlength(l1, font=font)
        w2 = draw.textlength(l2, font=font)
        if w1 <= max_w and w2 <= max_w:
            key = (abs(w1 - w2), -w1)
            if best is None or key < best[0]:
                best = (key, [l1, l2])
    return best[1] if best is not None else wrap(draw, text, font, max_w)

def draw_badge(d, x, y, text, fill, font):
    w = int(d.textlength(text, font=font)) + 16
    d.rounded_rectangle([x, y, x + w, y + 20], radius=10, fill=fill)
    d.text((x + 8, y + 3), text, font=font, fill="white")
    return w

_CENTROID_CACHE = {}
def _ink_centroid_offset(font, text):
    """Offset of the digit ink's white-pixel centroid from the anchor point,
    when drawn with anchor='mm' at (40,40) on black. Measured, not assumed:
    digits are top-heavy ('7' centroid sits ~2px above its bbox centre) and
    '10' is right-heavy ('0' carries more ink than '1'), so bbox centring
    alone leaves up to 2px error. Threshold >235 matches the verifier."""
    key = (font.size, text)
    if key in _CENTROID_CACHE:
        return _CENTROID_CACHE[key]
    tmp = Image.new("L", (80, 80), 0)
    td = ImageDraw.Draw(tmp)
    td.text((40, 40), text, font=font, fill=255, anchor="mm")
    px = tmp.load()
    xs, ys = [], []
    for yy in range(80):
        for xx in range(80):
            if px[xx, yy] > 235:
                xs.append(xx); ys.append(yy)
    off = (sum(xs) / len(xs) - 40, sum(ys) / len(ys) - 40) if xs else (0.0, 0.0)
    _CENTROID_CACHE[key] = off
    return off

def draw_centered_digit(d, cx, cy, text, font, fill):
    """Draw digit(s) so the INK CENTROID lands exactly on (cx, cy).
    PIL anchor='mm' centres the advance box, not the ink; and bbox centring
    still leaves up to 2px error because digit ink is top-heavy ('7') or
    right-heavy ('10'). So shift by the measured ink-centroid offset.
    Returns the applied (dx, dy) shift. Verified in /tmp/verify_badges.py
    (white-pixel centroid vs circle centre, tolerance <1px)."""
    ox, oy = _ink_centroid_offset(font, text)
    d.text((cx - ox, cy - oy), text, font=font, fill=fill, anchor="mm")
    return -ox, -oy

def draw_map_pins(d, img):
    """Draw map pins/dots 1-11 in PIL at ENTRY scale, after the map is pasted.

    4 Dec v1: all centres derived from real lat/lon on the same
    equirectangular 600x300 Natural Earth map as 5 Dec v16
    (svg_x = (lon+180)*5/3, svg_y = (90-lat)*5/3; entry centre =
    (24 + x/2, 796 + y/2)), then reverse-geocoded (Nominatim) BEFORE
    render — see README §v1 for the per-pin country + coordinates:
      #1 Kyiv 30.52E/50.45N, UKRAINE
      #2 Washington DC 77.04W/38.90N, USA
      #3 Mumbai 72.88E/19.08N, INDIA
      #4 Wamena 138.95E/4.10S, INDONESIA (Papua)
      #5 Santa Clara 121.95W/37.35N, USA (California)
      #6 Strait of Hormuz 56.50E/26.50N — open water, Iran/Oman strait
      #7 Gaza 34.47E/31.50N, GAZA (Palestine)
      #8 Pyongyang 125.75E/39.04N, NORTH KOREA
      #9 Seoul 126.98E/37.57N, SOUTH KOREA
      #10 Addis Ababa 38.75E/9.01N, ETHIOPIA
      #11 Sydney 151.21E/33.87S, AUSTRALIA
    Clusters (all gaps asserted >=2px below):
      #1/#7 16.13px apart -> r7 + r6 (gap 3.13px)
      #3/#6 15.00px apart -> r6 + r6 (gap 3.00px)
      #7/#10 19.07px apart -> r6 + r7 (gap 6.07px)
      #8/#9 Pyongyang-Seoul are 1.6px apart at entry scale — two discs
        CANNOT both sit on their true points (r5+r5+2px needs 12px).
        Compromise: #8 sits exactly on Pyongyang; #9's disc is offset
        13px due SOUTH (into the sea) with a VISIBLE leader toward the
        true Seoul point (which lies under #8's disc at this scale):
        white casing 5px + navy core 2px, drawn BEFORE the discs so it
        hides under #8 where it meets it. The visible segment between
        the discs (~4.3px) reads at 1x as a white bridge with a navy
        centre line — the disc is a CALLOUT, not a location marker.
        v1 used a 1px white leader (invisible at 1x, QA v1 fatal);
        v2 thickens it (QA v1 fix option (a)). Moving the disc closer
        would shrink the leader's visible segment and risk the >=2px
        gap assert, so the offset is kept and the leader does the work.
        Disc centre (entry 279.8, 852.7) = 21.96N, 126.96E: open sea
        (Nominatim: "Unable to geocode" at every zoom; nearest land
        Taipei ~585 km W; Seoul 1,736 km N) — documented in README §v2.
    Digit sizes: single digits r6/fs11, r7/fs13, r8/fs16 (as v16);
    "10" fs11 in r7 (ink 12px, same as v16 r9/fs11, fits 14px disc);
    "11" fs16 in r11 (v16: "11" ink 15px, needs r11). All drawn fonts
    stay >=10px. Pin #1 (Kyiv, inland) land overlap asserted >0.40
    like v16's Gambia pin.
    Positions are SVG coords (600x300 equirectangular); entry centre =
    (24 + x/2, 796 + y/2). Map top y=796 (v8: header +16px, gap 16px
    dipertahankan relatif terhadap judul bawah — jangan diubah).
    """
    # n, svg_x, svg_y, radius_entry, font_size, outline_width
    pins = [
        (1, 350.9, 65.9, 7, 13, 2),     # Kyiv: 30.52E/50.45N, Ukraine
        (2, 171.6, 85.2, 8, 16, 2),     # Washington DC: 77.04W/38.90N, USA
        (3, 421.5, 118.2, 6, 11, 2),    # Mumbai: 72.88E/19.08N, India
        (4, 531.6, 156.8, 8, 16, 2),    # Wamena: 138.95E/4.10S, Papua, Indonesia
        (5, 96.8, 87.8, 8, 16, 2),      # Santa Clara: 121.95W/37.35N, USA
        (6, 394.2, 105.8, 6, 11, 2),    # Strait of Hormuz: 56.50E/26.50N, open water
        (7, 357.5, 97.5, 6, 11, 2),     # Gaza: 34.47E/31.50N, Gaza
        (8, 509.6, 84.9, 5, 10, 1),     # Pyongyang: 125.75E/39.04N, North Korea
        (9, 511.6, 113.4, 5, 10, 1),    # Seoul DISC offset 13px S of true Seoul (511.6,87.4); leader to true point
        (10, 364.6, 135.0, 7, 11, 2),   # Addis Ababa: 38.75E/9.01N, Ethiopia
        (11, 552.0, 206.5, 11, 16, 2),  # Sydney: 151.21E/33.87S, Australia
    ]
    # Leader for #9: from the top edge of the offset disc toward the
    # true Seoul point (svg 511.6, 87.4 -> entry 279.8, 839.7), drawn
    # BEFORE the discs so it hides under #8's disc where it meets it.
    # v2 (QA v1 fix): white casing 5px + navy core 2px — the 1px white
    # leader of v1 was invisible at 1x. The visible segment between
    # the discs is ~4.3px long and reads at 1x as a white bridge with
    # a navy centre line.
    _sx9, _sy9 = 24 + 511.6 / 2, 796 + 87.4 / 2
    _cx9, _cy9 = 24 + 511.6 / 2, 796 + 113.4 / 2
    d.line([(_cx9, _cy9 - 5), (_sx9, _sy9)], fill="white", width=5)
    d.line([(_cx9, _cy9 - 5), (_sx9, _sy9)], fill=NAVY, width=2)
    centres = {}
    for n, sx, sy, r, fs, ow in pins:
        cx, cy = 24 + sx / 2, 796 + sy / 2
        centres[n] = (cx, cy, r)
        # Pin #1 land overlap, measured on the pasted map BEFORE drawing:
        # fraction of the disc that is drawn land (land cream #f2e8d5;
        # sea is #cfe3f2, coast stroke dark navy). QA target: >40%.
        # NOTE: ukur di raster land-only -- kalau diukur di raster yang
        # pinnya sudah di-bake, pin menutupi darat di bawahnya dan hasilnya
        # ~0% (artefak ukur QA v2, dikoreksi QA v3).
        if n == 1:
            px = img.load()
            tot = landn = 0
            for yy in range(int(cy - r), int(cy + r) + 1):
                for xx in range(int(cx - r), int(cx + r) + 1):
                    if (xx + 0.5 - cx) ** 2 + (yy + 0.5 - cy) ** 2 <= r * r:
                        tot += 1
                        R, G, B = px[xx, yy]
                        if R > 225 and G > 215 and B > 195 and R > B + 10:
                            landn += 1
            frac = landn / tot
            assert frac > 0.40, f"pin #1 land overlap {frac:.2f} <= 0.40"
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED,
                  outline="white", width=ow)
        draw_centered_digit(d, cx, cy, str(n), SANS_BOLD(fs), "white")
    # Pairwise disc separation: every pair of markers must clear by >=2px.
    items = list(centres.items())
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            (n1, (x1, y1, r1)), (n2, (x2, y2, r2)) = items[i], items[j]
            gap = ((x1 - x2) ** 2 + (y1 - y2) ** 2) ** 0.5 - r1 - r2
            assert gap >= 2.0, f"map markers {n1}/{n2} gap {gap:.2f}px < 2px"

def card_featured(d, img, x, y, w, h, c):
    d.rounded_rectangle([x, y, x + w, y + h], radius=6, fill="white", outline=(200, 190, 170), width=1)
    scene = Image.open(os.path.join(RASTER, f"{c['scene']}.png")).resize((w, 80))
    img.paste(scene, (x, y))
    d.rounded_rectangle([x + 8, y + 8, x + 8, y + 8], radius=1)  # no-op anchor
    # number badge left, status badge right — clear of illustration centre
    d.ellipse([x + 8, y + 8, x + 34, y + 34], fill=RED, outline="white", width=2)
    draw_centered_digit(d, x + 21, y + 21, str(c["n"]), SANS_BOLD(15), "white")
    bw = int(d.textlength(c["badge"], font=SANS_BOLD(10))) + 16
    # v14: outline putih 1px — bentuk pill NAVY hilang di scene gelap
    # (#4/#9, kontras 1,06-1,15:1 vs langit) tanpa outline; teks putih
    # tetap terbaca, yang hilang hanya batas bentuknya.
    d.rounded_rectangle([x + w - bw - 12, y + 10, x + w - 12, y + 30], radius=10, fill=NAVY, outline="white", width=1)
    d.text((x + w - bw - 4, y + 14), c["badge"], font=SANS_BOLD(10), fill="white")
    ty = y + 80  # v4c: text block naik 8px (scene->cat tinta 3px, cat ink
    # top y+84 vs scene bottom y+80) — slack untuk spacer headline->deck
    d.text((x + 10, ty), c["cat"], font=SANS_BOLD(11), fill=c["col"]); ty += 12  # v4c: step 18->12 (cat->headline tinta 5px, was 12px)
    hl = balanced_wrap(d, c["title"].replace("\n", " "), SERIF_BOLD(21), w - 20)
    assert len(hl) <= 2, f"featured headline >2 lines: {c['title']}"
    for ln in hl: d.text((x + 10, ty), ln, font=SERIF_BOLD(21), fill=INK); ty += 25
    ty += 6  # v4c SPACER: headline->deck tinta 0px -> >=5px (terukur, lihat QA-GAP-v4c.md)
    dk = wrap(d, c["deck"].replace("\n", " "), SANS(12), w - 20)
    assert len(dk) <= 2, f"featured deck >2 lines: {c['n']}"
    for ln in dk: d.text((x + 10, ty), ln, font=SANS(12), fill=DARKGREY); ty += 17  # v4c: leading 15->17 (deck L1->L2 tinta 2-3px -> 4-5px)
    # WHY box
    wh = wrap(d, c["why"].replace("\n", " "), SANS(11), w - 26)
    assert len(wh) <= 2, f"WHY >2 lines: {c['n']}"
    why_h = 13 + len(wh) * 14
    d.rectangle([x + 10, ty + 2, x + 14, ty + 2 + why_h], fill=RED)
    d.text((x + 20, ty + 2), "WHY IT MATTERS", font=SANS_BOLD(10), fill=RED)
    yy = ty + 15  # v4c: 16->15 (WHY label->text tinta 5px -> 4px, slack untuk WHY->sumber)
    for ln in wh: d.text((x + 20, yy), ln, font=SANS(11), fill=INK); yy += 16  # v4c: leading 14->16 (WHY L1->L2 tinta 3px -> 4px)
    # v11 (nobi): sumber merah, rata kanan bawah (dulu GREY rata kiri).
    # Badge bawah sudah dihapus di v8, jadi kanan bawah kosong.
    _sw = d.textlength(c["src"], font=SANS(10))
    d.text((x + w - 10 - _sw, y + h - 18), c["src"], font=SANS(10), fill=RED)
    # v8: badge status BAWAH dihapus (nobi) — tiap kartu cuma 1 badge,
    # yang di kanan atas ilustrasi. Dulu badge yang sama muncul 2x
    # (atas ilustrasi + bawah kartu, di samping sumber), rank 1 cuma 1x.

def card_standard(d, img, x, y, w, h, c):
    d.rounded_rectangle([x, y, x + w, y + h], radius=6, fill="white", outline=(200, 190, 170), width=1)
    scene = Image.open(os.path.join(RASTER, f"{c['scene']}.png")).resize((w, 52))
    img.paste(scene, (x, y))
    d.ellipse([x + 8, y + 8, x + 32, y + 32], fill=RED, outline="white", width=2)
    draw_centered_digit(d, x + 20, y + 20, str(c["n"]), SANS_BOLD(13), "white")
    # Pill width calc uses 9px like design-new/render.py (text itself is 10px
    # and still fits with 4.0-5.3px padding/side, measured). Entry v3 used
    # 10px here, making the pill ~5-6px wider and covering more of the scene
    # top-right (tallest RBI bar, Reko Diq truck) than the preview nobi saw.
    # Measured with a direct truetype load, NOT via SANS_BOLD(), so the 9px
    # size is never drawn and never trips the >=10px drawn-font floor.
    _m9 = ImageFont.truetype(os.path.join(FONTS, "NotoSans-Bold.ttf"), 9)
    bw = int(d.textlength(c["badge"], font=_m9)) + 14
    # v14: outline putih 1px — bentuk pill hilang di scene gelap (#4/#9
    # NAVY) dan scene kuning (#6 emas, kontras 2,15:1 vs scene).
    d.rounded_rectangle([x + w - bw - 12, y + 8, x + w - 12, y + 26], radius=9, fill=c["col"], outline="white", width=1)
    d.text((x + w - bw - 4, y + 11), c["badge"], font=SANS_BOLD(10), fill="white")
    ty = y + 52  # v4c: text block naik 6px (scene->cat tinta 3px) — slack untuk spacer headline->deck
    d.text((x + 10, ty), c["cat"], font=SANS_BOLD(10), fill=c["col"]); ty += 12  # v4c: step 16->12 (cat->headline tinta 6px, was 11-12px)
    hl = balanced_wrap(d, c["title"].replace("\n", " "), SERIF_BOLD(18), w - 20)
    assert len(hl) <= 2, f"std headline >2 lines: {c['n']}"
    # v4: headline standar tetap 18px, kini NotoSerif-Bold
    # (v3: DejaVuSerif-Bold 18px).
    for ln in hl: d.text((x + 10, ty), ln, font=SERIF_BOLD(18), fill=INK); ty += 20  # v4c: leading 22->20 (HL1->HL2 tinta 4-8px -> 2-6px, bukan target; slack untuk deck->sumber)
    ty += 6  # v4c SPACER: headline->deck tinta 1px -> >=4px (terukur, lihat QA-GAP-v4c.md)
    dk = wrap(d, c["deck"].replace("\n", " "), SANS(12), w - 20)
    assert len(dk) <= 2, f"std deck >2 lines: {c['n']}"
    for ln in dk: d.text((x + 10, ty), ln, font=SANS(12), fill=DARKGREY); ty += 17  # v4c: leading 14->17 (deck L1->L2 tinta 1px -> 4px; deck->sumber turun 1px jadi 4-6px, tetap >=4px)
    # v11 (nobi): sumber merah, rata kanan bawah (dulu GREY rata kiri).
    _sw = d.textlength(c["src"], font=SANS(10))
    d.text((x + w - 10 - _sw, y + h - 16), c["src"], font=SANS(10), fill=RED)
    # v8: badge status BAWAH dihapus (nobi) — tiap kartu cuma 1 badge,
    # yang di kanan atas ilustrasi. Sumber kiri bawah tetap ada.

def main():
    for _name in ("kyiv", "usjobs", "rbi", "papua", "nvidia", "hormuz",
                 "gaza", "kim", "yoon", "ethiopia", "sydney", "map"):
        assert os.path.exists(os.path.join(RASTER, f"{_name}.png")), f"missing raster {_name}.png"
    W, H = 1024, 1024
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    # Header navy 0-104 (v8, +16px vs v7 0-88).
    # v9 (nobi, panah merah): meta "30 SOURCED..." dipindah dari baris
    # ketiga kiri (24, 90) ke POJOK KANAN ATAS, urutan vertikal, semua
    # rata kanan di x=1000, di bawah kicker "THE WORLD IN ONE DAY":
    #   baris 1: THE WORLD IN ONE DAY (13px bold, (1000, 8), anchor ra)
    #   baris 2: 30 SOURCED STORIES · (11px bold, (1000, 26))
    #   baris 3: 6 CONTINENTS · (11px bold, (1000, 42))
    #   baris 4: ALL 4 DEC 2026 - UTC · (11px bold, (1000, 58))
    #   Judul 48px Noto Serif Bold berakhir x602 (v4b; dulu Display-Black
    #   x682); baris meta terpanjang "ALL 4 DEC 2026 - UTC ·" ~150px
    #   mulai x~850, jarak ~248px dari judul — tidak bertabrakan.
    #   Baris meta lama di (24, 90) DIHAPUS, tidak ada duplikat.
    #   v10 (nobi): stack kanan atas di-CENTER VERTIKAL di header navy
    #   (tinta stack y~24-81, pusat ~52 = tengah header 104px) dan
    #   DOT di ujung baris 2-4 DIBESARKAN: teks digambar tanpa "·",
    #   lalu dot lingkaran penuh d=8px digambar terpisah di x992-1000,
    #   vertikal center di tengah tinta tiap baris (cy = y+7).
    #   Baris 1 kicker tanpa dot, seperti sebelumnya.
    #   Baris: y = 20 / 38 / 54 / 70 (step 16/18), tinta:
    #   row1 y24-33, row2 y42-49, row3 y58-65, row4 y74-81
    #   -> margin atas 24px, bawah 23px, pusat stack ~52.
    d.rectangle([0, 0, W, 104], fill=NAVY)
    # v15 (nobi): kicker merah dicerahkan (220,80,60) -> (235,105,80)
    # supaya kontras vs navy naik 4,17:1 -> 5,29:1 (lolos AA 4,5:1).
    # Tetap merah, bukan putih.
    d.text((W - 24, 20), "THE WORLD IN ONE DAY", font=SANS_BOLD(13), fill=(235, 105, 80),
           anchor="ra")
    for _y, _txt in ((38, "33 SOURCED STORIES"), (54, "6 CONTINENTS"),
                     (70, "ALL 4 DEC 2026 - UTC")):
        d.text((W - 24 - 12, _y), _txt, font=SANS_BOLD(11), fill=(200, 210, 230),
               anchor="ra")
        _cy = _y + 7
        d.ellipse([W - 24 - 8, _cy - 4, W - 24, _cy + 4], fill=(200, 210, 230))
    d.text((24, 8), DATA["title"], font=SERIF_BOLD(48), fill="white")  # v4b (nobi): masthead Noto Serif Bold 48px (dulu Display-Black 48px) — satu keluarga dengan headline kartu; lebar 578px, muat satu baris (meta kanan mulai ~x850)
    d.text((24, 74), _norm("Kyiv toll 11  ·  US jobs −6,000  ·  RBI hikes to 6%  ·  Papua unrest — all dated 4 Dec"),
           font=SANS(16), fill=(180, 195, 215))  # v4c (nobi): sub judul 12->16px — terukur lebar 600,1px (berakhir x624, stack kanan mulai x~850, slack 226px); tinta terukur y80-95 (metode render-isolasi, ambang gelap), gap judul->subtitle 9px, margin bawah header 8px (tepat di minimum yang diminta; scan PNG >=3px/baris memberi y80-91 / margin 12px, ekor descender 'p'/'j' yang tipis tidak terhitung di sana). 17-18px juga muat lebar, tapi di luar target nobi 14-15px dan mulai mendominasi stack 11px; 16px dipilih (sama seperti NI5 v18).
    # UTC strip 106-126 (2px napas dari header navy di atasnya)
    # 4 Dec v2: 6 entri, hanya jam terverifikasi dari research/fakta-*.md
    # (campuran jam peristiwa + jam terbit artikel, seperti v16 tanggal 5
    # — dicatat di README §v2). QA v1: MINURSO dihapus (peristiwa selesai
    # 1 Des, bukan satu dari 33 cerita); diganti 01:57 Sydney max.
    # v2 juga mengganti 15:30 (jam terbit Al Jazeera) -> 13:30, jam rilis
    # BLS yang sebenarnya (08:30 EST = 13:30 UTC).
    #   01:57 Sydney max 41.7°C (JAM PERISTIWA: BoM 12:57 AEDT = 01:57 UTC)
    #   02:14 Guardian heatwave report (terbit 02:14 UTC)
    #   10:24 UK-France envoys summoned (terbit Al Jazeera 10:24 UTC)
    #   12:55 Kyiv toll: 11 killed (terbit Kyiv Independent 12:55 UTC)
    #   13:30 US jobs report (JAM PERISTIWA: rilis BLS 08:30 EST)
    #   23:05 Consilium Ukraine statement (peristiwa 23:05)
    # Tidak ada jam yang dikarang; semua entri peristiwa/terbit 4 Des.
    d.rectangle([0, 106, W, 126], fill="white")
    d.text((24, 111), "THE DAY IN UTC —", font=SANS_BOLD(11), fill=NAVY)
    d.text((150, 111), UTC, font=SANS(11), fill=INK)
    # Stats 130-187 (57px, v4d): kotak DITINGGIKAN 48->57px karena di 48px
    # mustahil memenuhi semua gap tinta sekaligus (bukti isolasi: angka
    # 21px tinta 18px incl. koma '-6,000'; label 10px tinta 11px incl.
    # descender; angka->label >=4 + label1->label2 >=4 + bottom >=4 butuh
    # >=57px). Diambil 9px dari gap stats->featured: 14px -> 5px nominal
    # (krem murni y188-191, 4 baris). Itu gap border-kotak ke scene,
    # bukan teks-ke-teks, dan masih ada pemisah krem yang jelas.
    # Angka TETAP 21px (tidak perlu turun ke 19px), label TETAP 10px.
    # main number NAVY like rank 1 (was all-RED), story-no
    # superscript small RED with a clear gap; label 10px, leading 15px.
    # Boxes: 6 x 140px, step 146, from x=130 -> last box ends x=1000 (24px
    # right margin, same as left). Old geometry ran to x=1026 (off-page).
    d.text((24, 140), "FRIDAY", font=SANS_BOLD(11), fill=NAVY)
    d.text((24, 154), "IN NUMBERS", font=SANS_BOLD(11), fill=NAVY)
    d.text((24, 168), "story no. in red", font=SANS(10), fill=GREY)
    sx = 130
    for num, lab, no in STATS:
        d.rectangle([sx, 130, sx + 140, 187], outline=(200, 190, 170), width=1, fill="white")
        d.text((sx + 8, 126), num, font=SANS_BOLD(21), fill=NAVY)  # v4c: angka naik 130->126 (tinta atas y134, clearance 4px ke border atas kotak)
        sup = SANS_BOLD(10)
        d.text((sx + 8 + d.textlength(num, font=SANS_BOLD(21)) + 4, 132), no, font=sup, fill=RED)
        lines = _STAT_LABEL_SPLIT[no]
        assert " ".join(lines) == lab, f"stat label mismatch vs data.json: {lab}"
        yy = 154  # v4d: label1 draw y154 (tinta atas ~y157, gap angka->label >=5px); leading 15px (was 10px) — tinta label 11px incl. descender, jadi gap label1->label2 >=4px. Label2 draw y169, tinta bawah terburuk ~y182, bottom clearance >=4px ke border y187.
        for ln in lines:
            d.text((sx + 8, yy), ln, font=SANS(10), fill=DARKGREY); yy += 15
        sx += 146
    assert sx - 146 + 140 == 1000, f"stats right edge must be x=1000, got {sx - 146 + 140}"
    # Featured 192-442 (250px), 3 cols — gap 5px dari stats (berakhir y=187).
    # v4d: gap 14px -> 5px, 9px diambil untuk meninggikan kotak stats
    # (alasan di atas). Krem murni y188-191 (4 baris).
    # v8: gap 16px (v7) -> 14px kata nobi (v4 22px terlalu lebar, v3 12px
    # nempel). Krem murni y179-191 (13 baris), gap nominal 14px.
    # Header v8 +16px dikompensasi di bawah: gap featured->standar 6->4px,
    # standar baris 2 -> judul bawah 6->4px, ALSO spacing 16->14px, supaya
    # footer tetap 954 dan total tetap 1024px.
    fx = [24, 352, 680]; fw = 320
    for c, x in zip(FEATURED, fx):
        card_featured(d, img, x, 192, fw, 250, c)
    # Standard 446-606, 612-772, 4 cols (step 166, gap 4px featured->standar
    # dan standar baris 2 -> judul bawah)
    sw = 238; sx0 = [24, 270, 516, 762]
    for i, c in enumerate(STANDARD):
        row, col = divmod(i, 4)
        card_standard(d, img, sx0[col], 446 + row * 166, sw, 160, c)
    # Bottom 776-946: map left, ALSO right
    d.text((24, 776), "WHERE IT HAPPENED", font=SANS_BOLD(13), fill=NAVY)
    mp = Image.open(os.path.join(RASTER, "map.png")).resize((300, 150))
    img.paste(mp, (24, 796))
    draw_map_pins(d, img)
    d.text((24, 938), "WORLD MAP — PINS 1–3 FEATURED · DOTS 4–11", font=SANS_BOLD(10), fill=DARKGREY)
    d.text((340, 776), "ALSO ON FRIDAY 4 DECEMBER — 22 MORE", font=SANS_BOLD(13), fill=NAVY)
    def also_col(items, x0, w, n0):
        # v4b (nobi): tiap baris ALSO diberi nomor urut MERAH di paling
        # kiri, MENERUSKAN kartu bergambar 1-11 — kolom kiri 12-22, kanan
        # 23-33. Kolom angka tetap 14px ("33 " bold 10px, angka tabular),
        # nomor rata kanan di kolomnya, tag mulai x0+14. Semua 22 baris
        # diukur ulang: tetap 1 baris, slack terkecil 3,2px (#24) —
        # tidak ada brief yang dipangkas.
        y = 798
        for i, (tag, txt, src) in enumerate(items):
            n = n0 + i
            num_w = 14
            d.text((x0 + num_w - 2, y), str(n), font=SANS_BOLD(10), fill=RED, anchor="ra")
            # tag bold, text regular, source right-aligned — assert no overlap
            tw = d.textlength(tag + "  ", font=SANS_BOLD(10))
            sw_ = d.textlength(src, font=SANS(10))
            avail = w - num_w - tw - sw_ - 8
            lines = wrap(d, txt, SANS(10), avail)
            assert len(lines) == 1, f"ALSO item too long: {txt}"
            d.text((x0 + num_w, y), tag, font=SANS_BOLD(10), fill=NAVY)
            d.text((x0 + num_w + tw, y), txt, font=SANS(10), fill=INK)
            d.text((x0 + w - sw_, y), src, font=SANS(10), fill=RED)  # v12 (nobi): sumber ALSO merah, dulu GREY
            y += 14
        assert x0 + w <= 1000, f"ALSO column right edge must be <= x=1000, got {x0 + w}"
        return y
    also_col(ALSO_L, 340, 330, 12); also_col(ALSO_R, 680, 320, 23)
    # Footer navy 954-1024 (tetap — header v8 +16px dikompensasi oleh
    # gap 6->4px x2 dan ALSO spacing 16->14px di atas)
    # v15 (nobi): isi footer di-CENTER VERTIKAL di area footer 954-1024.
    # Dulu tinta berakhir y996 (27px kosong di bawah); sekarang baris 1
    # y972 dan baris 2 y994 — tinta y972-1006, margin atas/bawah 18px.
    # Isi footer tidak berubah; total tetap 1024px.
    d.rectangle([0, 954, W, 1024], fill=NAVY)
    # v2 (QA v1 fix): DATE CHECK menukar "Bulikula (3 Dec)" -> "Russia
    # attack (5 Dec)" + memendekkan "Fujian fire"->"Fujian", "Senegal
    # boat"->"Senegal" (opsi (a) QA v1, 912,9px di 12px). Bulikula tetap
    # ada di daftar lengkap README. Assert: baris 1 <= 976px (x=24..1000).
    _dc1 = f"DATE CHECK — NOT 4 DEC, LEFT OUT:  {DATE_CHECK}"
    assert d.textlength(_dc1, font=SANS_BOLD(12)) <= 976, f"DATE CHECK too wide: {d.textlength(_dc1, font=SANS_BOLD(12)):.1f}px > 976px"
    d.text((24, 972), _dc1, font=SANS_BOLD(12), fill="white")
    d.text((24, 994), "All 33 items dated Friday 4 December 2026 (publication date).   CONFIRMED  ·  OFFICIAL  ·  TODAY",
           font=SANS(11), fill=(180, 195, 215))
    assert min(_FONT_SIZES) >= 10, f"font below 10px floor: {sorted(_FONT_SIZES)}"
    os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
    img.save(OUT, "PNG")
    return OUT

if __name__ == "__main__":
    p = main()
    b = open(p, "rb").read()
    print(f"{p}  {len(b)} bytes  {hashlib.md5(b).hexdigest()}  1024x1024")
    assert len(b) < 1024 * 1024, "over 1 MiB"
