"""Dayı Soruyor #12 — pulluk mu, çizel mi? sahneleri (kullanıcı onayı 04.12.2026).
  cdayi   dayı + yan yana pulluk ve çizel, ortada "?" ; kanca + balon
  cfark   1. FARK: toprak kesiti — pulluk dilimi ters çevirir (anız alta) / çizel yırtar (anız üstte)
  cpulluk 2. PULLUK NE ZAMAN: anız, ahır gübresi, yabancı ot → toprağın altına gömülür; %90+ gömer
  ccizel  3. ÇİZEL NE ZAMAN: sıkışık toprak, 30-40 cm cetvel, çizel ayağı iner; yağmurda anız toprağı tutar
  cmazot  4. MAZOT: yatay çubuklar 51 / 35 L/ha, verim 550 / 542 kg/da; kaynak satırı; yabancı ot uyarısı
  ctaban  5. EN ÇOK ATLANAN: her yıl aynı derinlik → sert taban; çizel ayağı tabanı kırar
Kapak: kapak_cizel (kiremit zemin, dev pulluk gövdesi VS dev çizel ayağı, köşede kararsız Hasan Dayı).
Kaynaklar: Kara ve Arslan 2021 (Alata BKAE, Çukurova buğday 2019-2020); Ankara Ü. Ziraat (Dursun, gömme oranları);
Akdeniz Ü. Ziraat (çizel 30-40 cm, sıkışık toprak); TTAE (koruyucu toprak işleme, erozyon); Atatürk Ü. (yabancı ot).
Sahne içeriği y <= 1270.
"""
import dayi_video as dv
import dayi
import arka
import soguk_sahneler as ss
from cizim import pulluk
from toprak_sahneler import pop, hap, zemin_krem, _kt

U = "<!--UST-->"
YESIL, KIRMIZI, MAVI, KOYU = "#2F5737", "#c62828", "#1565c0", "#14281A"
TOP, TOP2 = "#7a5233", "#5d4037"


def cizel_ayak(x, y, h=260, s=1.0, renk="#2e7d32", koyu="#1b5e20"):
    """Yandan çizel ayağı (yaylı C tipi): (x,y) çatı kelepçesi; ayak h kadar aşağı iner, sivri uç öne (sola) bakar."""
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<rect x="-70" y="-34" width="140" height="56" rx="10" fill="{renk}" stroke="{koyu}" stroke-width="6"/>'
            f'<rect x="-30" y="-44" width="60" height="76" rx="8" fill="{koyu}"/><circle cx="-14" cy="-6" r="7" fill="#cfd8dc"/><circle cx="14" cy="-6" r="7" fill="#cfd8dc"/>'
            f'<path d="M4 30 C 10 {h*.35:.0f} 60 {h*.55:.0f} 40 {h*.78:.0f} C 30 {h*.9:.0f} 0 {h*.96:.0f} -24 {h:.0f}" stroke="{koyu}" stroke-width="40" fill="none" stroke-linecap="round"/>'
            f'<path d="M4 30 C 10 {h*.35:.0f} 60 {h*.55:.0f} 40 {h*.78:.0f} C 30 {h*.9:.0f} 0 {h*.96:.0f} -24 {h:.0f}" stroke="{renk}" stroke-width="28" fill="none" stroke-linecap="round"/>'
            f'<path d="M-10 {h-26:.0f} L 20 {h-4:.0f} L -78 {h+30:.0f} Z" fill="#b0bec5" stroke="#455a64" stroke-width="5" stroke-linejoin="round"/></g>')


def pulluk_govde(x, y, s=1.0, curl=True):
    """Yandan kulaklı pulluk gövdesi; (x,y) uç demirinin ucu (zemin hizası), gövde sola doğru ilerler, kulak sağa-yukarı kıvrılır."""
    g = (f'<g transform="translate({x} {y}) scale({s})">'
         '<rect x="40" y="-300" width="260" height="46" rx="10" fill="#c62828" stroke="#7f1010" stroke-width="6"/>'
         '<path d="M120 -258 L120 -120" stroke="#7f1010" stroke-width="44" stroke-linecap="round"/>'
         '<path d="M120 -258 L120 -120" stroke="#c62828" stroke-width="30" stroke-linecap="round"/>'
         '<path d="M40 -6 L250 -6 L250 8 L60 8 Z" fill="#78909c"/>'
         '<path d="M0 0 L120 0 C 190 -10 250 -80 270 -200 C 200 -190 120 -150 70 -90 C 40 -54 20 -26 0 0 Z" fill="#cfd8dc" stroke="#546e7a" stroke-width="6" stroke-linejoin="round"/>'
         '<path d="M60 -40 C 120 -70 190 -110 240 -170" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round" opacity=".8"/>'
         '<path d="M-40 6 L120 6 L110 -22 L10 -18 Z" fill="#37474f"/>')
    if curl:
        g += ('<path d="M262 -206 C 330 -250 390 -200 360 -120 C 340 -170 300 -190 262 -206 Z" fill="#6f4b2c" stroke="#4a311c" stroke-width="4"/>'
              '<circle cx="350" cy="-170" r="10" fill="#4f3520"/><circle cx="320" cy="-212" r="8" fill="#8a6440"/>')
    return g + '</g>'


def cizel_cati(n=2, s=1.0, ayna=False):
    """Yandan asılır çizel (cizim.pulluk ile aynı düzen): (0,0) alt askı pimi, çatı sola uzanır, ayak uçları y≈212*s.
    ayna=True: sağa uzanır (pulluğun karşısına)."""
    L = 70 + n * 130
    g = f'<g transform="scale({-s if ayna else s} {s})">'
    g += ('<path d="M0 0 L-28 -212 L-70 0" fill="none" stroke="#2e7d32" stroke-width="18" stroke-linejoin="round"/>'
          '<path d="M-14 -100 L-56 -100" stroke="#1b5e20" stroke-width="10"/>'
          '<circle cx="-28" cy="-212" r="11" fill="#333"/><circle cx="0" cy="0" r="12" fill="#333"/><circle cx="0" cy="0" r="5" fill="#bbb"/>')
    g += (f'<rect x="{-L-10}" y="-24" width="{L-40}" height="44" rx="9" fill="#2e7d32" stroke="#1b5e20" stroke-width="4"/>'
          f'<path d="M{-L} -15 H-60" stroke="#81c784" stroke-width="5" opacity=".7" stroke-linecap="round"/>')
    for i in range(n):
        x = -110 - i * 130
        yol = f"M{x} 18 C{x-74} 70 {x-70} 150 {x-8} 186"
        g += (f'<rect x="{x-22}" y="-32" width="44" height="62" rx="7" fill="#1b5e20"/><circle cx="{x-8}" cy="-12" r="4" fill="#ddd"/><circle cx="{x+8}" cy="8" r="4" fill="#ddd"/>'
              f'<path d="{yol}" stroke="#1b5e20" stroke-width="32" fill="none" stroke-linecap="round"/>'
              f'<path d="{yol}" stroke="#43a047" stroke-width="20" fill="none" stroke-linecap="round"/>'
              f'<path d="M{x-24} 174 L{x+2} 198 L{x+64} 214 Z" fill="#b0bec5" stroke="#455a64" stroke-width="4" stroke-linejoin="round"/>')
    return g + '</g>'


def anız(x0, x1, y, yon=-1, ton="#d9b866"):
    """Toprak yüzeyindeki anız sapları (yon=-1 yukarı, +1 aşağı/gömülü)."""
    return "".join(f'<path d="M{x} {y} l{-3*yon} {22*yon} M{x+8} {y} l{3*yon} {18*yon}" stroke="{ton}" stroke-width="5" stroke-linecap="round"/>'
                   for x in range(int(x0), int(x1), 22))


def toprak_blok(x, y, w, h, ton=TOP):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="20" fill="{ton}"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="20" filter="url(#a_doku)" opacity=".45"/>'
            + "".join(f'<circle cx="{x+20+(k*53)%(w-40)}" cy="{y+20+(k*41)%(h-40)}" r="{4+k%3*3}" fill="#4f3520"/>' for k in range(int(w*h/9000))))


# ------------------------------------------------------------------ sahneler
def s_cdayi(p):
    A = p.get("_a", {})
    g = arka.manzara()
    g += f'<g transform="translate(765 940)">{pulluk(2, .75)}</g>'
    g += f'<g transform="translate(830 905)">{cizel_cati(2, .75, True)}</g>'
    g += pop('<g><circle cx="800" cy="740" r="58" fill="#FFD54F" stroke="#14281A" stroke-width="6"/><text x="800" y="765" text-anchor="middle" font-size="76" font-weight="900" fill="#14281A">?</text></g>', A.get("soru", 30), 800, 740)
    g += dv.kisi(215, 2050, 1.42, "kasketli", "bel", "endise", "kisi-dayi")
    g += U
    if p.get("kanca"):
        g += pop(hap(540, 196, p["kanca"], KIRMIZI, "#fff", 36), A.get("kanca", 6), 540, 196)
    g += '<g class="balon" data-x="540" data-y="420">' + dayi.balon(70, 250, 940, 300, p.get("balon", ["?"]), 300, 640, 52) + '</g>'
    return g, (380, 900, 1.0, 1.1)


def s_cfark(p):
    A = p.get("_a", {})
    g = zemin_krem()
    # sol: PULLUK — üst dilim ters döner (anız alta)
    g += pop(hap(290, 500, "PULLUK", KIRMIZI, "#fff", 44, 300), A.get("b0", 4), 290, 500)
    g += toprak_blok(70, 760, 440, 330)
    g += ('<g class="dilim"><rect x="90" y="760" width="210" height="110" rx="8" fill="#6b4728" stroke="#4a311c" stroke-width="4"/>'
          + anız(98, 296, 760) + "".join(f'<circle cx="{110+(k*37)%180}" cy="{785+(k*23)%70}" r="{4+k%3*2}" fill="#4f3520"/>' for k in range(7)) + '</g>')
    g += anız(320, 500, 760)
    g += f'<g transform="translate(500 664)">{pulluk(2, .6, toprak=True)}</g>'
    # sağ: ÇİZEL — ayak toprağı yırtar, anız üstte kalır
    g += pop(hap(790, 500, "ÇİZEL", "#2e7d32", "#fff", 44, 300), A.get("b1", 9999), 790, 500)
    g += toprak_blok(570, 760, 440, 330) + anız(580, 1000, 760)
    g += '<g class="catlak2" opacity="0">' + "".join(f'<path d="M{cx} {800+k*22} l{-50-k*10} {18} M{cx} {800+k*22} l{50+k*10} {18}" stroke="#2b1b10" stroke-width="5" fill="none"/>' for cx in (690, 870) for k in range(3)) + '</g>'
    g += f'<g class="ayak"><g transform="translate(610 712)">{cizel_cati(2, .6, True)}</g></g>'
    g += pop(hap(290, 1160, "Keser, ters çevirir 🔄", KIRMIZI, "#fff", 32, 430), A.get("ters", 9999), 290, 1160)
    g += pop(hap(790, 1160, "Yırtar · anız üstte 🌾", "#2e7d32", "#fff", 32, 430), A.get("yirt", 9999), 790, 1160)
    g += U + ss.rozet(1, 5, KIRMIZI) + dv.baslik("1. FARK", YESIL)
    return g, (540, 860, 1.0, 1.03)


def s_cpulluk(p):
    A = p.get("_a", {})
    g = zemin_krem()
    for k, (x, metin, anah) in enumerate([(210, "🌾 Çok anız", "anz"), (540, "🐄 Ahır gübresi", "gub"), (870, "🌿 Yabancı ot", "ot")]):
        g += pop(hap(x, 520, metin, "#14281A", "#FFD54F", 36, 300), A.get(anah, 9999), x, 520)
    g += toprak_blok(70, 760, 940, 360)
    g += '<g class="gom_ust">' + anız(90, 990, 760) + "".join(f'<ellipse cx="{180+k*190}" cy="752" rx="46" ry="16" fill="#6d4c41"/>' for k in range(5)) + '<path d="M820 760 q-10 -60 -40 -80 M840 760 q10 -50 40 -66" stroke="#43a047" stroke-width="9" fill="none" stroke-linecap="round"/></g>'
    g += '<g class="gom_alt" opacity="0">' + anız(110, 970, 960, 1, "#b89b52") + "".join(f'<ellipse cx="{200+k*190}" cy="1000" rx="40" ry="14" fill="#4e342e"/>' for k in range(5)) + '<path d="M800 1040 q-10 -40 -34 -54" stroke="#2e7d32" stroke-width="8" fill="none"/></g>'
    g += '<g class="okk" opacity="0"><path d="M540 790 L540 900" stroke="#c62828" stroke-width="14" stroke-linecap="round"/><path d="M512 880 L540 930 L568 880 Z" fill="#c62828"/></g>'
    g += pop(hap(540, 1210, "Yüzeydekinin neredeyse tamamını gömer", KIRMIZI, "#fff", 36), A.get("gomer", 9999), 540, 1210)
    g += U + ss.rozet(2, 5, KIRMIZI) + dv.baslik("2. PULLUK NE ZAMAN?", YESIL)
    return g, (540, 860, 1.0, 1.03)


def s_ccizel(p):
    A = p.get("_a", {})
    g = zemin_krem()
    Y, CM = 700, 9  # yüzey y, 1 cm = 9 px
    g += toprak_blok(70, Y, 940, 500)
    g += f'<rect x="200" y="{Y+26*CM}" width="810" height="{6*CM}" fill="#5a4a3e" opacity=".9"/>'
    g += '<path class="gevsek" opacity="0" d="M330 {0} L790 {0} L600 {1} L540 {1} Z" fill="#b08860"/>'.format(Y, Y + 36 * CM)
    g += pop(hap(860, Y + 29 * CM, "Sıkışmış katman", "#3e2723", "#fff", 28, 250), A.get("sik", 9999), 860, Y + 29 * CM)
    g += f'<g transform="translate(130 {Y})"><rect x="-26" y="0" width="52" height="{40*CM}" rx="8" fill="#fff8e1" stroke="#8d6e63" stroke-width="3"/>'
    g += "".join(f'<path d="M-26 {k*10*CM} h24" stroke="#5d4037" stroke-width="4"/><text x="34" y="{k*10*CM+(24 if k==0 else 10)}" font-size="26" font-weight="800" fill="#fff">{k*10}</text>' for k in range(5)) + '</g>'
    g += anız(200, 1000, Y)
    g += '<g class="catlak3" opacity="0">' + "".join(f'<path d="M560 {Y+26*CM+k*12} l{-90-k*20} {16} M560 {Y+26*CM+k*12} l{90+k*20} {16}" stroke="#1c120b" stroke-width="5" fill="none"/>' for k in range(4)) + '</g>'
    g += cizel_ayak(590, Y - 150, 36 * CM + 150 - 30, 1.0)
    g += '<g class="yagmur3" opacity="0">' + "".join(f'<path d="M{660+i*34} {460+(i*37)%90} l-10 40" stroke="#42a5f5" stroke-width="6" stroke-linecap="round"/>' for i in range(10)) + '</g>'
    g += '<g class="sizma" opacity="0">' + "".join(f'<path d="M{700+k*60} {Y+16} l0 70" stroke="#64b5f6" stroke-width="7" stroke-dasharray="10 10" stroke-linecap="round"/>' for k in range(5)) + '</g>'
    g += pop(hap(300, 520, "30-40 cm'e iner ↓", "#2e7d32", "#fff", 38), A.get("otuz", 9999), 300, 520)
    g += pop(hap(540, 1255, "Anız üstte · toprak akıp gitmez 🌧️", YESIL, "#fff", 34), A.get("yag", 9999), 540, 1255)
    g += U + ss.rozet(3, 5, KIRMIZI) + dv.baslik("3. ÇİZEL NE ZAMAN?", YESIL)
    return g, (540, 860, 1.0, 1.03)


def _bar(x, y, w, h, renk, cls, T, deger, etiket):
    return (f'<text x="{x-20}" y="{y+h*0.68:.0f}" text-anchor="end" font-size="34" font-weight="900" fill="#14281A">{etiket}</text>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="#e8e1cf"/>'
            f'<rect class="bar" data-w="{w}" data-t="{T}" x="{x}" y="{y}" width="0" height="{h}" rx="14" fill="{renk}"/>'
            f'<text class="bartx" data-x0="{x}" data-w="{w}" data-t="{T}" x="{x+16}" y="{y+h*0.68:.0f}" font-size="34" font-weight="900" fill="#fff" opacity="0">{deger}</text>')


def s_cmazot(p):
    A = p.get("_a", {})
    g = zemin_krem()
    X, S = 300, 13.0
    tm, tm2, tv = A.get("mazot", 30), A.get("mazot2", 9999), A.get("verim", 9999)
    g += f'<text x="90" y="560" font-size="40" font-weight="900" fill="{KOYU}">⛽ Mazot · hektarda</text>'
    g += _bar(X, 600, int(51.25 * S), 76, KIRMIZI, "", tm, "51 litre", "PULLUK")
    g += _bar(X, 696, int(35.25 * S), 76, MAVI, "", tm2, "35 litre", "ÇİZEL")
    g += pop(hap(890, 734, "≈ üçte bir az", YESIL, "#fff", 28, 210), tm2 + 30, 890, 734)
    g += f'<text x="90" y="880" font-size="40" font-weight="900" fill="{KOYU}">🌾 Buğday verimi · dekarda</text>'
    S2 = 1.25
    g += _bar(X, 920, int(550 * S2), 76, KIRMIZI, "", tv, "550 kg", "PULLUK")
    g += _bar(X, 1016, int(542 * S2), 76, MAVI, "", tv + 6, "542 kg", "ÇİZEL")
    g += pop(hap(540, 1160, "Yabancı ot derdi varsa pulluk daha temiz bırakır 🌿", "#14281A", "#FFD54F", 30), A.get("ot", 9999), 540, 1160)
    g += ('<text x="540" y="1228" text-anchor="middle" font-size="25" font-weight="700" fill="#6d5a44">Kaynak: Tarım Bakanlığı Alata BKAE · Çukurova buğday denemesi</text>'
          '<text x="540" y="1262" text-anchor="middle" font-size="25" font-weight="700" fill="#6d5a44">2019-2020 (Kara ve Arslan, 2021)</text>')
    g += U + ss.rozet(4, 5, KIRMIZI) + dv.baslik("4. MAZOT", YESIL)
    return g, (540, 860, 1.0, 1.02)


def s_ctaban(p):
    A = p.get("_a", {})
    g = zemin_krem()
    Y = 660
    g += toprak_blok(70, Y, 940, 560)
    g += '<g class="tabanlar">' + "".join(f'<path class="ciz" d="M90 {Y+250+k*4} H990" stroke="#FFD54F" stroke-width="6" stroke-dasharray="26 16" opacity="0"/>' for k in range(3)) + '</g>'
    g += f'<rect class="sert" x="70" y="{Y+262}" width="940" height="70" fill="#7d7469" opacity="0"/>'
    g += "".join(f'<path d="M{100+j*60} {Y+270} l14 54" stroke="#5f574e" stroke-width="4" class="sertc" opacity="0"/>' for j in range(15))
    g += pop(hap(290, 560, "Her yıl aynı derinlik", "#14281A", "#FFD54F", 34, 380), A.get("ayni", 9999), 290, 560)
    g += pop(hap(840, Y + 297, "SERT TABAN", "#3e2723", "#fff", 32, 250), A.get("sert", 9999), 840, Y + 297)
    g += f'<g class="ayak5" opacity="0">{cizel_ayak(560, Y - 150, 420, 1.0)}</g>'
    g += '<g class="catlak5" opacity="0">' + "".join(f'<path d="M530 {Y+275+k*14} l{-120-k*30} {22} M530 {Y+275+k*14} l{120+k*30} {22}" stroke="#1c120b" stroke-width="6" fill="none"/>' for k in range(4)) + '</g>'
    g += pop(hap(540, 1250, "Çizel bu tabanı kısmen kırar 💪", "#2e7d32", "#fff", 36), A.get("kirar", 9999), 540, 1250)
    g += U + ss.rozet(5, 5, "#b8860b") + dv.baslik("5. EN ÇOK ATLANAN", YESIL)
    return g, (540, 860, 1.0, 1.02)


def kapak_cizel(p):
    """Konuya özel kapak: koyu kiremit zemin, ortada karşı karşıya dev pulluk ve dev çizel, üstte VS, köşede kararsız Hasan Dayı."""
    g = ('<defs><linearGradient id="kc_z" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3d1d0e"/><stop offset="1" stop-color="#8a4a22"/></linearGradient></defs>'
         '<rect width="1080" height="1920" fill="url(#kc_z)"/>')
    g += '<rect x="0" y="1290" width="1080" height="630" fill="#5d4037"/><rect x="0" y="1290" width="1080" height="630" filter="url(#a_doku)" opacity=".5"/>'
    g += anız(0, 1080, 1290)
    g += f'<g transform="translate(505 1076)">{pulluk(2, 1.4, toprak=True)}</g>'
    g += f'<g transform="translate(575 1000)">{cizel_cati(2, 1.4, True)}</g>'
    g += '<g transform="translate(540 1335)">' + "".join(f'<path d="M{dx} 0 l{-30-k*8} 20 M{dx} 0 l{30+k*8} 20" stroke="#2b1b10" stroke-width="6" fill="none" transform="translate(0 {k*16})"/>' for dx in (200, 382) for k in range(3)) + '</g>'
    g += hap(230, 960, "PULLUK", KIRMIZI, "#fff", 44, 280) + hap(860, 880, "ÇİZEL", "#2e7d32", "#fff", 44, 280)
    g += ('<g transform="translate(540 900)"><circle r="80" fill="#FFD54F" stroke="#fff" stroke-width="8"/>'
          '<text y="28" text-anchor="middle" font-size="80" font-weight="900" fill="#3d1d0e">VS</text></g>')
    g += dv.kisi(950, 1990, .62, "kasketli", "bel", "endise", "kisi-dayi")
    return g


dv.KAPAK_GORSEL["cizel"] = kapak_cizel

dv.SAHNELER.update({"cdayi": s_cdayi, "cfark": s_cfark, "cpulluk": s_cpulluk, "ccizel": s_ccizel, "cmazot": s_cmazot, "ctaban": s_ctaban})
dv.ANIM_EK.update({
    "cdayi": lambda p, kt, n: {"kanca": 6, "soru": _kt(kt, "çizel", 40)},
    "cfark": lambda p, kt, n: {"b0": 4, "ters": _kt(kt, "ters", 40) - 3, "b1": _kt(kt, "çizel", 120) - 3, "yirt": _kt(kt, "yırtarak", 150) - 3},
    "cpulluk": lambda p, kt, n: {"anz": _kt(kt, "anız", 20) - 3, "gub": _kt(kt, "gübresi", 30) - 3, "ot": _kt(kt, "yabancı", 40) - 3,
                                 "gom": _kt(kt, "gömmen", 80), "gomer": _kt(kt, "neredeyse", 140) - 3},
    "ccizel": lambda p, kt, n: {"sik": _kt(kt, "sıkıştıysa", 30) - 3, "otuz": _kt(kt, "otuz", 60) - 3, "in": _kt(kt, "gevşetir", 80), "yag": _kt(kt, "yağmurda", 160) - 3},
    "cmazot": lambda p, kt, n: {"mazot": _kt(kt, "elli", 40) - 6, "mazot2": _kt(kt, "çizelli", 80) + 6, "verim": _kt(kt, "verim", 160), "ot": _kt(kt, "yabancı", 220) - 3},
    "ctaban": lambda p, kt, n: {"ayni": _kt(kt, "aynı", 30) - 3, "sert": _kt(kt, "sert", 80) - 3, "cz": _kt(kt, "çizel", 130), "kirar": _kt(kt, "kırar", 150) - 3},
})
dv.JS_EK += r"""
Object.assign(SAHNE,{
 cdayi(el,t){ clouds(el,t); sallan(el,t); balon(el,t); poplar(el,t); },
 cfark(el,t){ bslk(el,t); poplar(el,t); const A=JSON.parse(el.dataset.a||'{}'), T=A.ters??40, C=A.yirt??150;
   const r=Math.min(1,Math.max(0,(t-T+18)/26)), e=r*r*(3-2*r); const d=$('.dilim',el);
   if(d) d.setAttribute('transform',`translate(0 ${-Math.sin(Math.PI*e)*150}) rotate(${180*e} 195 815)`);
   const q=Math.min(1,Math.max(0,(t-C+20)/20)); $('.ayak',el).setAttribute('transform',`translate(${Math.sin(t*0.6)*3*q} 0)`);
   $('.catlak2',el).setAttribute('opacity', q); },
 cpulluk(el,t){ bslk(el,t); poplar(el,t); const A=JSON.parse(el.dataset.a||'{}'), G=A.gom??80, r=Math.min(1,Math.max(0,(t-G)/20));
   $('.gom_ust',el).setAttribute('opacity',1-r); $('.gom_alt',el).setAttribute('opacity',r); $('.okk',el).setAttribute('opacity', t>=G-10 ? Math.min(1,(t-G+10)/10) : 0); },
 ccizel(el,t){ bslk(el,t); poplar(el,t); const A=JSON.parse(el.dataset.a||'{}'), I=A.in??80, Y=A.yag??160, q=Math.min(1,Math.max(0,(t-I+10)/24));
   $('.gevsek',el).setAttribute('opacity', q*.75); $('.catlak3',el).setAttribute('opacity', q);
   $('.yagmur3',el).setAttribute('opacity', t>=Y-20 ? 1 : 0); $('.sizma',el).setAttribute('opacity', Math.min(1,Math.max(0,(t-Y)/12)));
   $$('.yagmur3 path',el).forEach((d,i)=>d.setAttribute('transform',`translate(${-((t*3+i*7)%20)} ${(t*14+i*30)%120})`)); },
 cmazot(el,t){ bslk(el,t); poplar(el,t);
   $$('.bar',el).forEach(b=>{ const T=+b.dataset.t, w=+b.dataset.w, r=Math.min(1,Math.max(0,(t-T)/18)); b.setAttribute('width', (w*r*(2-r)).toFixed(0)); });
   $$('.bartx',el).forEach(x=>{ x.setAttribute('opacity', t>=(+x.dataset.t)+12 ? 1 : 0); }); },
 ctaban(el,t){ bslk(el,t); poplar(el,t); const A=JSON.parse(el.dataset.a||'{}'), S=A.ayni??30, Z=A.cz??130;
   $$('.ciz',el).forEach((c,i)=>{ c.setAttribute('opacity', t>=S+i*10 ? 1 : 0); });
   const sr=Math.min(1,Math.max(0,(t-S-30)/20)); $('.sert',el).setAttribute('opacity', sr*.95); $$('.sertc',el).forEach(c=>c.setAttribute('opacity', sr*.7));
   const q=Math.min(1,Math.max(0,(t-Z+20)/24)); const a=$('.ayak5',el); a.setAttribute('opacity', Math.min(1,q*2)); a.setAttribute('transform',`translate(0 ${(1-q)*-140})`);
   $('.catlak5',el).setAttribute('opacity', q>0.95?1:0); },
});
"""
