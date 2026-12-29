"""Dayı Soruyor #28-#31 (29.12.2026 - 01.01.2027). Ortak: hacilis (dayı + konu çizimi p["konu"], balon, kanca), hsoru (p["ikon"], p["hap"], p["ust"]).
#28 Mibzer mi, fırfır mı?      mftohum, mfderin, mfyer        kapak: firfir (mor)
#29 Toprağı un gibi yapıyorsan unkaymak, unucar, unayar, ungecis kapak: un (kiremit)
#30 Derin sürdükçe verim?      drbahar, drverim, drmazot, drguz kapak: derin (lacivert)
#31 Yokuş aşağı sürersen?      ykoluk, ykdik, ykserit, ykdevril kapak: yokus (fırtına grisi)
Kaynaklar 28.12.2026'da okundu: K.Maraş ve Gaziantep İl Tarım (tohum), Bakanlık hububat.pdf (mibzer önerisi), Siirt Ü. ders notu (serpme yonca/çayır);
TODAB Buğday-Arpa kitabı + Ankara Ü. Toprak İşleme (kaymak, toz, erozyon, az sürüm); Koyunculuk/Trakya/Ege araştırma enst. (bahar 10-15, güz 20-25 cm, derinliği değiştir),
TÜBİTAK tar-23-ek5-10 (Orta Anadolu ayçiçeği 14-16 cm); Ankara Ü. 13. Hafta ve Alata broşürü (eğime dik sürüm, %50, şerit, teras). Sahne içeriği y <= 1270.
"""
import math, random, re
import dayi_video as dv
import dayi, arka, cizim
import soguk_sahneler as ss
from toprak_sahneler import pop, hap, zemin_krem, _kt, bugday, cuval, tik
from cizim import traktor
from rotor_sahneler import tambur
from pulluk_sahneler import govde_yan

U = "<!--UST-->"
YESIL, KIRMIZI, KOYU, ALTIN, MAVI, KAHVE = "#2F5737", "#c62828", "#14281A", "#E2B654", "#1565c0", "#7a5233"


def _n(p, kok, k=0, vars=9999, geri=3):
    """kok ile başlayan k. kelimenin karesi (k=-1: sonuncu)."""
    m = [re.sub(r"[^\wçğıöşü]", "", w.lower()) for w in p.get("metin", "").split()]; t = p.get("kelime_t") or []
    ix = [i for i, w in enumerate(m) if w.startswith(kok) and i < len(t)]
    if not ix or (k >= 0 and k >= len(ix)):
        return vars
    return max(2, round(t[ix[k]] * dv.FPS) - geri)


def T(x, y, s, fs, renk=KOYU, a="middle", w=900):
    return f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{fs}" font-weight="{w}" fill="{renk}">{s}</text>'


def kutu(x, y, w, h, renk="#fff", kenar=YESIL, rx=32):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{renk}" stroke="{kenar}" stroke-width="7" filter="url(#golge)"/>'


def toprak(x, y, w, h, ton=KAHVE, rx=22, cid=None):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{ton}"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" filter="url(#a_doku)" opacity=".5"/>'
            + "".join(f'<circle cx="{x+18+(k*67)%(w-36)}" cy="{y+24+(k*43)%max(1,h-40)}" r="{4+k%4*2}" fill="#4f3520"/>' for k in range(int(w * h / 8000))))


def tohum(x, y, s=1.0, a=0):
    return f'<g transform="translate({x} {y}) rotate({a}) scale({s})"><ellipse rx="15" ry="9" fill="#e6b84a" stroke="#8d6a1f" stroke-width="3"/><path d="M-9 0 H9" stroke="#8d6a1f" stroke-width="2.5"/></g>'


def fide(x, y, h=90, renk="#66bb6a"):
    return (f'<path d="M{x} {y} q-3 {-h*.5:.0f} 0 {-h}" stroke="{renk}" stroke-width="8" fill="none" stroke-linecap="round"/>'
            f'<path d="M{x} {y-h*.45:.0f} q-26 -14 -34 -44 M{x} {y-h*.55:.0f} q26 -14 34 -44" stroke="{renk}" stroke-width="7" fill="none" stroke-linecap="round"/>')


def karga(x, y, s=1.0):
    return (f'<g class="karga" data-x="{x}" data-y="{y}" data-s="{s}" transform="translate({x} {y}) scale({s})"><path d="M-46 -30 Q-20 -66 24 -52 Q52 -44 50 -20 Q30 2 -10 -2 Q-34 -2 -84 -8 Z" fill="#212121"/>'
            '<circle cx="42" cy="-52" r="21" fill="#212121"/><path d="M58 -56 L88 -44 L58 -40 Z" fill="#f9a825"/><circle cx="48" cy="-57" r="5" fill="#fff"/><circle cx="49" cy="-57" r="2.4" fill="#000"/>'
            '<path d="M0 -4 V18 M16 -6 V18" stroke="#f9a825" stroke-width="5"/></g>')


def firfir(s=1.0):
    """Asılır fırfır (serpme makinesi): (0,0) alt askı pimi, sola uzanır; huni + dönen disk."""
    return (f'<g transform="scale({s})"><path d="M0 0 L-28 -205 L-70 0" fill="none" stroke="#37474f" stroke-width="16"/><path d="M-10 -20 H-200 V60" stroke="#37474f" stroke-width="18" fill="none"/>'
            '<path d="M-330 -330 H-40 L-140 -90 H-230 Z" fill="#ffca28" stroke="#b28704" stroke-width="8" stroke-linejoin="round"/><path d="M-344 -346 H-26 V-322 H-344 Z" fill="#b28704"/>'
            '<path d="M-300 -350 Q-185 -400 -70 -350 Z" fill="#e6b84a"/><rect x="-206" y="-92" width="42" height="60" fill="#455a64"/>'
            '<ellipse cx="-185" cy="-26" rx="104" ry="17" fill="#90a4ae" stroke="#455a64" stroke-width="5"/><path class="ffd" d="M-280 -30 H-90" stroke="#37474f" stroke-width="9"/></g>')


def ucan(x, y, n=16, r=260, cls="ucan", renk="#e6b84a"):
    return "".join(f'<ellipse class="{cls}" data-x="{x}" data-y="{y}" data-r="{r}" data-i="{i}" rx="9" ry="6" fill="{renk}" stroke="#8d6a1f" stroke-width="2" opacity="0"/>' for i in range(n))


def toz(x, y, n=12, r=220, renk="#c9a77c"):
    return "".join(f'<circle class="htoz" data-x="{x}" data-y="{y}" data-r="{r}" data-i="{i}" r="{18+i%4*9}" fill="{renk}" opacity="0"/>' for i in range(n))


def yagmur(x1, x2, y1, y2, n=18):
    return "".join(f'<path class="hyag" data-x="{x1+(i*61)%(x2-x1)}" data-y1="{y1}" data-y2="{y2}" data-i="{i}" d="M0 0 l-7 32" stroke="#42a5f5" stroke-width="7" stroke-linecap="round"/>' for i in range(n))


def bulut(x, y, s=1.0, renk="#78909c"):
    return f'<g transform="translate({x} {y}) scale({s})" fill="{renk}"><circle cx="-60" r="46"/><circle cy="-26" r="62"/><circle cx="66" cy="-4" r="50"/><rect x="-100" y="0" width="210" height="46" rx="23"/></g>'


def cetvel(x, y, cm, px=11, w=70):
    """Dikey cetvel: y = toprak yüzeyi, cm derinliğe kadar; px = 1 cm."""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{cm*px}" rx="8" fill="#fff8e1" stroke="#8d6e63" stroke-width="5"/>'
            + "".join(f'<path d="M{x} {y+c*px} h{34 if c%5==0 else 18}" stroke="#5d4037" stroke-width="{4 if c%5==0 else 2.5}"/>' + (T(x + w - 4, y + c * px + 9, c, 24, "#5d4037", "end") if c % 5 == 0 and 0 < c < cm else "") for c in range(1, cm)))


# ------------------------------------------------------------------ ortak sahneler
def konu_firfir():
    return (f'<g class="hgit" transform="translate(800 1170) scale(.42)">{traktor("normal")}<g transform="translate(-235 -120)">{firfir()}</g></g>' + ucan(620, 1100, 18, 190))


def konu_un():
    return (toz(560, 1180, 12, 150) + f'<g transform="translate(800 1170) scale(.42)">{traktor("mutlu")}<g transform="translate(-235 -120)">{dayi.rotavator(1.0, False)}</g></g>')


def konu_derin():
    return ('<path d="M470 1172 H1080 V1330 H470 Z" fill="#5d3f26"/><path d="M470 1172 H1080" stroke="#8d6040" stroke-width="10"/>'
            f'<g transform="translate(860 1172) scale(.40)">{traktor("normal")}<g transform="translate(-235 -30)">{cizim.pulluk(3, 1.0)}</g></g>'
            '<path d="M480 1172 H760 V1215 H480 Z" fill="#6f4b2c" opacity=".75"/>')


def konu_yokus():
    a = 15; t = math.tan(math.radians(a)); ox, oy = 740, 1090
    yl, yr = oy - (ox - 380) * t, oy + (1080 - ox) * t
    return (f'<path d="M380 {yl:.0f} L1090 {yr:.0f} V1500 H380 Z" fill="#7a5233"/><path d="M380 {yl:.0f} L1090 {yr:.0f}" stroke="#5d3f26" stroke-width="12"/>'
            + "".join(f'<path d="M400 {yl+50+k*46:.0f} L1090 {yr+40+k*46:.0f}" stroke="#5d3f26" stroke-width="8" opacity=".7"/>' for k in range(5))
            + f'<g transform="translate({ox} {oy}) rotate({a}) scale(.36)">{traktor("mutlu")}<g transform="translate(-235 -120)">{cizim.pulluk(3, 1.0)}</g></g>')


KONU = {"firfir": konu_firfir, "un": konu_un, "derin": konu_derin, "yokus": konu_yokus}


def s_hacilis(p):
    A = p.get("_a", {})
    g = arka.manzara() + KONU[p["konu"]]()
    g += dv.kisi(235, 2050, 1.42, "kasketli", "bel", p.get("ifade", "mutlu"), "kisi-dayi") + U
    if p.get("kanca"):
        g += pop(hap(540, 196, p["kanca"], KIRMIZI, "#fff", 34), A.get("kanca", 6), 540, 196)
    g += '<g class="balon" data-x="540" data-y="420">' + dayi.balon(70, 250, 940, 300, p.get("balon", ["?"]), 300, 640, 52) + '</g>'
    return g, (400, 900, 1.0, 1.05)


def s_hsoru(p):
    A = p.get("_a", {}); I = p["ikon"]; n = len(I)
    g = arka.manzara() + dv.kisi(150, 1960, .92, "kasketli", "bel", "endise", "kisi-dayi") + dv.kisi(915, 1980, .98, "genc", "isaret", "mutlu", "kisi-usta") + U
    g += pop(kutu(90, 430, 900, 130, "#fff", YESIL, 65) + T(540, 514, p["ust"], p.get("ustfs", 46), YESIL), A.get("ust", 6), 540, 495)
    for i, (e, ad) in enumerate(I):
        x = 540 + (i - (n - 1) / 2) * (250 if n == 4 else 300); son = i == p.get("son", n - 1)
        g += pop(f'<circle cx="{x}" cy="690" r="76" fill="{KIRMIZI if son else YESIL}" stroke="{ALTIN}" stroke-width="6" filter="url(#golge)"/>' + T(x, 715, e, 66) + T(x, 808, ad, 29),
                 A.get("dort", 60) + i * 6, x, 690)
    if p.get("hap"): g += pop(hap(540, 892, p["hap"], KOYU, "#FFD54F", p.get("hapfs", 36)), A.get("bilen", 100), 540, 892)
    return g, (540, 900, 1.0, 1.05)


# ------------------------------------------------------------------ #28
def s_mftohum(p):
    A = p.get("_a", {})
    g = zemin_krem()
    for x, ad, c, n in ((290, "🚜 MİBZER", YESIL, 9), (790, "🌀 FIRFIR", KIRMIZI, 9)):
        g += kutu(x - 210, 480, 420, 420, "#fff", c) + T(x, 550, ad, 46, c) + '<path d="M%d 850 H%d" stroke="#8d6e63" stroke-width="8" stroke-linecap="round"/>' % (x - 160, x + 160)
        g += "".join(tohum(x - 120 + (k % 5) * 60, 832 - (k // 5) * 26, 1.5, k * 40) for k in range(n + 6))
    g += pop("".join(tohum(690 + (k % 4) * 66, 750 - (k // 4) * 26, 1.5, k * 50) for k in range(8)) + hap(790, 636, "+4-5 kg/dekar", KIRMIZI, "#fff", 40), A.get("fazla", 9999), 790, 700)
    g += pop(hap(290, 640, "Yeterli tohum ✅", YESIL, "#fff", 36), A.get("fazla", 9999), 290, 640)
    g += pop(hap(540, 950, "İl tarım müdürlüklerinin rakamı", KOYU, "#FFD54F", 30), A.get("il", 9999), 540, 950)
    g += pop(kutu(90, 1000, 900, 240, "#FFD54F", KOYU) + "".join(f'<g transform="translate({165+k*62} 1212) scale(.40)">{cuval(0, 0, 1.0, "TOHUM")}</g>' for k in range(5))
             + T(720, 1078, "100 dekarda", 44) + T(720, 1160, "400-500 kilo", 66, KIRMIZI) + T(720, 1212, "fazla tohum", 36), A.get("yuz", 9999), 540, 1120)
    g += U + ss.rozet(1, 3, KIRMIZI) + dv.baslik("1. TOHUM", YESIL)
    return g, (540, 860, 1.0, 1.02)


def s_mfderin(p):
    A = p.get("_a", {}); Y = 760; rnd = random.Random(4)
    g = zemin_krem()
    for x0, c, ad in ((70, YESIL, "🚜 MİBZER"), (560, KIRMIZI, "🌀 FIRFIR")):
        g += f'<rect x="{x0}" y="560" width="450" height="{Y-560}" fill="#d6ecf9"/>' + toprak(x0, Y, 450, 300, rx=0) + f'<path d="M{x0} {Y} h450" stroke="#4a301c" stroke-width="9"/>'
        g += f'<rect x="{x0}" y="560" width="450" height="{Y+300-560}" rx="14" fill="none" stroke="{c}" stroke-width="9"/>' + hap(x0 + 225, 520, ad, c, "#fff", 40, 330)
    g += "".join(tohum(115 + k * 72, Y + 90, 1.4) for k in range(6)) + f'<path d="M80 {Y+90} h430" stroke="#FFD54F" stroke-width="5" stroke-dasharray="16 12"/>'
    g += pop("".join(f'<path d="M{115+k*72} {Y+82} V{Y}" stroke="#a5d6a7" stroke-width="6"/>' + fide(115 + k * 72, Y, 104) for k in range(6)), A.get("beraber", 9999), 295, Y)
    d = [(605, 190), (672, 0), (738, 60), (806, 235), (872, 0), (940, 110), (978, 30)]
    g += "".join(tohum(x, Y + (y if y else -8), 1.4, y) for x, y in d)
    g += pop("".join(fide(x, Y, h, c) for x, h, c in ((738, 100, "#66bb6a"), (940, 46, "#9ccc65"))), A.get("birornek", 9999), 830, Y)
    g += pop(karga(690, Y - 20, .95) + karga(885, Y - 20, .85), A.get("kus", 9999), 790, Y - 30)
    g += pop(hap(295, 1130, "✅ Hepsi aynı derinlikte", YESIL, "#fff", 31), A.get("ayni", 9999), 295, 1130)
    g += pop(hap(785, 1130, "Kimi derin, kimi yüzeyde", KIRMIZI, "#fff", 29), A.get("kimi", 9999), 785, 1130)
    g += pop(hap(540, 1218, "❌ Tarla bir örnek çıkmaz", KOYU, "#FFD54F", 38), A.get("birornek", 9999), 540, 1218)
    g += U + ss.rozet(2, 3, YESIL) + dv.baslik("2. DERİNLİK", YESIL)
    return g, (540, 860, 1.0, 1.02)


def yonca(x, y, s=1.0):
    yap = lambda a: f'<g transform="rotate({a})"><ellipse cy="-34" rx="17" ry="30" fill="#43a047" stroke="#2e7d32" stroke-width="3"/><path d="M0 -10 V-50" stroke="#a5d6a7" stroke-width="3"/></g>'
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V110" stroke="#43a047" stroke-width="8"/>{yap(0)}{yap(-75)}{yap(75)}</g>'


def s_mfyer(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += '<g transform="translate(690 800) scale(.82)">' + firfir() + '</g>' + ucan(540, 780, 18, 260)
    g += toprak(70, 860, 940, 60, "#7a5233", 14)
    g += pop(kutu(80, 950, 440, 170, "#e8f5e9") + yonca(150, 1010, .72) + yonca(210, 1030, .55) + T(365, 1022, "Yonca", 48) + T(365, 1080, "serpme ✅", 36, YESIL), A.get("yonca", 9999), 300, 1035)
    g += pop(kutu(560, 950, 440, 170, "#e8f5e9") + "".join(f'<path d="M{640+k*7} 1088 q{(k-3)*5} -50 {(k-3)*9} -100" stroke="#66bb6a" stroke-width="7" fill="none" stroke-linecap="round"/>' for k in range(7))
             + T(865, 1022, "Çayır otu", 40) + T(865, 1080, "serpme ✅", 36, YESIL), A.get("cayir", 9999), 780, 1035)
    g += pop(kutu(80, 1146, 920, 110, YESIL, ALTIN) + T(540, 1218, "🌾 Buğdayda öneri: MİBZER", 48, "#fff"), A.get("bugday", 9999), 540, 1200)
    g += U + ss.rozet(3, 3, "#b8860b") + dv.baslik("3. FIRFIRIN HAKLI OLDUĞU YER", "#8a6100", fs=46)
    return g, (540, 860, 1.0, 1.02)


# ------------------------------------------------------------------ #29
def s_unkaymak(p):
    A = p.get("_a", {}); Y = 830
    g = '<rect width="1080" height="1920" fill="#cfe0ea"/>' + bulut(300, 520, 1.3) + bulut(760, 540, 1.5, "#607d8b")
    g += f'<g class="hgor" data-t="{A.get("yagmur", 60)}" opacity="0">' + yagmur(90, 1000, 600, Y - 10, 22) + '</g>'
    g += toprak(0, Y, 1080, 1090, "#a98055", 0) + "".join(f'<circle cx="{(k*37)%1080}" cy="{Y+12+(k*29)%300}" r="3" fill="#d2ad82"/>' for k in range(150))
    g += f'<g class="hgor" data-t="{A.get("kabuk", 110)}" opacity="0"><rect x="-10" y="{Y-6}" width="1100" height="52" fill="#5d4037"/>' + "".join(f'<path d="M{60+k*130} {Y-6} l{14-(k%3)*12} 26 l-10 26" stroke="#2f1d14" stroke-width="5" fill="none"/>' for k in range(9)) + '</g>'
    for k in range(5):
        x = 150 + k * 195
        g += tohum(x, Y + 190, 1.6) + f'<path class="hfil" data-t="{A.get("filiz", 150)}" d="M{x} {Y+180} C{x} {Y+130} {x-6} {Y+80} {x+10} {Y+58} q24 -12 44 14" stroke="#c5e1a5" stroke-width="11" fill="none" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>'
    g += pop(hap(540, 740, "🧱 KABUK (kaymak tabakası)", "#5d4037", "#fff", 40), A.get("kabuk", 9999) + 6, 540, 740)
    g += pop(hap(540, 1130, "🌱 Filiz kabuğu delemez", KIRMIZI, "#fff", 44), A.get("delemez", 9999), 540, 1130)
    g += U + ss.rozet(1, 4, "#5d4037") + dv.baslik("1. KAYMAK BAĞLAR", "#5d4037")
    return g, (540, 860, 1.0, 1.03)


def s_unucar(p):
    A = p.get("_a", {})
    g = '<rect width="1080" height="1920" fill="#dfeaf0"/><path d="M0 860 L1080 960 V1920 H0 Z" fill="#a98055"/><path d="M0 860 L1080 960 V1920 H0 Z" filter="url(#a_doku)" opacity=".4"/>'
    g += "".join(f'<path d="M0 {900+k*60} L1080 {1000+k*60}" stroke="#8b6642" stroke-width="6"/>' for k in range(7))
    g += f'<g class="hgor" data-t="{A.get("toz", 10)}" opacity="0">' + "".join(f'<path class="hruz" data-i="{k}" d="M0 0 q60 -26 130 0 t130 0" stroke="#90a4ae" stroke-width="9" fill="none" stroke-linecap="round"/>' for k in range(6)) + toz(120, 860, 16, 760, "#c2a07a") + '</g>'
    g += (f'<g class="hgor" data-t="{A.get("sel", 100)}" opacity="0"><path d="M420 900 C480 960 380 1020 470 1090 S430 1200 560 1290 H760 C640 1200 720 1130 640 1060 S640 960 560 912 Z" fill="#8d6e4a"/>'
          + "".join(f'<path class="hsel" data-i="{k}" d="M470 {930+k*56} q46 22 92 0 t92 10" stroke="#6d4c33" stroke-width="8" fill="none" stroke-linecap="round" opacity=".8"/>' for k in range(6)) + '</g>')
    g += pop(kutu(80, 480, 440, 130, "#fff", "#607d8b") + T(300, 566, "💨 Rüzgâr alır", 48), A.get("ruzgar", 9999), 300, 545)
    g += pop(kutu(560, 480, 440, 130, "#fff", MAVI) + T(780, 566, "🌊 Sel alır", 50), A.get("sel", 9999), 780, 545)
    g += pop(hap(540, 1218, "❌ O toprak geri gelmez", KIRMIZI, "#fff", 46), A.get("geri", 9999), 540, 1218)
    g += U + ss.rozet(2, 4, KIRMIZI) + dv.baslik("2. TOPRAĞIN UÇAR GİDER", KIRMIZI, fs=52)
    return g, (540, 860, 1.0, 1.02)


def s_unayar(p):
    A = p.get("_a", {})
    g = zemin_krem() + toprak(60, 900, 960, 130, "#a98055")
    g += f'<g transform="translate(300 800)"><g class="hdon" data-hz="11">{tambur(165, 8, True)}</g></g>' + toz(170, 900, 10, 130)
    g += f'<g class="hyavas" transform="translate(690 900) scale(.42)">{traktor("normal")}</g>'
    g += pop(hap(300, 530, "Rotor HIZLI 🌀", KIRMIZI, "#fff", 42), A.get("hizli", 9999), 300, 530) + pop(hap(780, 530, "Traktör YAVAŞ 🐢", KIRMIZI, "#fff", 38), A.get("yavas", 9999), 780, 530)
    g += pop(hap(540, 968, "= UN GİBİ TOPRAK ❌", KOYU, "#FFD54F", 44), A.get("un", 9999), 540, 968)
    g += pop(kutu(80, 1070, 440, 160, "#e8f5e9") + T(300, 1138, "⬇️ Devri", 46) + T(300, 1198, "düşür", 46, YESIL), A.get("devri", 9999), 300, 1150)
    g += pop(kutu(560, 1070, 440, 160, "#e8f5e9") + T(780, 1138, "⬆️ Traktörü", 44) + T(780, 1198, "biraz hızlandır", 42, YESIL), A.get("hizlandir", 9999), 780, 1150)
    g += pop(f'<circle cx="540" cy="1150" r="42" fill="{ALTIN}" stroke="#fff" stroke-width="6"/>' + T(540, 1162, "ya da", 25), A.get("hizlandir", 9999), 540, 1150)
    g += U + ss.rozet(3, 4, "#e65100") + dv.baslik("3. ROTOVATÖR AYARI", "#e65100")
    return g, (540, 860, 1.0, 1.02)


def s_ungecis(p):
    A = p.get("_a", {}); Y = 960
    g = zemin_krem()
    g += pop(kutu(80, 480, 440, 200, "#fff", KIRMIZI) + T(300, 560, "🚜🚜🚜🚜🚜", 48) + T(300, 640, "çok geçiş ❌", 44, KIRMIZI), 4, 300, 580)
    g += pop(kutu(560, 480, 440, 200, "#e8f5e9") + T(780, 560, "🚜", 56) + T(780, 640, "az geçiş ✅", 44, YESIL), A.get("iyi", 9999), 780, 580)
    g += pop(hap(540, 750, "💧 Toprak tavındayken gir", MAVI, "#fff", 42), A.get("tav", 9999), 540, 750)
    rnd = random.Random(3)
    g += pop(f'<rect x="80" y="830" width="920" height="170" rx="20" fill="#9a7048"/>' + "".join(f'<circle cx="{95+rnd.random()*890:.0f}" cy="{842+rnd.random()*148:.0f}" r="{5+rnd.random()*9:.0f}" fill="{rnd.choice(["#7a5233","#b98d5f","#6b4628"])}"/>' for _ in range(150))
             + hap(540, 915, "ÜSTÜ: ufalanmış", "#fff", KOYU, 38), A.get("ustu", 9999), 540, 915)
    g += pop(toprak(80, 1000, 920, 230, "#5d3f26", 20) + hap(540, 1115, "ALTI: oturmuş", KOYU, "#FFD54F", 40), A.get("alti", 9999), 540, 1115)
    g += U + ss.rozet(4, 4, YESIL) + dv.baslik("4. AZ GEÇİŞ, ÇOK FAYDA", YESIL, fs=52)
    return g, (540, 860, 1.0, 1.02)


# ------------------------------------------------------------------ #30
def _derin_zemin(Y=680, H=560):
    return '<rect width="1080" height="1920" fill="#e3f0f7"/>' + arka._bulut(200, 560, .4) + toprak(0, Y, 1080, 1920 - Y, KAHVE, 0) + f'<path d="M0 {Y} H1080" stroke="#4a301c" stroke-width="10"/>'


def bant(y1, y2, renk, x=170, w=840, op=.45):
    return f'<rect x="{x}" y="{y1}" width="{w}" height="{y2-y1}" fill="{renk}" opacity="{op}"/><path d="M{x} {y1} h{w} M{x} {y2} h{w}" stroke="{renk}" stroke-width="6" stroke-dasharray="20 12"/>'


def pul(x, Y, cm, px, s=1.35):
    """Pulluk gövdesi: uç demiri cm derinlikte. Payanda toprağın üstüne çıkar."""
    uc = Y + cm * px
    return f'<g transform="translate({x} {uc-150*s:.0f}) scale({s})"><path d="M0 0 V-260" stroke="#7f1010" stroke-width="18"/>{govde_yan(0, 0)}</g>'


def s_drbahar(p):
    A = p.get("_a", {}); Y, px = 700, 16
    g = _derin_zemin(Y) + cetvel(70, Y, 30, px, 84)
    g += f'<g class="hin" data-t1="{A.get("yeter", 150)}" data-d="{12*px}">{pul(420, Y, 25, px)}</g>'
    g += f'<g class="hgor" data-t="{A.get("tav", 60)}" opacity="0">' + "".join(f'<text class="hbuh" data-i="{k}" data-x="{560+k*85}" data-y="{Y+60}" font-size="54">💧</text>' for k in range(5)) + '</g>'
    g += pop(hap(745, 560, "💧 Derin sürersen tav kaçar", KIRMIZI, "#fff", 32), A.get("tav", 9999), 745, 560)
    g += pop(bant(Y + 10 * px, Y + 15 * px, "#66bb6a") + hap(745, Y + 12.5 * px, "10-15 cm yeter ✅", YESIL, "#fff", 44), A.get("yeter", 9999), 745, Y + 200)
    g += pop(hap(620, 1218, "Araştırma enstitülerinin önerisi", KOYU, "#FFD54F", 32), A.get("enst", 9999), 620, 1218)
    g += U + ss.rozet(1, 4, YESIL) + dv.baslik("1. BAHARDA DERİN SÜRME", YESIL, fs=50)
    return g, (540, 860, 1.0, 1.02)


def aycicek(x, y, h=260, s=1.0):
    yap = "".join(f'<ellipse cx="0" cy="-62" rx="15" ry="32" fill="#fbc02d" stroke="#f57f17" stroke-width="2" transform="rotate({a})"/>' for a in range(0, 360, 24))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 Q8 {-h/2:.0f} 0 {-h}" stroke="#558b2f" stroke-width="14" fill="none"/><path d="M2 {-h*.4:.0f} q60 -40 92 -8 q-46 34 -92 8 M2 {-h*.6:.0f} q-60 -40 -92 -8 q46 34 92 8" fill="#7cb342"/>'
            f'<g transform="translate(0 {-h})">{yap}<circle r="42" fill="#5d4037"/><circle r="26" fill="#4e342e"/></g></g>')


def s_drverim(p):
    A = p.get("_a", {}); Y, px = 850, 14
    g = _derin_zemin(Y) + "".join(aycicek(x, Y, 235, .95) for x in (330, 540, 750, 940)) + cetvel(70, Y, 28, px, 84)
    g += pop(hap(560, 505, "🌻 Orta Anadolu, ayçiçeği denemesi", MAVI, "#fff", 34), A.get("orta", 9999), 560, 505)
    g += pop(bant(Y + 14 * px, Y + 16 * px, "#FFD54F", op=.75) + hap(620, Y + 15 * px, "En uygun: 14-16 cm", "#FFD54F", KOYU, 48), A.get("ondort", 9999), 620, Y + 210)
    g += pop(hap(620, 1218, "Kaynak: TÜBİTAK tarım dergisi", KOYU, "#fff", 30), A.get("ondort", 9999) + 24, 620, 1218)
    g += U + ss.rozet(2, 4, "#b8860b") + dv.baslik("2. FAZLASI VERİM GETİRMİYOR", "#8a6100", fs=46)
    return g, (540, 860, 1.0, 1.02)


def s_drmazot(p):
    A = p.get("_a", {})
    from destek_sahneler import bidon
    g = zemin_krem()
    g += pop(kutu(80, 480, 440, 500, "#fff", KIRMIZI) + f'<g transform="translate(300 770) scale(.62)">{bidon("MAZOT", "#c62828", False)}</g>' + T(300, 940, "Mazot ⬆️", 54, KIRMIZI), A.get("yakar", 9999), 300, 730)
    g += pop(kutu(560, 480, 440, 500, "#fff", "#546e7a") + f'<g transform="translate(790 640) scale(1.25)">{govde_yan(0, 0)}<path d="M-88 150 l22 -10 l-4 18 Z" fill="#fff"/></g><path d="M640 860 l26 -18 l20 16 l24 -20" stroke="{KIRMIZI}" stroke-width="7" fill="none"/>'
             + T(780, 940, "Aşınma ⬆️", 52, "#37474f"), A.get("yipranir", 9999), 780, 730)
    g += pop(kutu(80, 1030, 920, 200, "#FFD54F", KOYU) + T(540, 1112, "💸 Derin sürüm", 54) + T(540, 1190, "pahalı sürüm", 60, KIRMIZI), 4, 540, 1130)
    g += U + ss.rozet(3, 4, KIRMIZI) + dv.baslik("3. DERİN SÜRÜM PAHALI", KIRMIZI, fs=54)
    return g, (540, 860, 1.0, 1.02)


def s_drguz(p):
    A = p.get("_a", {}); Y, px = 640, 13
    g = _derin_zemin(Y) + cetvel(40, Y, 34, px, 80)
    g += pop(bant(Y + 20 * px, Y + 25 * px, "#66bb6a", 130, 910, .4) + hap(580, 560, "🍂 Güz sürümü: 20-25 cm", YESIL, "#fff", 44), A.get("yirmi", 9999), 580, 700)
    for k, (cm, ad) in enumerate(((20, "1. yıl"), (25, "2. yıl"), (22, "3. yıl"))):
        x = 180 + k * 280
        g += pop(f'<path d="M{x} {Y} V{Y+cm*px} H{x+220} V{Y} Z" fill="#a98055" stroke="#ffcc80" stroke-width="6"/>' + T(x + 110, Y + 70, ad, 40, "#fff") + T(x + 110, Y + 150, f"{cm} cm", 56, "#FFD54F"), A.get("degistir", 9999) + k * 9, x + 110, Y + 120)
    g += pop(f'<rect x="130" y="{Y+26.5*px:.0f}" width="910" height="62" rx="10" fill="#6d645a"/>' + "".join(f'<path d="M{150+j*44} {Y+27.5*px:.0f} l16 40" stroke="#4a443d" stroke-width="5"/>' for j in range(20))
             + T(585, Y + 26.5 * px + 43, "SERT TABAN", 40, "#fff"), A.get("taban", 9999), 585, Y + 370)
    g += pop(hap(585, 1128, "⚠️ Hep aynı derinlik = sert taban", KIRMIZI, "#fff", 38), A.get("taban", 9999) + 4, 585, 1128)
    g += pop(hap(585, 1218, "✅ Derinliği her yıl değiştir", YESIL, "#fff", 42), A.get("degistir", 9999) + 30, 585, 1218)
    g += U + ss.rozet(4, 4, "#e65100") + dv.baslik("4. HER YIL AYNI DERİNLİK", "#e65100", fs=50)
    return g, (540, 860, 1.0, 1.02)


# ------------------------------------------------------------------ #31
def yamac(dik=True, su=True, kay=False):
    """Karşıdan görünen yamaç tarla. dik=False: çizgiler yukarıdan aşağı; True: eğime dik (yatay)."""
    ust, alt = 640, 1180
    g = '<rect width="1080" height="1920" fill="#c9d8e2"/>' + bulut(250, 545, 1.1) + bulut(800, 530, 1.3, "#607d8b") + yagmur(80, 1010, 590, 1100, 20)
    g += f'<path d="M0 {ust+90} Q270 {ust-50} 540 {ust} T1080 {ust+50} V1920 H0 Z" fill="#7cb342"/>'
    g += f'<path d="M260 {ust+20} Q540 {ust-20} 830 {ust+30} L990 {alt} H90 Z" fill="#8a5e3a" stroke="#5d3f26" stroke-width="8"/>'
    if dik:
        for k in range(8):
            y = ust + 55 + k * 66; t = (y - ust) / (alt - ust); x1, x2 = 250 - 155 * t, 838 + 145 * t
            g += f'<path d="M{x1:.0f} {y} Q540 {y-26} {x2:.0f} {y}" stroke="#5d3f26" stroke-width="16" fill="none"/><path class="hset" data-i="{k}" d="M{x1:.0f} {y-11} Q540 {y-37} {x2:.0f} {y-11}" stroke="#4fc3f7" stroke-width="9" fill="none" opacity="0"/>'
    else:
        for k in range(9):
            a = 285 + k * 65; b = 120 + k * 105
            g += f'<path d="M{a} {ust+26} L{b} {alt}" stroke="#5d3f26" stroke-width="15"/><path class="hak" data-i="{k}" d="M{a} {ust+26} L{b} {alt}" stroke="#a1662f" stroke-width="9" stroke-dasharray="34 26"/>'
    return g


def s_ykoluk(p):
    A = p.get("_a", {})
    g = yamac(False)
    g += f'<g class="hgor" data-t="{A.get("alip", 120)}" opacity="0"><path d="M60 1180 Q200 1110 380 1160 T720 1150 T1020 1180 V1270 H60 Z" fill="#7a5230"/>' + T(300, 1240, "🟤 toprak", 40, "#fff") + T(760, 1240, "⚪ gübre", 40, "#fff") + '</g>'
    g += pop(hap(540, 800, "💧 Her iz suya OLUK olur", KIRMIZI, "#fff", 44), A.get("oluk", 9999), 540, 800)
    g += pop(hap(540, 1050, "Toprağı da gübreyi de götürür", KOYU, "#FFD54F", 38), A.get("alip", 9999), 540, 1050)
    g += U + ss.rozet(1, 4, KIRMIZI) + dv.baslik("1. YOKUŞ AŞAĞI SÜRERSEN", KIRMIZI, fs=50)
    return g, (540, 860, 1.0, 1.02)


def s_ykdik(p):
    A = p.get("_a", {})
    g = yamac(True)
    g += pop(hap(540, 760, "↔️ Eğime DİK sür", YESIL, "#fff", 52), A.get("dik", 9999), 540, 760)
    g += pop(hap(540, 900, "Her iz bir set: suyu tutar 💧", MAVI, "#fff", 40), A.get("set", 9999), 540, 900)
    g += pop(kutu(130, 1010, 820, 210, "#FFD54F", KOYU) + T(540, 1090, "Toprak kaybı", 50) + T(540, 1176, "%50'ye kadar azalabilir", 54, KIRMIZI), A.get("yari", 9999), 540, 1115)
    g += U + ss.rozet(2, 4, YESIL) + dv.baslik("2. DOĞRUSU: EĞİME DİK", YESIL, fs=54)
    return g, (540, 860, 1.0, 1.02)


def s_ykserit(p):
    A = p.get("_a", {})
    g = zemin_krem()
    sol = '<path d="M80 760 L520 560 V1010 H80 Z" fill="#8a5e3a"/>' + "".join(f'<path d="M{80+k*88} {760-k*40} L{80+(k+1)*88} {760-(k+1)*40} V1010 H{80+k*88} Z" fill="{"#66bb6a" if k%2 else "#a9794c"}"/>' for k in range(5)) \
        + "".join(f'<path d="M{186+k*176+j*18} {712-k*80-j*8} v-34" stroke="#2e7d32" stroke-width="7" stroke-linecap="round"/>' for k in range(2) for j in range(4))
    # başta: dik yamaçta traktör (şerit/teras kartları üstünü kapatır)
    a = 24; t = math.tan(math.radians(a))
    g += pop(kutu(60, 480, 960, 640, "#eaf4fb") + f'<path d="M70 {640:.0f} L1010 {640+940*t:.0f} V1110 H70 Z" fill="#8a5e3a"/><path d="M70 640 L1010 {640+940*t:.0f}" stroke="#43a047" stroke-width="14"/>'
             + f'<g transform="translate(470 {640+400*t:.0f}) rotate({a}) scale(.40)">{traktor("endise")}</g>' + T(300, 1060, "Eğim arttıkça...", 50, "#fff"), 4, 540, 800)
    g += pop(kutu(60, 480, 470, 640, "#eaf4fb") + sol + '<rect x="70" y="1000" width="450" height="20" fill="#5d3f26"/>' + T(295, 1085, "🌿 Şerit ekim", 50), A.get("serit", 9999), 295, 800)
    bas = "".join(f'<path d="M{570+k*108} {960-k*95} h108 V1010 H{570+k*108} Z" fill="#a9794c"/><path d="M{570+k*108} {960-k*95} h108" stroke="#43a047" stroke-width="16"/><rect x="{570+k*108-7}" y="{960-k*95}" width="14" height="{95 if k else 50}" fill="#78909c"/>' for k in range(4))
    g += pop(kutu(550, 480, 470, 640, "#eaf4fb") + bas + '<rect x="560" y="1000" width="450" height="20" fill="#5d3f26"/>' + T(785, 1085, "🪜 Teras", 52), A.get("teras", 9999), 785, 800)
    g += pop(hap(540, 1200, "İlçe tarım müdürlüğüne danış", KOYU, "#FFD54F", 42), A.get("ilce", 9999), 540, 1200)
    g += U + ss.rozet(3, 4, "#b8860b") + dv.baslik("3. EĞİM ARTTIKÇA", "#8a6100")
    return g, (540, 860, 1.0, 1.02)


def trk_arka():
    """Arkadan traktör; (0,0) iki teker arasının zemini."""
    lt = lambda x: f'<rect x="{x-46}" y="-210" width="92" height="210" rx="30" fill="#2b2b2b"/>' + "".join(f'<path d="M{x-40} {-196+k*30} L{x+40} {-182+k*30}" stroke="#4a4a4a" stroke-width="9"/>' for k in range(7))
    return ('<rect x="-120" y="-120" width="240" height="34" fill="#37474f"/><rect x="-86" y="-290" width="172" height="190" rx="18" fill="#1e88e5" stroke="#0d47a1" stroke-width="7"/>'
            '<path d="M-112 -300 H112 L96 -480 H-96 Z" fill="#b3e5fc" opacity=".85" stroke="#1f1f1f" stroke-width="10"/><rect x="-124" y="-516" width="248" height="42" rx="16" fill="#1e88e5" stroke="#0d47a1" stroke-width="6"/>'
            '<circle cy="-392" r="36" fill="#f0c09a"/><path d="M-40 -400 a40 36 0 0 1 80 0 Z" fill="#757575"/><path d="M-52 -306 q52 -84 104 0 Z" fill="#7b2d3a"/>'
            '<rect x="-72" y="-250" width="24" height="18" fill="#ff5252"/><rect x="48" y="-250" width="24" height="18" fill="#ff5252"/>' + lt(-150) + lt(150))


def s_ykdevril(p):
    A = p.get("_a", {}); a = 27; t = math.tan(math.radians(a)); ox, oy = 560, 930
    g = '<rect width="1080" height="1920" fill="#dbe7ee"/>' + arka._bulut(250, 600, .6) + f'<path d="M-10 {oy-(ox+10)*t:.0f} L1090 {oy+(1090-ox)*t:.0f} V1920 H-10 Z" fill="#7cb342"/><path d="M-10 {oy-(ox+10)*t:.0f} L1090 {oy+(1090-ox)*t:.0f}" stroke="#558b2f" stroke-width="14"/>'
    g += f'<g class="hdev" data-x="{ox}" data-y="{oy}" data-a="{a}" data-t="{A.get("devril", 90)}" transform="translate({ox} {oy}) rotate({a}) scale(.92)">{trk_arka()}</g>'
    g += pop(f'<g transform="translate(200 610) scale(.9)"><path d="M0 -96 L104 84 H-104 Z" fill="#FFD54F" stroke="{KIRMIZI}" stroke-width="14" stroke-linejoin="round"/>' + T(0, 62, "!", 130, KIRMIZI) + '</g>', A.get("devril", 9999), 200, 610)
    g += pop(hap(400, 1080, "Çok dik yerde yan gitme!", KIRMIZI, "#fff", 42), A.get("yan", 9999), 400, 1080)
    g += pop(hap(540, 1200, "Tarla kalır, sen kalmazsın!", KOYU, "#FFD54F", 46), A.get("kalir", 9999), 540, 1200)
    g += U + ss.rozet(4, 4, KIRMIZI) + dv.baslik("4. CANINA DİKKAT", KIRMIZI)
    return g, (540, 860, 1.0, 1.02)


# ------------------------------------------------------------------ kapaklar
def _kz(i, a, b, c):
    return (f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset=".6" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#{i})"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".05"/>' for x, y, r in [(150, 820, 160), (960, 760, 120), (880, 1700, 260)]))


def _tohumlar(cx, cy, n, r1, r2, tohumno=5):
    rnd = random.Random(tohumno); g = ""
    for _ in range(n):
        a = math.radians(rnd.uniform(150, 390)); r = rnd.uniform(r1, r2)
        g += tohum(round(cx + math.cos(a) * r), round(cy + math.sin(a) * r * .55), rnd.uniform(1.4, 2.4), rnd.randint(0, 180))
    return g


def kapak_firfir(p):
    g = _kz("kf53", "#1f0d3a", "#5b2a8c", "#8e4fc4") + _tohumlar(420, 1130, 46, 230, 480)
    g += f'<g transform="translate(700 1200) scale(1.45)">{firfir()}</g>'
    return g + dv.kisi(850, 2000, .97, "kasketli", "bel", "endise", "kisi-dayi")


def kapak_un(p):
    g = _kz("ku53", "#3a120a", "#9c3f1f", "#d98a4e")
    g += '<path d="M-20 1330 Q180 1060 400 940 Q640 1080 820 1330 Q900 1420 1100 1450 V1920 H-20 Z" fill="#e7cfa9"/><path d="M400 940 Q640 1080 820 1330 Q700 1300 560 1200 Q460 1100 400 940 Z" fill="#cdaf84"/>'
    rnd = random.Random(2); g += "".join(f'<circle cx="{rnd.randint(20, 800)}" cy="{rnd.randint(1220, 1420)}" r="{rnd.randint(2, 6)}" fill="#b9966a"/>' for _ in range(150))
    g += "".join(f'<circle cx="{120+k*95}" cy="{900-(k%3)*60}" r="{34+k%3*16}" fill="#f3dfc0" opacity=".45"/>' for k in range(7))
    g += f'<g transform="translate(255 1100) rotate(-10)"><rect x="-150" y="-70" width="300" height="130" rx="22" fill="#fff" stroke="{KIRMIZI}" stroke-width="10"/>' + T(0, 24, "UN MU?", 74, KIRMIZI) + '</g>'
    return g + dv.kisi(850, 2000, .97, "kasketli", "bel", "endise", "kisi-dayi")


def kapak_derin(p):
    g = _kz("kd53", "#04122e", "#0d3a75", "#1f66b0")
    g += toprak(-10, 1010, 1100, 920, "#6b4628", 0) + '<path d="M0 1010 H1080" stroke="#a9794c" stroke-width="16"/>' + pul(330, 1010, 30, 11, 2.5)
    g += cetvel(540, 1010, 40, 11, 96) + f'<g transform="translate(600 900)"><circle r="84" fill="#FFD54F" stroke="#fff" stroke-width="10"/>' + T(0, 46, "?", 132, KIRMIZI) + '</g>'
    return g + dv.kisi(860, 2000, .97, "kasketli", "bel", "endise", "kisi-dayi")


def kapak_yokus(p):
    g = _kz("ky53", "#1c2430", "#4b5d6e", "#8296a5") + bulut(240, 880, 1.6, "#2f3b47") + bulut(780, 850, 1.9, "#37454f")
    g += "".join(f'<path d="M{(k*83)%1080} {900+(k*57)%330} l-12 56" stroke="#90caf9" stroke-width="8" stroke-linecap="round"/>' for k in range(26))
    a = 24; t = math.tan(math.radians(a)); ox, oy = 420, 1290
    g += f'<path d="M-10 {oy-(ox+10)*t:.0f} L1090 {oy+(1090-ox)*t:.0f} V1920 H-10 Z" fill="#7a4f2c"/>' + "".join(f'<path d="M-10 {oy-(ox+10)*t+40+k*56:.0f} L1090 {oy+(1090-ox)*t+40+k*56:.0f}" stroke="#5a3719" stroke-width="13"/><path d="M-10 {oy-(ox+10)*t+58+k*56:.0f} L1090 {oy+(1090-ox)*t+58+k*56:.0f}" stroke="#c58b4a" stroke-width="7" stroke-dasharray="60 34"/>' for k in range(5))
    g += f'<g transform="translate({ox} {oy}) rotate({a}) scale(.62)">{traktor("endise")}<g transform="translate(-235 -120)">{cizim.pulluk(3, 1.0)}</g></g>'
    return g + dv.kisi(870, 2000, .97, "kasketli", "bel", "endise", "kisi-dayi")


dv.KAPAK_GORSEL.update({"firfir": kapak_firfir, "un": kapak_un, "derin": kapak_derin, "yokus": kapak_yokus})
S = {"hacilis": s_hacilis, "hsoru": s_hsoru, "mftohum": s_mftohum, "mfderin": s_mfderin, "mfyer": s_mfyer, "unkaymak": s_unkaymak, "unucar": s_unucar, "unayar": s_unayar, "ungecis": s_ungecis,
     "drbahar": s_drbahar, "drverim": s_drverim, "drmazot": s_drmazot, "drguz": s_drguz, "ykoluk": s_ykoluk, "ykdik": s_ykdik, "ykserit": s_ykserit, "ykdevril": s_ykdevril}
dv.SAHNELER.update(S)
A_ = lambda **k: (lambda p, kt, n: {a: (_n(p, *v) if isinstance(v, tuple) else _n(p, v)) for a, v in k.items()})
dv.ANIM_EK.update({
    "hacilis": lambda p, kt, n: {"kanca": 6},
    "hsoru": lambda p, kt, n: {"ust": 6, "dort": _n(p, p["ka"], 0, 50), "bilen": _n(p, p["kb"], 0, 90)},
    "mftohum": A_(il="il", fazla="fazla", yuz="yüz"),
    "mfderin": A_(ayni="aynı", beraber="hepsi", kimi="kimi", kus="kuş", birornek="bir"),
    "mfyer": A_(yonca="yonca", cayir="çayır", bugday="buğdayda"),
    "unkaymak": A_(yagmur="yağmuru", kabuk="kabuk", filiz="filiz", delemez="delemez"),
    "unucar": A_(toz="ikincisi", ruzgar="rüzgâr", sel="sel", geri="geri"),
    "unayar": A_(hizli="rotor", yavas="traktör", un="un", devri="devri", hizlandir=("ya", 2)),
    "ungecis": A_(gecis="kadar", iyi=("kadar", 1), tav="toprak", ustu="üstü", alti="altı"),
    "drbahar": A_(tav="tavı", enst="araştırma", yeter="on"),
    "drverim": A_(orta="orta", ondort=("on", 0)),
    "drmazot": A_(pahali="pahalı", yakar="traktör", yipranir="alet"),
    "drguz": A_(yirmi="yirmi", degistir="ama", taban=("hep", 0)),
    "ykoluk": A_(oluk="oluk", alip="toprağı"),
    "ykdik": A_(dik="eğime", set="set", yari="toprak"),
    "ykserit": A_(serit="şeritler", teras="teras", ilce="ilçe"),
    "ykdevril": A_(yan="çok", devril=("devrilebilir",), kalir="tarla"),
})
dv.JS_EK += r"""
function hHep(el,t){
  $$('.hgor',el).forEach(g=>g.setAttribute('opacity',Math.max(0,Math.min(1,(t-(+g.dataset.t))/8)).toFixed(2)));
  $$('.ucan',el).forEach(e=>{ const i=+e.dataset.i,r=+e.dataset.r,q=((t*1.1+i*7)%34)/34,a=(i*47%200-10)*Math.PI/180; e.setAttribute('cx',(+e.dataset.x-Math.cos(a)*r*q).toFixed(1)); e.setAttribute('cy',(+e.dataset.y-Math.sin(q*Math.PI)*70+q*70).toFixed(1)); e.setAttribute('opacity',q<0.9?1:0); });
  $$('.htoz',el).forEach(c=>{ const i=+c.dataset.i,q=((t*0.9+i*9)%80)/80; c.setAttribute('cx',(+c.dataset.x+(c.dataset.r>400?1:-1)*q*c.dataset.r+(i%3)*14).toFixed(1)); c.setAttribute('cy',(+c.dataset.y-q*(60+i%4*34)).toFixed(1)); c.setAttribute('opacity',(0.6*(1-q)).toFixed(2)); });
  $$('.hyag',el).forEach(c=>{ const i=+c.dataset.i,q=((t*2.2+i*11)%50)/50,y1=+c.dataset.y1,y2=+c.dataset.y2; c.setAttribute('transform',`translate(${(+c.dataset.x-q*24).toFixed(1)} ${(y1+(y2-y1-30)*q).toFixed(1)})`); c.setAttribute('opacity',q>0.95?0:.9); });
  $$('.hruz',el).forEach(c=>{ const i=+c.dataset.i; c.setAttribute('transform',`translate(${((t*9+i*230)%1500)-280} ${650+i*42})`); });
  $$('.hsel',el).forEach(c=>c.setAttribute('transform',`translate(${(Math.sin(t*0.2+(+c.dataset.i))*8).toFixed(1)} ${((t*2)%56).toFixed(1)})`));
  $$('.hdon',el).forEach(c=>c.setAttribute('transform',`rotate(${(t*(+c.dataset.hz))%360})`));
  $$('.hak',el).forEach(c=>c.setAttribute('stroke-dashoffset',(-t*4.2).toFixed(1)));
  $$('.hset',el).forEach(c=>c.setAttribute('opacity',Math.max(0,Math.min(.9,(t-20-(+c.dataset.i)*5)/14)).toFixed(2)));
  $$('.hfil',el).forEach(c=>c.setAttribute('stroke-dashoffset',(1-ease((t-(+c.dataset.t))/22)).toFixed(3)));
  $$('.hbuh',el).forEach(c=>{ const i=+c.dataset.i,q=((t*1.1+i*17)%70)/70; c.setAttribute('x',c.dataset.x); c.setAttribute('y',(+c.dataset.y-q*230).toFixed(1)); c.setAttribute('opacity',(1-q).toFixed(2)); });
  $$('.hin',el).forEach(c=>{ const q=ease((t-(+c.dataset.t1))/18); c.setAttribute('transform',`translate(${(Math.sin(t*0.5)*3).toFixed(1)} ${(-q*(+c.dataset.d)).toFixed(1)})`); });
  $$('.hdev',el).forEach(c=>{ const q=ease((t-(+c.dataset.t))/16); const a=+c.dataset.a+Math.sin(t*0.25)*1.2+q*16; c.setAttribute('transform',`translate(${+c.dataset.x} ${+c.dataset.y}) rotate(${(+c.dataset.a)}) translate(150 0) rotate(${(a-(+c.dataset.a)).toFixed(2)}) translate(-150 0) scale(.92)`); });
  $$('.karga',el).forEach((c,i)=>{ const q=Math.abs(Math.sin(t*0.35+i))*16; c.setAttribute('transform',`translate(${c.dataset.x} ${c.dataset.y}) rotate(${q}) scale(${c.dataset.s})`); });
  $$('.ffd',el).forEach(c=>c.setAttribute('stroke-dasharray',`${20+18*Math.abs(Math.sin(t*0.9))} 12`));
  clouds(el,t); poplar(el,t);
}
Object.assign(SAHNE,{ hacilis(el,t){ hHep(el,t); sallan(el,t); balon(el,t); }, hsoru:hHep });
['mftohum','mfderin','mfyer','unkaymak','unucar','unayar','ungecis','drbahar','drverim','drmazot','drguz','ykoluk','ykdik','ykserit','ykdevril'].forEach(k=>{ SAHNE[k]=(el,t)=>{ bslk(el,t); hHep(el,t); }; });
"""
