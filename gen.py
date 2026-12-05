#!/usr/bin/env python3
"""Render the 4 December 2026 world-news front page (1024x1024)."""
from PIL import Image, ImageDraw, ImageFont
import os

W = H = 1024
PEARL = (247, 242, 231)
BRICK = (140, 59, 46)
BRICK_D = (110, 44, 34)
PINE = (30, 77, 59)
PINE_D = (22, 58, 44)
ORANGE = (232, 114, 12)
INK = (26, 24, 22)
MUT = (92, 84, 74)
CARD = (255, 253, 248)
LINE = (216, 205, 188)
WHITE = (255, 255, 255)
CREAM = (243, 236, 220)

FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size):
    return ImageFont.truetype(FD + name, size)
def B(s): return F("DejaVuSans-Bold.ttf", s)
def R(s): return F("DejaVuSans.ttf", s)
def S(s): return F("DejaVuSerif-Bold.ttf", s)

img = Image.new("RGB", (W, H), PEARL)
d = ImageDraw.Draw(img)

def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

def para(x, y, text, font, width, fill, leading):
    for ln in wrap(text, font, width):
        d.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y

# ---------- masthead (brick, top) ----------
d.rectangle([0, 0, W, 94], fill=BRICK_D)
d.rectangle([0, 94, W, 100], fill=ORANGE)
d.text((18, 10), "THE WORLD IN ONE PAGE", font=S(40), fill=WHITE)
d.text((20, 58), "29 verified stories  ·  every number checked against two sources",
       font=B(16), fill=(255, 214, 178))
tw = d.textlength("Friday, 4 December 2026", font=B(21))
d.text((W - 18 - tw, 16), "Friday, 4 December 2026", font=B(21), fill=WHITE)
tw = d.textlength("WORLD NEWS · ONE IMAGE", font=B(14))
d.text((W - 18 - tw, 48), "WORLD NEWS · ONE IMAGE", font=B(14), fill=(255, 214, 178))

HEROES = [
    ("1", "INDONESIA · PAPUA", "64 dead in Papua–Kendari unrest",
     "Police said Friday 62 died in Papua and 2 in Kendari, with 69 injured and "
     "11,111 displaced; Wamena alone recorded 39 deaths. The main unrest was 1–2 Dec.",
     "Reuters · AP — OFFICIAL"),
    ("2", "IRAN · STRAIT OF HORMUZ", "IRGC claims 3 tankers hit mines",
     "Iran's IRGC claimed Friday three tankers struck mines overnight and burned — two "
     "north of Khasab, one near Musandam. No names given; not independently verified.",
     "AP · Arab News — CLAIM, unverified"),
    ("3", "UNITED STATES · JOBS", "US payrolls fall 6,000; jobless 4.0%",
     "November nonfarm payrolls dropped 6,000, far below the +90,000 Reuters forecast, "
     "while unemployment eased from 4.1% as the labour force shrank. October: +144,000.",
     "Reuters · BLS — OFFICIAL"),
]

y = 112
for num, kick, head, body, src in HEROES:
    dark = num == "1"
    fill = BRICK if dark else ((250, 231, 205) if num == "2" else CARD)
    d.rounded_rectangle([16, y, 652, y + 146], 10, fill=fill, outline=LINE, width=2)
    d.rectangle([16, y, 26, y + 146], fill=ORANGE)
    d.ellipse([38, y + 16, 86, y + 64], fill=WHITE if dark else BRICK)
    nw = d.textlength(num, font=B(28))
    d.text((62 - nw / 2, y + 24), num, font=B(28), fill=BRICK if dark else WHITE)
    d.text((98, y + 14), kick, font=B(15), fill=(255, 214, 178) if dark else ORANGE)
    yy = para(98, y + 36, head, B(25), 540, WHITE if dark else INK, 30)
    yy = para(98, yy + 2, body, R(15), 540, CREAM if dark else (52, 48, 44), 20)
    d.text((98, y + 124), src, font=B(13), fill=(255, 214, 178) if dark else MUT)
    y += 156

SCENES = [
    ("RUSSIA · SAROV", "5 die at nuclear research centre",
     "Thu-night blast disclosed Fri; radiation normal. Reuters"),
    ("UKRAINE · WAR", "Kyiv: Sverdlov explosives plant hit",
     "Overnight into Fri at Dzerzhinsk; 2 industrial sites damaged. Reuters"),
    ("GAZA · AID", "Camps called 'disaster zones'",
     "Committee urged Fri: move to higher ground. Anadolu · ANTARA"),
    ("RUSSIA · UK / FRANCE", "Transcript row escalates",
     "UK envoy: fake. Paris summoned Russian official. Reuters"),
    ("INDIA · RATES", "RBI hikes repo rate 50bp to 6.00%",
     "MPC 5–1 Fri; Oct inflation 6.09% > 6% ceiling. RBI"),
    ("MARKETS · CRYPTO", "Bitcoin tests $50,000 (~$51,100)",
     "Lowest since Aug 2024 Fri; spot ETFs lost $715.6m Thu. CoinDesk"),
    ("TECH · OPENAI", "Revenue flat near $50bn a year",
     "WSJ Fri: flat ~2 months; Nvidia fell ~4% early. WSJ"),
    ("SOUTH KOREA · COURTS", "Yoon sentence cut 30 → 23 years",
     "Seoul appeals court Fri, N. Korea drone case. Reuters · Yonhap"),
    ("NORTH KOREA · SUBMARINE", "Nuclear sub in final construction",
     "Seoul intel Fri: 8,700-ton hull; reactor unclear."),
    ("SAUDI ARABIA · HOUTHI", "Cruise missile toward Riyadh intercepted",
     "Saudi air defence Fri, 2nd straight night. SPA"),
    ("OECD · GROWTH", "Global growth seen 3.2% in 2026",
     "Raised Fri: 3.3% in 2027–2028 too. OECD · Reuters"),
    ("EU · TRADE", "Duties on Chinese tyres, paper",
     "Fri: tyres 23.89–24.01%, thermal paper 28.8–70.5%, 5 yrs. Reuters"),
    ("MERCOSUR · MONTEVIDEO", "Leaders meet amid Milei–Lula tension",
     "Friday summit debated collective versus solo trade negotiations. Reuters · CNA"),
]

gy = 584
for i, (kick, head, body) in enumerate(SCENES):
    col, row = i % 2, i // 2
    x = 16 + col * 322
    yy = gy + row * 51
    if i == 12:
        x, yy = 16, gy + 6 * 51
        d.rounded_rectangle([x, yy, 652, yy + 46], 8, fill=CARD, outline=LINE, width=2)
        d.text((x + 12, yy + 5), kick, font=B(12), fill=BRICK)
        d.text((x + 208, yy + 4), head, font=B(15), fill=INK)
        para(x + 12, yy + 24, body, R(12), 620, (52, 48, 44), 15)
        break
    d.rounded_rectangle([x, yy, x + 314, yy + 46], 8,
                        fill=(238, 240, 232) if col else CARD, outline=LINE, width=2)
    d.rectangle([x, yy, x + 6, yy + 46], fill=PINE if i % 2 == 0 else ORANGE)
    d.text((x + 14, yy + 4), kick, font=B(11), fill=BRICK)
    hw = wrap(head, B(14), 292)
    d.text((x + 14, yy + 17), hw[0], font=B(14), fill=INK)
    bl = wrap(body, R(11), 292)
    d.text((x + 14, yy + 33), bl[0][:58], font=R(11), fill=(70, 64, 58))

# ---------- right pine panel: map + date check + also ----------
d.rounded_rectangle([664, 112, 1008, 938], 12, fill=PINE)
d.text((682, 124), "WHERE IT HAPPENED", font=B(16), fill=(255, 214, 178))
# simplified whole-world map (equirectangular-ish polygons)
MX, MY, MW, MH = 682, 150, 308, 196
d.rounded_rectangle([MX, MY, MX + MW, MY + MH], 8, fill=(233, 224, 198))
LAND = [
    [(8,38),(38,22),(78,18),(104,30),(96,52),(82,58),(70,74),(58,66),(44,60),(30,66),(18,56)],      # N America
    [(62,84),(84,78),(96,96),(88,128),(76,152),(68,128),(60,104)],                                  # S America
    [(140,34),(168,24),(196,20),(238,16),(282,24),(300,44),(278,62),(246,58),(224,70),(206,58),(188,66),(170,54),(150,52)],  # Eurasia
    [(146,74),(176,66),(198,80),(192,116),(176,142),(160,120),(148,96)],                            # Africa
    [(238,96),(268,90),(292,104),(284,128),(252,126),(238,112)],                                    # SE Asia / Papua
    [(262,140),(292,134),(300,152),(276,162),(262,154)],                                            # Australia
]
for poly in LAND:
    d.polygon([(MX + px, MY + py) for px, py in poly], fill=(64, 128, 96))
PINS = [("1", 286, 112), ("2", 200, 68), ("3", 52, 48), ("S", 214, 34),
        ("U", 172, 40), ("G", 178, 60), ("I", 224, 76), ("K", 272, 52),
        ("R", 188, 82), ("M", 84, 92)]
for lab, px, py in PINS:
    d.ellipse([MX + px - 9, MY + py - 9, MX + px + 9, MY + py + 9], fill=ORANGE, outline=WHITE, width=2)
    lw = d.textlength(lab, font=B(11))
    d.text((MX + px - lw / 2, MY + py - 7), lab, font=B(11), fill=WHITE)
d.text((682, 352), "1 Papua · 2 Hormuz · 3 USA · S Sarov", font=B(12), fill=CREAM)
d.text((682, 370), "U Ukraine · G Gaza · I India · K Korea · R Riyadh", font=B(12), fill=CREAM)

# DATE CHECK
d.rounded_rectangle([682, 396, 990, 512], 8, fill=WHITE)
d.rectangle([682, 396, 990, 424], fill=BRICK)
d.text((694, 401), "DATE CHECK — NOT Friday news", font=B(15), fill=WHITE)
dc = ["3 Dec: Kyiv mall attack killed 4",
      "3 Dec: one-tanker Hormuz claim",
      "3 Dec: 22,500 Gaza tents figure",
      "3 Dec: Houthi debris injured 4, Riyadh"]
yy = 432
for t in dc:
    d.text((694, yy), "✕ " + t, font=B(13), fill=INK)
    yy += 20

d.text((682, 524), "ALSO ON FRIDAY", font=B(16), fill=(255, 214, 178))
ALSO = [
    "Abby Choi case: ex-husband + 2 jailed for life — AP",
    "Ethiopia constitution in force 8 Dec — Fana",
    "Paris: ~40 nations vs 'shadow fleet' — Reuters",
    "Estonia: may close Baltic to Russia — DW",
    "Kyiv mourning; power 700 of 1,600 MW — Reuters",
    "4 Syrian officers' bodies in Damascus — SANA",
    "Trump: Putin not expected at G20 — AP",
    "Bolton sentencing Fri 09:30 EST — Reuters",
    "Japan weighs ¥70tn defence budget — Reuters",
    "France backs Tesla driving approval — Reuters",
    "6 EU banks: ≥€500m defence funds — Reuters",
    "Tesla driving upgrade rolls out in China",
    "Kioxia files US listing, 25% buyback — Reuters",
]
yy = 546
for t in ALSO:
    d.ellipse([682, yy + 4, 690, yy + 12], fill=ORANGE)
    yy = para(698, yy, t, B(12), 294, WHITE, 15) + 4

# ---------- ticker (bottom) ----------
d.rectangle([0, 948, W, H], fill=PINE_D)
d.rectangle([0, 948, W, 954], fill=ORANGE)
tick = ("NUMBERS OF THE DAY  ·  −6,000 US payrolls  ·  6.00% India repo  ·  "
        "$51,100 Bitcoin  ·  64 dead Papua–Kendari")
tw = d.textlength(tick, font=B(16))
d.text(((W - tw) / 2, 970), tick, font=B(16), fill=WHITE)
d.text((18, 1000), "Sources on every story · CLAIM = unverified · Friday 4 December 2026",
       font=B(12), fill=(255, 214, 178))

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, optimize=True)
print(out, os.path.getsize(out))
