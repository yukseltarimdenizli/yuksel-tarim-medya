"""Dayı Soruyor #27 — "10 dekardan az tarlana destek yok mu?" (28.12.2026). Ürün reklamı YOK.
  dkdayi    dayı + küçük tarla ve "5 DEKAR" tabelası; kanca + balon
  dksoru    usta: haberin yarısını okumuşlar; 4 başlık ikonu
  dkzeytin  1. 10 DEKAR KİME? yalnız zeytin sineği tuzağı desteği; 40 → 20 → 10
  dkbugday  2. BUĞDAY · ARPA: 10 dekar şartı yok; toplam arazi en az 1 dekar; yem bitkisi 5 → 1
  dkhesap   3. KAÇ PARA? 1.149 TL/da × 5 = 5.745 TL (planlama listesindeyse)
  dkdrone   4. TARLANA YUKARIDAN BAKIYORLAR: uydu + drone; kâğıt ≠ tarla → düzelttir
  dkson     ÇKS 31 Aralık takvimi
Kapak: kapak_dekar (koyu yaprak yeşili zemin, dev küçük tarla + "5 DEKAR" tabelası + soru işareti, büyük dertli Hasan Dayı).
Kaynaklar (Resmî Gazete metinleri okundu 25.12.2026): Tebliğ 2024/39 m.8/1-g, m.17/19; RG 30.12.2025 m.4, m.6, m.12; RG 31.10.2026/33416 (2026/30) m.1, m.3;
CK 11781 (RG 08.09.2026/33364) m.1, m.4; ÇKS son gün: Artvin ve Ardahan İl Tarım duyuruları. Sahne içeriği y <= 1270.
"""
import dayi_video as dv
import dayi
import arka
import soguk_sahneler as ss
from toprak_sahneler import pop, hap, zemin_krem, _kt, bugday, tik
from cks_sahneler import takvim, belge

def _son(p, kok, vars):
    """Kelimenin SON geçişinin karesi ("iki bin yirmi yedi ... yedi yüz"): kelime_t'den."""
    m = [w.lower() for w in p.get("metin", "").split()]; t = p.get("kelime_t") or []
    ix = [k for k, w in enumerate(m) if w.startswith(kok) and k < len(t)]
    return round(t[ix[-1]] * dv.FPS) if ix else vars


U = "<!--UST-->"
YESIL, KIRMIZI, KOYU, ALTIN, MAVI = "#2F5737", "#c62828", "#14281A", "#E2B654", "#1565c0"


# ------------------------------------------------------------------ çizimler
def parsel(yazi="5 DEKAR", ekin=True):
    """Eğik kuş bakışı küçük tarla + tabela; (0,0) merkez, ~620x420."""
    g = ('<g><path d="M-300 60 L0 -90 L300 60 L0 210 Z" fill="#7a4f2b" stroke="#4e342e" stroke-width="8" stroke-linejoin="round"/>'
         '<path d="M-300 60 L0 210 V246 L-300 96 Z" fill="#5d3a1e"/><path d="M300 60 L0 210 V246 L300 96 Z" fill="#4a2d16"/>')
    for k in range(1, 7):
        a = k / 7
        g += f'<path d="M{-300+300*a:.0f} {60+150*a:.0f} L{300*a:.0f} {-90+150*a:.0f}" stroke="#5d3a1e" stroke-width="7"/>'
    if ekin:
        for k in range(7):
            a = (k + .5) / 7
            for m in range(1, 7):
                b = m / 7
                x, y = -300 + 300 * a + 300 * b, 60 + 150 * a - 150 * b
                g += f'<path d="M{x:.0f} {y:.0f} q-10 -16 -13 -30 M{x:.0f} {y:.0f} q0 -18 0 -36 M{x:.0f} {y:.0f} q10 -16 13 -30" stroke="#7cb342" stroke-width="6" fill="none" stroke-linecap="round"/>'
    g += ('<rect x="-10" y="-150" width="20" height="150" fill="#8d6e63" stroke="#4e342e" stroke-width="4"/>'
          '<rect x="-170" y="-260" width="340" height="124" rx="16" fill="#fff8e1" stroke="#4e342e" stroke-width="9"/>'
          f'<text x="0" y="-176" text-anchor="middle" font-size="68" font-weight="900" fill="#14281A">{yazi}</text>')
    return g + '</g>'


def drone(x=0, y=0, s=1.0, cls="dkdrn"):
    kol = "".join(f'<path d="M0 0 L{dx} -34" stroke="#37474f" stroke-width="14" stroke-linecap="round"/><rect x="{dx-9}" y="-62" width="18" height="34" rx="6" fill="#263238"/>'
                  f'<ellipse class="dkper" cx="{dx}" cy="-66" rx="66" ry="9" fill="#90a4ae" opacity=".75"/>' for dx in (-120, 120))
    return (f'<g class="{cls}" data-x="{x}" data-y="{y}" data-s="{s}" transform="translate({x} {y}) scale({s})">{kol}'
            '<rect x="-74" y="-34" width="148" height="66" rx="30" fill="#eceff1" stroke="#37474f" stroke-width="7"/>'
            '<circle cx="0" cy="44" r="25" fill="#263238"/><circle cx="0" cy="44" r="12" fill="#4fc3f7"/>'
            '<circle class="dkled" cx="50" cy="-4" r="8" fill="#ff1744"/><path d="M-60 32 L-78 74 M60 32 L78 74" stroke="#37474f" stroke-width="8" stroke-linecap="round"/></g>')


def uydu(x, y, s=1.0):
    pan = lambda k: (f'<rect x="{k}" y="-34" width="120" height="68" rx="6" fill="#1565c0" stroke="#0d3c73" stroke-width="6"/>'
                     + "".join(f'<path d="M{k+30*i} -34 V34" stroke="#64b5f6" stroke-width="3"/>' for i in (1, 2, 3)) + f'<path d="M{k} 0 H{k+120}" stroke="#64b5f6" stroke-width="3"/>')
    return (f'<g transform="translate({x} {y}) rotate(-14) scale({s})">{pan(-180)}{pan(60)}<rect x="-62" y="-10" width="124" height="20" fill="#78909c"/>'
            '<rect x="-46" y="-52" width="92" height="104" rx="14" fill="#cfd8dc" stroke="#37474f" stroke-width="7"/>'
            '<path d="M-30 58 Q0 96 30 58 Z" fill="#eceff1" stroke="#37474f" stroke-width="6"/><path d="M0 78 V104" stroke="#37474f" stroke-width="6"/></g>')


def zeytin_agaci(x, y, s=1.0):
    g = (f'<g transform="translate({x} {y}) scale({s})"><path d="M-26 0 Q-8 -90 -40 -170 M26 0 Q6 -90 46 -180" stroke="#6d4c41" stroke-width="34" fill="none" stroke-linecap="round"/>'
         '<path d="M-60 6 Q0 -22 60 6 Z" fill="#5d4037"/>')
    for cx, cy, r, c in [(-110, -210, 88, "#6b7f3a"), (110, -215, 90, "#6b7f3a"), (0, -290, 112, "#7f9447"), (-50, -205, 80, "#7f9447"), (62, -205, 80, "#8aa14f")]:
        g += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c}"/>'
    for cx, cy in [(-130, -190), (-70, -270), (-20, -200), (40, -300), (90, -190), (140, -240), (10, -350), (-90, -160)]:
        g += f'<ellipse cx="{cx}" cy="{cy}" rx="12" ry="17" fill="#33401a"/>'
    # tuzak: sarı yapışkan levha
    g += ('<g class="dktuzak"><path d="M96 -150 V-110" stroke="#424242" stroke-width="5"/><rect x="46" y="-110" width="100" height="120" rx="8" fill="#FFEB3B" stroke="#f9a825" stroke-width="6"/>'
          + "".join(f'<g transform="translate({a} {b})"><ellipse rx="8" ry="5" fill="#212121"/><path d="M0 0 l-9 -9 M0 0 l9 -9" stroke="#616161" stroke-width="3"/></g>' for a, b in [(72, -80), (116, -56), (84, -28), (122, -92)]) + '</g>')
    return g + '</g>'


def sinir(x, y, sayi, alt, renk, fs=74, r=100):
    return (f'<g><circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{renk}" stroke-width="11" filter="url(#golge)"/>'
            f'<text x="{x}" y="{y+16}" text-anchor="middle" font-size="{fs}" font-weight="900" fill="{renk}">{sayi}</text>'
            f'<text x="{x}" y="{y+56}" text-anchor="middle" font-size="30" font-weight="900" fill="#14281A">{alt}</text></g>')


def ok(x, y, renk="#14281A"):
    return f'<path d="M{x-46} {y} H{x+26}" stroke="{renk}" stroke-width="15" stroke-linecap="round"/><path d="M{x+52} {y} L{x+14} {y-28} V{y+28} Z" fill="{renk}"/>'


DORT = [("🫒", "10 dekar kime?"), ("🌾", "Buğday, arpa"), ("💰", "Kaç para?"), ("👀", "Yukarıda ne var?")]


# ------------------------------------------------------------------ sahneler
def s_dkdayi(p):
    A = p.get("_a", {})
    g = arka.manzara()
    g += f'<g transform="translate(790 1010) scale(.66)">{parsel()}</g>'
    g += dv.kisi(260, 2050, 1.42, "kasketli", "bel", "endise", "kisi-dayi")
    g += U
    if p.get("kanca"):
        g += pop(hap(540, 196, p["kanca"], KIRMIZI, "#fff", 34), A.get("kanca", 6), 540, 196)
    g += '<g class="balon" data-x="540" data-y="420">' + dayi.balon(70, 250, 940, 300, p.get("balon", ["?"]), 300, 640, 52) + '</g>'
    return g, (400, 900, 1.0, 1.08)


def s_dksoru(p):
    A = p.get("_a", {})
    g = arka.manzara()
    g += dv.kisi(150, 1960, .92, "kasketli", "bel", "endise", "kisi-dayi")
    g += dv.kisi(915, 1980, .98, "genc", "isaret", "mutlu", "kisi-usta")
    g += U + pop('<g><rect x="110" y="430" width="860" height="130" rx="65" fill="#fff" stroke="#2F5737" stroke-width="7" filter="url(#golge)"/>'
                 '<text x="540" y="514" text-anchor="middle" font-size="48" font-weight="900" fill="#2F5737">📰 Haberin yarısı eksik!</text></g>', A.get("haber", 9999), 540, 495)
    for i, (e, ad) in enumerate(DORT):
        x = 165 + i * 250
        son = i == 3
        g += pop(f'<g><circle cx="{x}" cy="690" r="74" fill="{KIRMIZI if son else YESIL}" stroke="{ALTIN}" stroke-width="6" filter="url(#golge)"/>'
                 f'<text x="{x}" y="714" text-anchor="middle" font-size="64">{e}</text>'
                 f'<text x="{x}" y="806" text-anchor="middle" font-size="28" font-weight="900" fill="#14281A">{ad}</text></g>', A.get("dort", 9999) + i * 6, x, 690)
    g += pop(hap(540, 890, "⭐ 4.: Tarlana yukarıdan bakıyor", KOYU, "#FFD54F", 38), A.get("bilen", 9999), 540, 890)
    return g, (540, 900, 1.0, 1.05)


def s_dkzeytin(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += zeytin_agaci(270, 850, .98)
    g += pop('<g><rect x="500" y="490" width="490" height="230" rx="30" fill="#fff" stroke="#6b7f3a" stroke-width="7" filter="url(#golge)"/>'
             '<text x="745" y="562" text-anchor="middle" font-size="42" font-weight="900" fill="#14281A">10 dekar şartı</text>'
             '<text x="745" y="624" text-anchor="middle" font-size="42" font-weight="900" fill="#c62828">yalnız</text>'
             '<text x="745" y="684" text-anchor="middle" font-size="38" font-weight="900" fill="#55692a">zeytin sineği tuzağı</text></g>', A.get("yalniz", 9999), 745, 605)
    g += pop(hap(745, 790, "Feromon + tuzak desteği", KOYU, "#FFD54F", 32), A.get("yalniz", 9999) + 24, 745, 790)
    g += pop(sinir(220, 1010, "40", "dekardı", "#90a4ae"), A.get("kirk", 9999), 220, 1010)
    g += pop(ok(380, 1010, "#90a4ae") + sinir(540, 1010, "20", "oldu", "#b8860b"), A.get("yirmi", 9999), 540, 1010)
    g += pop(ok(700, 1010, YESIL) + sinir(860, 1010, "10", "2027'de", YESIL, 88, 112), A.get("on", 9999), 860, 1010)
    g += pop(hap(540, 1200, "✅ Zorlaşmadı, kolaylaştı", YESIL, "#fff", 40), A.get("on", 9999) + 14, 540, 1200)
    g += U + ss.rozet(1, 4, "#55692a") + dv.baslik("1. 10 DEKAR KİME?", "#55692a")
    return g, (540, 860, 1.0, 1.02)


def s_dkbugday(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += '<rect x="90" y="482" width="900" height="222" rx="34" fill="#fff" stroke="#2F5737" stroke-width="7" filter="url(#golge)"/>'
    g += "".join(bugday(150 + k * 44, 682, 104) for k in range(5))
    g += '<text x="660" y="562" text-anchor="middle" font-size="50" font-weight="900" fill="#14281A">Buğday · Arpa</text>'
    g += pop('<text x="660" y="646" text-anchor="middle" font-size="58" font-weight="900" fill="#2F5737">10 dekar şartı YOK</text>', A.get("yok", 9999), 660, 610)
    # toplam arazi: üç küçük tarla
    dar = lambda x, e: (f'<g transform="translate({x} 830) scale(.30)">{parsel(e)}</g>')
    g += pop('<g><rect x="90" y="730" width="900" height="270" rx="34" fill="#fffdf5" stroke="#E2B654" stroke-width="7" filter="url(#golge)"/>'
             + dar(230, "TARLA 1") + dar(440, "TARLA 2") + dar(650, "TARLA 3") +
             '<text x="335" y="858" text-anchor="middle" font-size="56" font-weight="900" fill="#14281A">+</text><text x="545" y="858" text-anchor="middle" font-size="56" font-weight="900" fill="#14281A">+</text>'
             '<text x="540" y="966" text-anchor="middle" font-size="40" font-weight="900" fill="#14281A">Bütün tarlalarının toplamı</text></g>', A.get("toplam", 9999), 540, 865)
    g += pop('<g><circle cx="868" cy="840" r="92" fill="#2F5737" stroke="#fff" stroke-width="8" filter="url(#golge)"/>'
             '<text x="868" y="822" text-anchor="middle" font-size="30" font-weight="900" fill="#fff">en az</text><text x="868" y="884" text-anchor="middle" font-size="52" font-weight="900" fill="#FFD54F">1 da</text></g>', A.get("bir", 9999), 868, 840)
    g += pop('<g><rect x="90" y="1040" width="900" height="190" rx="34" fill="#e8f5e9" stroke="#2F5737" stroke-width="6" filter="url(#golge)"/>'
             '<text x="170" y="1160" text-anchor="middle" font-size="84">🐄</text>'
             '<text x="420" y="1124" text-anchor="middle" font-size="44" font-weight="900" fill="#14281A">Yem bitkisinde</text>'
             '<text x="420" y="1182" text-anchor="middle" font-size="36" font-weight="800" fill="#55692a">sınır da indi</text></g>', A.get("yem", 9999), 540, 1135)
    g += pop(sinir(680, 1135, "5", "dekar", "#90a4ae", 64, 74), A.get("bes", 9999), 680, 1135)
    g += pop(f'<g transform="translate(784 1135) scale(.62)">{ok(0, 0, YESIL)}</g>' + sinir(888, 1135, "1", "dekar", YESIL, 64, 74), A.get("bire", 9999), 888, 1135)
    g += U + ss.rozet(2, 4, YESIL) + dv.baslik("2. BUĞDAYDA, ARPADA?", YESIL)
    return g, (540, 860, 1.0, 1.02)


def s_dkhesap(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += pop(hap(610, 500, "📋 Havzanın planlama listesindeyse", MAVI, "#fff", 34), A.get("liste", 9999), 610, 500)
    g += ('<g><rect x="110" y="560" width="860" height="230" rx="34" fill="#2F5737" stroke="#fff" stroke-width="7" filter="url(#golge)"/>'
          '<text x="540" y="628" text-anchor="middle" font-size="38" font-weight="900" fill="#fff">🌾 1 dekar buğday</text>'
          '<text x="540" y="738" text-anchor="middle" font-size="106" font-weight="900" fill="#FFD54F">? TL</text></g>')
    g += pop('<g><rect x="110" y="560" width="860" height="230" rx="34" fill="#2F5737" stroke="#fff" stroke-width="7" filter="url(#golge)"/>'
             '<text x="540" y="628" text-anchor="middle" font-size="38" font-weight="900" fill="#fff">🌾 1 dekar buğday · 2027 üretim yılı</text>'
             '<text x="540" y="738" text-anchor="middle" font-size="106" font-weight="900" fill="#FFD54F">1.149 TL</text></g>', A.get("bin", 9999), 540, 675)
    g += pop('<g><circle cx="250" cy="868" r="50" fill="#E2B654" stroke="#fff" stroke-width="6" filter="url(#golge)"/><text x="250" y="892" text-anchor="middle" font-size="66" font-weight="900" fill="#14281A">×</text></g>'
             + hap(590, 868, "5 dekar", "#fff", KOYU, 46, 380), A.get("bes", 9999), 440, 868)
    g += pop('<g><rect x="110" y="950" width="860" height="220" rx="34" fill="#FFD54F" stroke="#14281A" stroke-width="7" filter="url(#golge)"/>'
             '<text x="210" y="1092" text-anchor="middle" font-size="110">💰</text>'
             '<text x="610" y="1020" text-anchor="middle" font-size="40" font-weight="900" fill="#14281A">Hasan Dayı\'nın 5 dekarı</text>'
             '<text x="610" y="1130" text-anchor="middle" font-size="104" font-weight="900" fill="#c62828">5.745 TL</text></g>', A.get("toplam", 9999), 540, 1060)
    g += pop(hap(540, 1228, "Listeyi ilçe tarım müdürlüğüne sor", KOYU, "#fff", 32), A.get("toplam", 9999) + 26, 540, 1228)
    g += U + ss.rozet(3, 4, "#b8860b") + dv.baslik("3. KAÇ PARA EDER?", "#8a6100")
    return g, (540, 860, 1.0, 1.02)


def s_dkdrone(p):
    A = p.get("_a", {})
    g = ('<defs><linearGradient id="dk_gok" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8ec9f0"/><stop offset="1" stop-color="#e8f6ff"/></linearGradient></defs>'
         '<rect width="1080" height="1920" fill="url(#dk_gok)"/><rect y="1290" width="1080" height="630" fill="#9ccc65"/>')
    g += pop(uydu(290, 560, .80), A.get("uydu", 9999), 290, 560)
    g += pop('<path d="M290 650 L190 772 H390 Z" fill="#4fc3f7" opacity=".35"/>', A.get("uydu", 9999) + 8, 250, 690)
    g += pop('<path d="M745 590 L600 770 H890 Z" fill="#ffeb3b" opacity=".45"/>', A.get("drone", 9999) + 8, 745, 690)
    g += pop(drone(745, 540, 1.05), A.get("drone", 9999), 745, 540)
    # kâğıt / tarla
    g += ('<g><rect x="90" y="780" width="410" height="290" rx="26" fill="#fff" stroke="#90a4ae" stroke-width="7" filter="url(#golge)"/>'
          '<text x="295" y="842" text-anchor="middle" font-size="40" font-weight="900" fill="#14281A">📄 KÂĞITTA</text>'
          '<rect x="130" y="866" width="330" height="12" rx="6" fill="#cfd8dc"/><rect x="130" y="894" width="230" height="12" rx="6" fill="#cfd8dc"/></g>')
    g += pop('<rect x="125" y="930" width="340" height="104" rx="18" fill="#fff8e1" stroke="#E2B654" stroke-width="6"/>'
             '<text x="295" y="1000" text-anchor="middle" font-size="48" font-weight="900" fill="#14281A">🌾 BUĞDAY</text>', A.get("kagit", 9999), 295, 980)
    g += ('<g><rect x="580" y="780" width="410" height="290" rx="26" fill="#dcedc8" stroke="#689f38" stroke-width="7" filter="url(#golge)"/>'
          '<text x="785" y="842" text-anchor="middle" font-size="40" font-weight="900" fill="#14281A">🚜 TARLADA</text>'
          '<rect x="583" y="1010" width="404" height="57" fill="#8d6e63"/></g>')
    g += pop("".join(f'<g transform="translate({625+k*80} 1012)"><path d="M0 0 Q3 -50 0 -100 M0 -34 q-30 -14 -36 -44 M0 -50 q30 -14 36 -44" stroke="#558b2f" stroke-width="9" fill="none" stroke-linecap="round"/>'
                     '<ellipse cx="0" cy="-104" rx="11" ry="24" fill="#fbc02d"/></g>' for k in range(5))
             + hap(785, 884, "Başka ürün", "#fff", KIRMIZI, 32, 290), A.get("baska", 9999), 785, 960)
    g += pop('<g><circle cx="540" cy="925" r="66" fill="#c62828" stroke="#fff" stroke-width="8" filter="url(#golge)"/><text x="540" y="956" text-anchor="middle" font-size="88" font-weight="900" fill="#fff">≠</text></g>',
             A.get("baska", 9999) + 6, 540, 925)
    g += pop(hap(540, 1130, "✍️ Farklıysa düzelttir", YESIL, "#fff", 42), A.get("duzelt", 9999), 540, 1130)
    g += pop(hap(540, 1228, "❌ Düzeltmezsen o ürüne destek yok", KIRMIZI, "#fff", 36), A.get("yok", 9999), 540, 1228)
    g += U + ss.rozet(4, 4, KIRMIZI) + dv.baslik("4. YUKARIDAN BAKIYORLAR", KIRMIZI)
    return g, (540, 860, 1.0, 1.02)


def s_dkson(p):
    A = p.get("_a", {})
    g = arka.manzara()
    g += pop(f'<g transform="translate(540 760) scale(1.02)">{takvim(damga=False)}</g>', A.get("cks", 9999), 540, 760)
    g += dv.kisi(170, 1960, .98, "kasketli", "salla", "mutlu", "kisi-dayi")
    g += dv.kisi(915, 1980, .98, "genc", "isaret", "mutlu", "kisi-usta")
    g += U + pop(hap(540, 470, "✅ Önce ÇKS'ni yenile", YESIL, "#fff", 46), A.get("cks", 9999), 540, 470)
    g += pop(hap(540, 1034, "⏳ Son gün, mesai bitimine kadar", KIRMIZI, "#fff", 32), A.get("son", 9999), 540, 1034)
    return g, (540, 860, 1.0, 1.03)


def kapak_dekar(p):
    """Konuya özel kapak: koyu yaprak yeşili zemin, dev küçük tarla + 5 DEKAR tabelası + soru işareti, büyük dertli Hasan Dayı."""
    g = ('<defs><linearGradient id="kdk_z" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b2a04"/><stop offset=".6" stop-color="#4c6b0e"/><stop offset="1" stop-color="#7c9a1f"/></linearGradient></defs>'
         '<rect width="1080" height="1920" fill="url(#kdk_z)"/>'
         + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" opacity=".05"/>' for x, y, r in [(150, 820, 160), (960, 760, 120), (880, 1700, 260)]))
    g += f'<g transform="translate(385 1040) rotate(-3) scale(1.16)">{parsel()}</g>'
    g += ('<g transform="translate(700 760)"><circle r="92" fill="#FFD54F" stroke="#fff" stroke-width="10"/>'
          '<text y="50" text-anchor="middle" font-size="144" font-weight="900" fill="#c62828">?</text></g>')
    g += dv.kisi(850, 2000, .95, "kasketli", "bel", "endise", "kisi-dayi")
    return g


dv.KAPAK_GORSEL["dekar"] = kapak_dekar

dv.SAHNELER.update({"dkdayi": s_dkdayi, "dksoru": s_dksoru, "dkzeytin": s_dkzeytin, "dkbugday": s_dkbugday, "dkhesap": s_dkhesap,
                    "dkdrone": s_dkdrone, "dkson": s_dkson})
dv.ANIM_EK.update({
    "dkdayi": lambda p, kt, n: {"kanca": 6},
    "dksoru": lambda p, kt, n: {"haber": _kt(kt, "haberin", 15) - 3, "dort": _kt(kt, "dört", 60) - 3, "bilen": _kt(kt, "dördüncüsü", 100) - 3},
    "dkzeytin": lambda p, kt, n: {"yalniz": _kt(kt, "yalnız", 40) - 3, "kirk": _kt(kt, "kırk", 120) - 3, "yirmi": _kt(kt, "yirmi", 140) - 3,
                                  "on": _kt(kt, "ona", 180) - 3},
    "dkbugday": lambda p, kt, n: {"yok": _kt(kt, "yok", 60) - 3, "toplam": _kt(kt, "bütün", 90) - 3, "bir": _kt(kt, "dekarı", 130) - 6,
                                  "yem": _kt(kt, "yem", 170) - 3, "bes": _kt(kt, "beş", 190) - 3, "bire": _kt(kt, "bire", 210) - 3},
    "dkhesap": lambda p, kt, n: {"liste": _kt(kt, "havzanın", 80) - 3, "bin": _kt(kt, "dekara", 130) - 3, "bes": _kt(kt, "beş", 200) - 3,
                                 "toplam": _son(p, "yedi", 230) - 12},
    "dkdrone": lambda p, kt, n: {"uydu": _kt(kt, "uydudan", 30) - 3, "drone": _kt(kt, "drone", 50) - 3, "kagit": _kt(kt, "kâğıtta", 90) - 3,
                                 "baska": _kt(kt, "tarlada", 120) - 3, "duzelt": _kt(kt, "düzelttir", 150) - 3, "yok": _kt(kt, "düzeltmezsen", 180) - 3},
    "dkson": lambda p, kt, n: {"cks": _kt(kt, "önce", 40) - 3, "son": _kt(kt, "son", 80) - 3},
})
dv.JS_EK += r"""
Object.assign(SAHNE,{
 dkdayi(el,t){ clouds(el,t); sallan(el,t); balon(el,t); poplar(el,t); },
 dksoru(el,t){ clouds(el,t); poplar(el,t); },
 dkzeytin(el,t){ bslk(el,t); poplar(el,t); const k=$('.dktuzak',el); if(k) k.setAttribute('transform',`rotate(${(Math.sin(t*0.12)*5).toFixed(2)} 96 -150)`); },
 dkbugday(el,t){ bslk(el,t); poplar(el,t); },
 dkhesap(el,t){ bslk(el,t); poplar(el,t); },
 dkdrone(el,t){ bslk(el,t); poplar(el,t); $$('.dkdrn',el).forEach(d=>{ d.setAttribute('transform',`translate(${+d.dataset.x+Math.sin(t*0.05)*26} ${+d.dataset.y+Math.sin(t*0.11)*9}) scale(${d.dataset.s})`); });
   $$('.dkper',el).forEach((r,i)=>r.setAttribute('rx',(20+46*Math.abs(Math.sin(t*1.3+i))).toFixed(1))); $$('.dkled',el).forEach(l=>l.setAttribute('opacity',(t%20)<10?1:.25)); },
 dkson(el,t){ clouds(el,t); poplar(el,t); },
});
"""
