"""Dayı Soruyor #18 — Buğdayda kardeşlenme: "Komşunun buğdayı neden seninkinden gür?" (kullanıcı onayı 11.12.2026).
  krdayi    dayı + iki parsel (KOMŞU gür / SEN seyrek); kanca + balon
  krkomsu   usta: komşu çalmadı; iki fide (gür ✅ / tek sap ❌)
  krne      kardeşlenme: toprak kesitinde tohum → ana sap → kardeşler → başaklar
  krdort    dört sebep kartı (derinlik, tohum miktarı, fosfor, azot zamanı)
  krderin   1. EKİM DERİNLİĞİ: kesit, cetvel 4-6 cm, aynı derinlik; mibzer vs serpme + 4 avantaj
  krtohum   2. TOHUM MİKTARI: uygun sıklık (kardeşli) vs çok sık (tek saplı)
  krmiktar  fazla tohum kardeşlenmeyi azaltabilir, verimi düşürebilir; dekara 20-25 kg; çeşide/zamana göre değişir
  krkaydet  skaydet + "buğday eken komşuna gönder"
  krfosfor  3. FOSFOR: tohum + gübre borusu, gübre tohum yatağına ekimle
  krazot    4. AZOTU BÖL: ekim → kardeşlenme → sapa kalkma zaman çizgisi; kritik dönemden önce; toprak analizi
Kapak: kapak_kardes (toprak kahvesi zemin, iki fide yan yana: KOMŞU gür / SEN tek sap, büyük Hasan Dayı).
Kaynaklar: il tarım müdürlükleri buğday yetiştiriciliği broşürleri — Bolu (ekim derinliği 4-6 cm; dekara 20-25 kg, tohumluğu artırmak
kardeşlenmeyi azaltabilir, verimi düşürebilir; mibzerle ekim derinlik, toprakla temas, çimlenme, kardeşlenme yönünden avantajlı),
Adana (4-6 cm), Gaziantep ve Şanlıurfa (fosforun tamamı ekimle tohum yatağına; azot bölünerek: ekim, kardeşlenme, sapa kalkma),
Toros (üst gübre kritik dönemlerden — kardeşlenme sonu/sapa kalkma — önce), NKÜ Tarım Bil. Derg. (kardeşlenme fazla → birim alanda başak sayısı artar).
Sahne içeriği y <= 1270.
"""
import dayi_video as dv
import dayi
import arka
import soguk_sahneler as ss
from toprak_sahneler import pop, hap, zemin_krem, _kt

U = "<!--UST-->"
YESIL, KIRMIZI, KOYU, ALTIN = "#2F5737", "#c62828", "#14281A", "#E2B654"
YAPRAK, YAPRAK2 = "#6aa84f", "#4e8a3a"


# ------------------------------------------------------------------ çizimler
def yaprak(dx, L, w, renk=YAPRAK):
    """Tabanı (0,0) olan ince buğday yaprağı; ucu (dx,-L)."""
    return (f'<path d="M-{w/2:.1f} 0 Q{dx*0.25-w:.1f} {-L*0.55:.1f} {dx:.1f} {-L:.1f} Q{dx*0.25+w:.1f} {-L*0.55:.1f} {w/2:.1f} 0 Z" '
            f'fill="{renk}" stroke="#3d6e2c" stroke-width="2"/>')


def sap(aci=0, L=200, basak=False):
    """Tek sap (ana sap ya da kardeş): 3 yapraklı demet, (0,0) taç; aci derece."""
    g = f'<g transform="rotate({aci})">'
    g += f'<path d="M0 0 Q3 {-L*0.45:.0f} 0 {-L*0.8:.0f}" stroke="{YAPRAK2}" stroke-width="7" fill="none" stroke-linecap="round"/>'
    g += yaprak(-L * 0.42, L * 0.92, 18, YAPRAK2) + yaprak(L * 0.38, L * 0.85, 18) + yaprak(L * 0.06, L * 1.05, 16)
    if basak:
        g += basak_ciz(0, -L * 0.8, 0.55)
    return g + '</g>'


def basak_ciz(x, y, s=1.0):
    g = f'<g transform="translate({x:.0f} {y:.0f}) scale({s})">'
    for k in range(6):
        yy = -k * 24
        g += (f'<ellipse cx="-10" cy="{yy}" rx="10" ry="16" fill="#e0b84a" transform="rotate(-25 -10 {yy})"/>'
              f'<ellipse cx="10" cy="{yy}" rx="10" ry="16" fill="#d4a93c" transform="rotate(25 10 {yy})"/>')
    return g + '<path d="M0 -130 V-150" stroke="#c9a33a" stroke-width="3"/></g>'


def tohum(x, y, s=1.0, aci=-20):
    return (f'<g transform="translate({x:.0f} {y:.0f}) rotate({aci}) scale({s})"><ellipse cx="0" cy="0" rx="17" ry="10" fill="#d9a441" stroke="#8a6420" stroke-width="3"/>'
            '<path d="M-12 0 H12" stroke="#8a6420" stroke-width="2"/></g>')


def kok(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})" stroke="#e8dcc0" stroke-width="4" fill="none" stroke-linecap="round" opacity=".9">'
            '<path d="M0 0 q-30 40 -60 70"/><path d="M0 0 q-6 50 -14 96"/><path d="M0 0 q20 44 50 76"/><path d="M0 0 q34 20 66 30"/>'
            '<path d="M0 0 q-40 14 -74 18"/></g>')


KARDES_ACI = [-34, 30, -62, 58]


def fide(x, y, s=1.0, kardes=0, basak=False, L=200):
    """Toprak yüzeyi (x,y)'de taç; ana sap + kardeş sayısı kadar yan sap."""
    g = f'<g transform="translate({x} {y}) scale({s})">'
    for k in range(kardes):
        g += sap(KARDES_ACI[k], L * (0.86 - 0.06 * k), basak)
    g += sap(0, L, basak)
    return g + '<ellipse cx="0" cy="2" rx="16" ry="7" fill="#3d6e2c"/></g>'


def parsel(x, y, w, h, gur=True, etiket=""):
    g = (f'<g><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="#8d6e4a" stroke="#5d4630" stroke-width="5" filter="url(#golge)"/>'
         + "".join(f'<path d="M{x+16} {y+h*(k+1)/4:.0f} H{x+w-16}" stroke="#6f5538" stroke-width="5"/>' for k in range(3)))
    for r in range(3):
        yy = y + h * (r + 1) / 4 - 4
        n = 7 if gur else 7
        for c in range(n):
            xx = x + 40 + c * (w - 80) / (n - 1)
            if gur:
                g += fide(xx, yy, .26, 3)
            elif (r * 3 + c) % 3 == 0:
                g += fide(xx, yy, .3, 0)
    if etiket:
        g += hap(x + w / 2, y - 30, etiket, YESIL if gur else KIRMIZI, "#fff", 30)
    return g + '</g>'


def cuval_tohum(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            '<path d="M-90 0 Q-104 -140 -70 -230 Q-40 -250 0 -246 Q40 -250 70 -230 Q104 -140 90 0 Z" fill="#f2ead6" stroke="#9c8a62" stroke-width="5"/>'
            '<path d="M-56 -232 Q0 -268 56 -232 L40 -262 Q0 -280 -40 -262 Z" fill="#e2d6b5" stroke="#9c8a62" stroke-width="4"/>'
            '<path d="M-44 -246 Q0 -232 44 -246" stroke="#7a5f3a" stroke-width="7" fill="none"/>'
            '<rect x="-70" y="-170" width="140" height="64" rx="8" fill="#2F5737"/><text x="0" y="-126" text-anchor="middle" font-size="30" font-weight="900" fill="#E2B654">TOHUM</text>'
            '<text x="0" y="-60" text-anchor="middle" font-size="44">🌾</text></g>')


def kesit_panel(x0, y0, w, h, yer, gok=True):
    """Toprak kesiti paneli; yer = toprak yüzeyi y."""
    g = (f'<defs><clipPath id="kp{x0}{y0}"><rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="30"/></clipPath></defs>'
         f'<g clip-path="url(#kp{x0}{y0})">'
         + (f'<rect x="{x0}" y="{y0}" width="{w}" height="{yer-y0}" fill="#cfe8f7"/>' if gok else '')
         + f'<rect x="{x0}" y="{yer}" width="{w}" height="{y0+h-yer}" fill="#7a5233"/>' + dv.doku(x0, yer, w, y0 + h - yer, .7)
         + "".join(f'<circle cx="{x0+(k*67)%w}" cy="{yer+20+(k*41)%(y0+h-yer-30)}" r="{4+k%4*3}" fill="#5c3c22"/>' for k in range(30))
         + f'<path d="M{x0} {yer} H{x0+w}" stroke="#4a301c" stroke-width="8"/></g>'
         f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="30" fill="none" stroke="#5d4630" stroke-width="6"/>')
    return g


def _nci(p, kok, k, vars):
    """k. (0'dan) eşleşen kelimenin karesi (dv.anim'deki kt ilkini verir)."""
    import re
    n = 0
    for w, t in zip(p.get("metin", "").split(), p.get("kelime_t", [])):
        if re.sub(r"[^\wçğıöşü]", "", w.lower()).startswith(kok):
            if n == k:
                return int(round(t * dv.FPS))
            n += 1
    return vars


# ------------------------------------------------------------------ sahneler
def s_krdayi(p):
    A = p.get("_a", {})
    g = arka.manzara()
    g += '<g class="krpar" data-x="0" data-y="0">'
    g += parsel(580, 700, 440, 230, True, "🏡 KOMŞU")
    g += parsel(580, 1030, 440, 230, False, "👴 SEN")
    g += '</g>'
    g += dv.kisi(260, 2050, 1.42, "kasketli", "bel", "endise", "kisi-dayi")
    g += U
    if p.get("kanca"):
        g += pop(hap(540, 196, p["kanca"], KIRMIZI, "#fff", 34), A.get("kanca", 6), 540, 196)
    g += '<g class="balon" data-x="540" data-y="420">' + dayi.balon(70, 250, 940, 300, p.get("balon", ["?"]), 300, 640, 52) + '</g>'
    return g, (400, 900, 1.0, 1.08)


def s_krkomsu(p):
    A = p.get("_a", {})
    g = arka.manzara()
    g += '<path d="M150 1010 Q540 940 930 1010 L930 1060 L150 1060 Z" fill="#8d6e4a"/>'
    g += pop(fide(360, 1000, 1.05, 4), A.get("gur", 4), 360, 850)
    g += pop(fide(720, 1000, 1.05, 0), A.get("tek", 8), 720, 850)
    g += pop(hap(360, 520, "🏡 KOMŞU", YESIL, "#fff", 36), A.get("gur", 4), 360, 520)
    g += pop(hap(720, 520, "👴 SEN", KIRMIZI, "#fff", 36), A.get("tek", 8), 720, 520)
    g += dv.kisi(150, 1960, .92, "kasketli", "bel", "endise", "kisi-dayi")
    g += dv.kisi(915, 1980, .98, "genc", "isaret", "mutlu", "kisi-usta")
    g += U
    g += pop(hap(360, 625, "✅ Kardeş vermiş", YESIL, "#fff", 32), A.get("vermis", 9999), 360, 625)
    g += pop(hap(720, 625, "❌ Vermemiş", KIRMIZI, "#fff", 32), A.get("vermemis", 9999), 720, 625)
    g += pop(hap(540, 410, "🕵️ Hırsız yok!", KOYU, "#FFD54F", 36), A.get("calmadi", 9999), 540, 410)
    return g, (540, 900, 1.0, 1.05)


def s_krne(p):
    A = p.get("_a", {})
    g = zemin_krem()
    X, Y = 540, 1000
    g += kesit_panel(80, 400, 920, 860, Y)
    g += tohum(X, Y + 120, 1.6) + f'<path d="M{X} {Y+110} Q{X+6} {Y+60} {X} {Y}" stroke="#e8dcc0" stroke-width="5" fill="none"/>' + kok(X, Y + 120, 1.3)
    s, L = 1.45, 230
    g += pop(f'<g transform="translate({X} {Y}) scale({s})">{sap(0, L)}</g>', A.get("sap", 9999), X, Y - 160)
    for k in range(3):
        g += pop(f'<g transform="translate({X} {Y}) scale({s})">{sap(KARDES_ACI[k], L * (0.86 - 0.06 * k))}</g>', A.get("kardes", 9999) + k * 7, X, Y - 120)
    g += f'<ellipse cx="{X}" cy="{Y+2}" rx="22" ry="9" fill="#3d6e2c"/>'
    g += pop(hap(X, 470, "1 tohum → birkaç sap = KARDEŞLENME", YESIL, "#fff", 36), A.get("kardeslenme", 9999), X, 470)
    for k, aci in enumerate([0] + KARDES_ACI[:3]):
        import math
        Lk = (L if k == 0 else L * (0.86 - 0.06 * (k - 1))) * s * 0.8
        bx = X + math.sin(math.radians(aci)) * Lk
        by = Y - math.cos(math.radians(aci)) * Lk
        g += pop(f'<g transform="rotate({aci} {bx:.0f} {by:.0f})">{basak_ciz(bx, by, .8)}</g>', A.get("basak", 9999) + k * 4, bx, by)
    g += pop(hap(X, 1210, "🌾 Kardeş çok → başak çok", ALTIN, KOYU, 40), A.get("artar", 9999), X, 1210)
    g += U + dv.baslik("KARDEŞLENME NEDİR?", YESIL)
    return g, (540, 860, 1.0, 1.02)


DORT = [("📏", "Ekim derinliği"), ("⚖️", "Tohum miktarı"), ("🧪", "Fosfor"), ("⏰", "Azot zamanı")]


def s_krdort(p):
    A = p.get("_a", {})
    g = zemin_krem()
    for i, (e, ad) in enumerate(DORT):
        x, y = (80 if i % 2 == 0 else 560), (610 if i < 2 else 850)
        son = i == 3
        g += pop(f'<g><rect x="{x}" y="{y}" width="440" height="200" rx="34" fill="{"#fff8e1" if son else "#fff"}" stroke="{KIRMIZI if son else YESIL}" stroke-width="{8 if son else 6}" filter="url(#golge)"/>'
                 f'<circle cx="{x+56}" cy="{y+50}" r="34" fill="{KIRMIZI if son else YESIL}"/><text x="{x+56}" y="{y+64}" text-anchor="middle" font-size="40" font-weight="900" fill="#fff">{i+1}</text>'
                 f'<text x="{x+220}" y="{y+110}" text-anchor="middle" font-size="78">{e}</text>'
                 f'<text x="{x+220}" y="{y+174}" text-anchor="middle" font-size="40" font-weight="900" fill="#14281A">{ad}</text></g>',
                 A.get("dort", 6) + i * 6, x + 220, y + 100)
    g += pop(hap(540, 1170, "⚠️ Dördüncüsünde çoğu kişi geç kalıyor", KIRMIZI, "#fff", 36), A.get("gec", 9999), 540, 1170)
    g += U + dv.baslik("4 SEBEP", YESIL) + dv.pip(925, 440, 100)
    return g, (540, 860, 1.0, 1.02)


def s_krderin(p):
    A = p.get("_a", {})
    g = zemin_krem()
    Y, CM = 600, 40
    g += kesit_panel(70, 500, 940, 470, Y)
    # 4-6 cm bandı
    g += pop(f'<g><rect x="190" y="{Y+4*CM}" width="800" height="{2*CM}" fill="#9be07a" opacity=".35"/>'
             f'<path d="M190 {Y+4*CM} H990 M190 {Y+6*CM} H990" stroke="#c5f0a8" stroke-width="4" stroke-dasharray="16 10"/></g>', A.get("dort", 9999), 590, Y + 5 * CM)
    # cetvel
    g += f'<g><rect x="96" y="{Y}" width="70" height="{7*CM}" rx="8" fill="#ffe082" stroke="#8a6420" stroke-width="4"/>'
    for c in range(8):
        g += f'<path d="M96 {Y+c*CM} h{34 if c % 2 == 0 else 22}" stroke="#5d4630" stroke-width="4"/>'
        if c in (0, 4, 6):
            g += f'<text x="150" y="{Y+c*CM+12}" text-anchor="middle" font-size="26" font-weight="900" fill="#14281A">{c}</text>'
    g += '</g>'
    # düzgün sıra (mibzer)
    g += pop("".join(tohum(250 + k * 100, Y + 5 * CM, 1.2) for k in range(8)), A.get("tohum", 9999), 600, Y + 5 * CM)
    g += pop(hap(340, Y + 2 * CM - 4, "📏 4-6 cm", KOYU, "#FFD54F", 34), A.get("santim", 9999), 340, Y + 2 * CM)
    g += pop(hap(370, Y + 8 * CM - 6, "↔️ Hep aynı derinlik", YESIL, "#fff", 30), A.get("ayni", 9999), 370, Y + 8 * CM)
    # serpme: sağ yarıyı örten opak katman + dağınık tohumlar
    serp = [(620, Y - 8, 0), (690, Y + 1.5 * CM, 30), (760, Y + 8.5 * CM, -10), (840, Y + 0.5 * CM, 60), (900, Y + 7.5 * CM, 10), (960, Y - 6, -40)]
    g += pop(f'<g><rect x="570" y="{Y+4}" width="432" height="362" fill="#7a5233"/>' + dv.doku(570, Y + 4, 432, 362, .7)
             + "".join(tohum(x, y, 1.2, a) for x, y, a in serp)
             + f'<path d="M570 {Y-96} V{Y+366}" stroke="#fff" stroke-width="6" stroke-dasharray="14 10"/></g>', A.get("serpme", 9999), 790, Y + 180)
    g += pop(hap(330, Y - 52, "🚜 MİBZER", YESIL, "#fff", 32), A.get("mibzer", 9999), 330, Y - 52)
    g += pop(hap(790, Y - 52, "✋ SERPME", "#8a6420", "#fff", 32), A.get("serpme", 9999), 790, Y - 52)
    avan = [("✅ Derinlik", "derinlik"), ("✅ Toprakla temas", "temas"), ("✅ Çimlenme", "cimlenme"), ("✅ Kardeşlenme", "kardes")]
    for i, (t, k) in enumerate(avan):
        x, y = (300 if i % 2 == 0 else 780), (1070 if i < 2 else 1190)
        g += pop(hap(x, y, t, YESIL, "#fff", 36, 420), A.get(k, 9999), x, y)
    g += U + ss.rozet(1, 4, KIRMIZI) + dv.baslik("1. EKİM DERİNLİĞİ", YESIL)
    return g, (540, 860, 1.0, 1.02)


def s_krtohum(p):
    A = p.get("_a", {})
    g = zemin_krem()
    for j, (x0, ad, renk) in enumerate([(80, "✅ UYGUN SIKLIK", YESIL), (560, "❌ ÇOK SIK", KIRMIZI)]):
        g += kesit_panel(x0, 580, 440, 440, 930)
        g += hap(x0 + 220, 530, ad, renk, "#fff", 34)
        if j == 0:
            g += "".join(fide(x0 + 90 + k * 130, 930, .62, 3) for k in range(3))
        else:
            g += "".join(fide(x0 + 50 + k * 42, 930, .56, 0) for k in range(9))
    g += pop(hap(320, 1085, "Az bitki, çok kardeş", YESIL, "#fff", 32), A.get("cok", 9999), 320, 1085)
    g += pop(hap(800, 1085, "Çok bitki, kardeş yok", KIRMIZI, "#fff", 32), A.get("cok", 9999) + 8, 800, 1085)
    g += pop(hap(540, 1205, "❌ Çok tohum ≠ çok buğday", KOYU, "#FFD54F", 44), A.get("degil", 9999), 540, 1205)
    g += U + ss.rozet(2, 4, KIRMIZI) + dv.baslik("2. TOHUM MİKTARI", YESIL)
    return g, (540, 860, 1.0, 1.02)


def s_krmiktar(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += pop(hap(540, 540, "⚠️ Fazla tohum kardeşlenmeyi azaltabilir", KIRMIZI, "#fff", 34), A.get("azalt", 9999), 540, 540)
    g += pop(hap(540, 650, "📉 Verimi bile düşürebilir", KIRMIZI, "#fff", 34), A.get("verim", 9999), 540, 650)
    g += f'<g class="krcuval" data-x="270" data-y="1060">{cuval_tohum(270, 1060, 1.25)}</g>'
    g += pop('<g><rect x="480" y="760" width="520" height="300" rx="40" fill="#fff" stroke="#2F5737" stroke-width="8" filter="url(#golge)"/>'
             '<text x="740" y="840" text-anchor="middle" font-size="40" font-weight="900" fill="#6d5c3c">Genelde dekara</text>'
             '<text x="740" y="960" text-anchor="middle" font-size="110" font-weight="900" fill="#2F5737">20-25 kg</text>'
             '<text x="740" y="1025" text-anchor="middle" font-size="34" font-weight="800" fill="#6d5c3c">tohum önerilir</text></g>', A.get("yirmi", 9999), 740, 910)
    g += pop(hap(540, 1180, "ℹ️ Çeşide ve ekim zamanına göre değişir", KOYU, "#fff", 34), A.get("cesit", 9999), 540, 1180)
    g += U + ss.rozet(2, 4, KIRMIZI) + dv.baslik("NE KADAR TOHUM?", YESIL)
    return g, (540, 860, 1.0, 1.02)


def s_krkaydet(p):
    g, kam = ss.s_skaydet(p)
    A = p.get("_a", {})
    g += pop(hap(450, 470, "📤 Buğday eken komşuna gönder!", "#1565c0", "#fff", 34), A.get("gonder", 9999), 450, 470)
    return g, kam


def s_krfosfor(p):
    A = p.get("_a", {})
    g = zemin_krem()
    Y = 800
    g += kesit_panel(70, 500, 940, 560, Y)
    # ekici ayak + iki boru (tohum, gübre)
    g += ('<g><rect x="330" y="520" width="420" height="70" rx="16" fill="#455a64"/><text x="540" y="568" text-anchor="middle" font-size="34" font-weight="900" fill="#fff">MİBZER</text>'
          f'<path d="M440 590 V{Y+70}" stroke="#ff8f00" stroke-width="30" stroke-linecap="round"/><path d="M640 590 V{Y+110}" stroke="#1565c0" stroke-width="30" stroke-linecap="round"/>'
          '<text x="440" y="660" text-anchor="middle" font-size="40">🌾</text><text x="640" y="660" text-anchor="middle" font-size="40">🧪</text></g>')
    g += pop(hap(270, 640, "Tohum", "#ff8f00", "#fff", 30), A.get("fosfor", 9999), 270, 640)
    g += pop(hap(815, 640, "Gübre", "#1565c0", "#fff", 30), A.get("fosfor", 9999), 815, 640)
    g += "".join(tohum(400 + k * 40, Y + 90 + (k % 2) * 6, 1.1) for k in range(3))
    gran = "".join(f'<circle cx="{600 + (k*29)%90}" cy="{Y+120+(k*17)%40}" r="9" fill="#e3f2fd" stroke="#1565c0" stroke-width="3"/>' for k in range(12))
    g += pop(f'<g>{gran}</g>', A.get("tamami", 9999), 640, Y + 140)
    g += pop(hap(540, 1130, "🧪 Fosforun TAMAMI ekimle", YESIL, "#fff", 40), A.get("tamami", 9999), 540, 1130)
    g += pop(hap(540, 1235, "🌱 Tohum yatağına verilir", KOYU, "#FFD54F", 36), A.get("yatak", 9999), 540, 1235)
    g += U + ss.rozet(3, 4, "#b8860b") + dv.baslik("3. FOSFOR", YESIL)
    return g, (540, 860, 1.0, 1.02)


def sapa_kalkan(x, y, s=1.0):
    g = f'<g transform="translate({x} {y}) scale({s})">'
    g += f'<path d="M0 0 V-330" stroke="{YAPRAK2}" stroke-width="10" stroke-linecap="round"/>'
    for k, yy in enumerate([-90, -180, -265]):
        g += f'<ellipse cx="0" cy="{yy}" rx="9" ry="6" fill="#3d6e2c"/>'
        g += f'<g transform="translate(0 {yy})">{yaprak(-90 if k % 2 == 0 else 90, 120, 16, YAPRAK2 if k % 2 else YAPRAK)}</g>'
    g += f'<g transform="translate(0 -330)">{yaprak(10, 70, 14)}</g>'
    return g + '</g>'


def s_krazot(p):
    A = p.get("_a", {})
    g = zemin_krem()
    YER = 920
    g += f'<rect x="70" y="{YER}" width="940" height="60" rx="20" fill="#8d6e4a"/>'
    g += f'<path d="M110 {YER+120} H950" stroke="#2F5737" stroke-width="10" stroke-linecap="round"/><path d="M975 {YER+120} l-34 -20 v40 Z" fill="#2F5737"/>'
    asama = [(200, "EKİM", "ekim"), (540, "KARDEŞLENME", "kardes"), (880, "SAPA KALKMA", "sapa")]
    g += tohum(200, YER + 12, 1.4) + f'<path d="M200 {YER+4} q4 -40 0 -80" stroke="{YAPRAK}" stroke-width="8" fill="none" stroke-linecap="round"/>'
    g += fide(540, YER, .95, 3)
    g += sapa_kalkan(880, YER, .74)
    for x, ad, k in asama:
        g += f'<circle cx="{x}" cy="{YER+120}" r="16" fill="#2F5737"/><text x="{x}" y="{YER+170}" text-anchor="middle" font-size="32" font-weight="900" fill="#14281A">{ad}</text>'
        g += pop(f'<g><rect x="{x-80}" y="540" width="160" height="96" rx="24" fill="#1565c0" stroke="#fff" stroke-width="6" filter="url(#golge)"/>'
                 f'<text x="{x}" y="602" text-anchor="middle" font-size="40" font-weight="900" fill="#fff">🧪 N</text></g>', A.get(k, 9999), x, 588)
    g += pop(hap(600, 470, "✂️ Azotu böl!", KIRMIZI, "#fff", 40), A.get("bol", 9999), 600, 470)
    g += pop(hap(540, 1160, "⏰ Kritik dönemden ÖNCE ver", KOYU, "#FFD54F", 36), A.get("kritik", 9999), 540, 1160)
    g += U + ss.rozet(4, 4, "#b8860b") + dv.baslik("4. AZOT ZAMANI", YESIL)
    # toprak analizi notu üst bant (rozetin sağında)
    g += pop(hap(540, 1240, "🧪 Miktar: toprak analizine göre", YESIL, "#fff", 32), A.get("analiz", 9999), 540, 1240)
    return g, (540, 860, 1.0, 1.02)


def kapak_kardes(p):
    """Konuya özel kapak: toprak kahvesi zemin; KOMŞU gür fide / SEN tek saplı fide; büyük dertli Hasan Dayı."""
    g = ('<defs><linearGradient id="kk_z" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1f1608"/><stop offset="1" stop-color="#6b4a1c"/></linearGradient></defs>'
         '<rect width="1080" height="1920" fill="url(#kk_z)"/>'
         + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" opacity=".05"/>' for x, y, r in [(160, 760, 150), (960, 720, 110), (880, 1700, 260)]))
    g += '<path d="M0 1240 Q540 1200 1080 1240 V1320 H0 Z" fill="#7a5233"/><path d="M0 1240 Q540 1200 1080 1240" stroke="#4a301c" stroke-width="8" fill="none"/>'
    g += fide(280, 1236, 2.3, 4, True)
    g += fide(640, 1226, 1.4, 0)
    g += hap(270, 1290, "🏡 KOMŞU", YESIL, "#fff", 40) + hap(640, 1290, "👴 SEN", KIRMIZI, "#fff", 40)
    g += dv.kisi(850, 2000, .95, "kasketli", "bel", "endise", "kisi-dayi")
    return g


dv.KAPAK_GORSEL["kardes"] = kapak_kardes

dv.SAHNELER.update({"krdayi": s_krdayi, "krkomsu": s_krkomsu, "krne": s_krne, "krdort": s_krdort, "krderin": s_krderin,
                    "krtohum": s_krtohum, "krmiktar": s_krmiktar, "krkaydet": s_krkaydet, "krfosfor": s_krfosfor, "krazot": s_krazot})
dv.ANIM_EK.update({
    "krdayi": lambda p, kt, n: {"kanca": 6},
    "krkomsu": lambda p, kt, n: {"gur": 4, "tek": 10, "calmadi": _kt(kt, "çalmadı", 20) - 3, "vermis": _kt(kt, "vermiş", 60) - 3,
                                 "vermemis": _kt(kt, "vermemiş", 90) - 3},
    "krne": lambda p, kt, n: {"sap": _kt(kt, "tohumdan", 20) - 3, "kardes": _kt(kt, "birkaç", 40) - 3,
                              "kardeslenme": _kt(kt, "kardeşlenme", 80) - 3, "basak": _kt(kt, "başak", 140) - 3, "artar": _kt(kt, "artar", 160) - 3},
    "krdort": lambda p, kt, n: {"dort": _kt(kt, "dört", 4) - 2, "gec": _kt(kt, "dördüncüsünde", 50) - 3},
    "krderin": lambda p, kt, n: {"tohum": _kt(kt, "tohum", 30) - 3, "dort": _kt(kt, "dört", 50) - 3, "santim": _kt(kt, "santim", 70) - 3,
                                 "ayni": _kt(kt, "aynı", 100) - 3, "mibzer": _kt(kt, "mibzerle", 130) - 3, "derinlik": _nci(p, "derinliği", 1, 150) - 3,
                                 "temas": _kt(kt, "toprakla", 170) - 3, "cimlenme": _kt(kt, "çimlenme", 190) - 3,
                                 "kardes": _kt(kt, "kardeşlenme", 210) - 3, "serpme": _kt(kt, "serpmeden", 230) - 3},
    "krtohum": lambda p, kt, n: {"cok": _kt(kt, "çok", 30) - 3, "degil": _kt(kt, "değil", 70) - 3},
    "krmiktar": lambda p, kt, n: {"azalt": _kt(kt, "azaltabilir", 40) - 6, "verim": _kt(kt, "verimi", 70) - 3,
                                  "yirmi": _kt(kt, "dekara", 110) - 3, "cesit": _kt(kt, "çeşide", 160) - 3},
    "krkaydet": lambda p, kt, n: {"kaydet": _kt(kt, "kaydet", 8) - 2, "gonder": _kt(kt, "gönder", 80) - 3},
    "krfosfor": lambda p, kt, n: {"fosfor": _kt(kt, "fosforlu", 30) - 3, "tamami": _kt(kt, "tamamı", 50) - 3, "yatak": _kt(kt, "yatağına", 80) - 3},
    "krazot": lambda p, kt, n: {"bol": _kt(kt, "böl", 40) - 3, "ekim": _kt(kt, "ekimde", 60) - 3, "kardes": _kt(kt, "kardeşlenmede", 80) - 3,
                                "sapa": _kt(kt, "sapa", 100) - 3, "kritik": _kt(kt, "kritik", 140) - 3, "analiz": _kt(kt, "toprak", 170) - 3},
})
dv.JS_EK += r"""
Object.assign(SAHNE,{
 krdayi(el,t){ clouds(el,t); sallan(el,t); balon(el,t); poplar(el,t); },
 krkomsu(el,t){ clouds(el,t); poplar(el,t); },
 krne(el,t){ bslk(el,t); poplar(el,t); },
 krdort(el,t){ pipf(el,t); bslk(el,t); poplar(el,t); },
 krderin(el,t){ bslk(el,t); poplar(el,t); },
 krtohum(el,t){ bslk(el,t); poplar(el,t); },
 krmiktar(el,t){ bslk(el,t); poplar(el,t); const k=$('.krcuval',el); if(k){ k.setAttribute('transform',`rotate(${(Math.sin(t*0.08)*2).toFixed(2)} 270 1060)`);} },
 krkaydet(el,t){ SAHNE.skaydet(el,t); },
 krfosfor(el,t){ bslk(el,t); poplar(el,t); },
 krazot(el,t){ bslk(el,t); poplar(el,t); },
});
"""
