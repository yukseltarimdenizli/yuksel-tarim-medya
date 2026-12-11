"""Dayı Soruyor #21 — Islak tarla: "Yağmurdan sonraki bu hata yıllarca peşini bırakmaz" (kullanıcı onayı 11.12.2026).
  ikdayi    dayı + yağmur sonrası ıslak tarla (bulut, su birikintisi); kanca + balon
  iksoru    usta: traktör çeker, toprak çekmez; 4 konu ikonu (4.'sü gizli ❓)
  ikezilir  1. ISLAK TOPRAK EZİLİR: tavında / ıslak toprak kesiti, teker gömülür, gözenekler ezilir; tavında işle, ıslakken işleme
  ikyillar  2. ZARARI YILLARCA SÜRER: verim kaybı çubukları (1. yıl %15, 10. yıl %3); su süzülmez, kök havasız, ekin sararır
  ikavuc    3. AVUÇ TESTİ: ~20 cm derinden al, sık; top olup dağılıyorsa tavında (çık), lastik top gibi / yapışıyorsa ıslak (bekle)
  ikkaydet  skaydet + "tarlası olan komşuna gönder"
  ikmecbur  4. MECBUR GİRERSEN: yükü hafiflet, gereksiz tur atma, aynı izden git; sıkışan katmanı tav gelince çizelle parçala
Kapak: kapak_islak (arduvaz mavisi zemin, yağmur bulutu, derin teker izli su dolu tarla, büyük dertli Hasan Dayı). Kapakta cevap YOK.
Kaynaklar: Univ. of Minnesota Extension (ıslak toprak sıkışmaya özellikle yatkın; makine gözenekleri azaltır), Ankara Üni. toprak işleme ders notu
(toprak kesinlikle tavındayken işlenmeli, ıslakken işlenmemeli; sıkışmayı azaltma: makine ağırlığı, lastik basıncı, uygun nem; sıkışan katman sürülerek
parçalanır), Penn State Extension (ıslak toprakta ≥10 t dingil yükü: 1. yıl ort. %15, 10 yıl sonra %3 verim kaybı; drenaj bozulur, toprak havasız,
azot kaybı, ekin sararır), Wisconsin Extension (kontrollü trafik: aynı izler), Alata Bahçe Kült. Araş. Ens. broşürü (5-25 cm'den avuç toprak, sık;
top olup atınca dağılırsa tav iyi, lastik top gibi dağılmazsa tav değil), Missouri Univ. (top olup ele yapışıyorsa çok ıslak, ufalanıyorsa hazır).
Sahne içeriği y <= 1270.
"""
import math
import dayi_video as dv
import dayi
import arka
import cizim
import soguk_sahneler as ss
from toprak_sahneler import pop, hap, zemin_krem, _kt, kart
from kardes_sahneler import _nci

U = "<!--UST-->"
YESIL, KIRMIZI, KOYU, ALTIN, MAVI = "#2F5737", "#c62828", "#14281A", "#E2B654", "#1565c0"
TOPRAK, ISLAK, SIKI = "#8d6e4a", "#4e3522", "#6b5a4a"


def _rnd(i, a=1.0):
    return (math.sin(i * 12.9898) * 43758.5453) % 1 * a


# ------------------------------------------------------------------ çizimler
def bulut(cx, cy, s=1.0, renk="#78909c"):
    return (f'<g transform="translate({cx} {cy}) scale({s})"><circle cx="-90" cy="10" r="60" fill="{renk}"/><circle cx="-20" cy="-30" r="80" fill="{renk}"/>'
            f'<circle cx="70" cy="0" r="66" fill="{renk}"/><rect x="-150" y="0" width="290" height="66" rx="33" fill="{renk}"/></g>')


def damlalar(x1, x2, y, n=14, cls="dml"):
    """Yağmur damlaları (JS düşürür)."""
    return "".join(f'<path class="{cls}" data-x="{x1 + _rnd(i+3)*(x2-x1):.0f}" data-y="{y}" data-i="{i}" d="M0 0 l-6 26" stroke="#90caf9" stroke-width="6" stroke-linecap="round" opacity="0"/>' for i in range(n))


def birikinti(cx, cy, rx, ry):
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#5c7f99" opacity=".85"/>'
            f'<ellipse cx="{cx-rx*.25}" cy="{cy-ry*.25}" rx="{rx*.45}" ry="{ry*.25}" fill="#fff" opacity=".25"/>')


def gozenek(x0, y0, w, h, ezik=False, n=34, renk="#d7b98a"):
    """Toprak içinde gözenekler: yuvarlak (tavında) ya da yassı (ezik)."""
    g = ""
    for i in range(n):
        x = x0 + 20 + _rnd(i + 21) * (w - 40)
        y = y0 + 20 + _rnd(i + 37) * (h - 40)
        r = 7 + _rnd(i + 5) * 8
        if ezik:
            g += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r*1.4:.0f}" ry="{max(2, r*.25):.0f}" fill="{renk}" opacity=".55"/>'
        else:
            g += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="{renk}" opacity=".8"/>'
    return g


def lastik_yan(cx, cy, r):
    """Yandan sade traktör lastiği (dönmeyen)."""
    g = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#1c1c1c"/>'
    for k in range(16):
        a = k * 360 / 16
        g += f'<rect x="{cx-r*.12:.0f}" y="{cy-r-6:.0f}" width="{r*.24:.0f}" height="{r*.22:.0f}" fill="#3a3a3a" transform="rotate({a} {cx} {cy})"/>'
    g += f'<circle cx="{cx}" cy="{cy}" r="{r*.55}" fill="#E2B654" stroke="#8a6416" stroke-width="5"/><circle cx="{cx}" cy="{cy}" r="{r*.16}" fill="#8a6416"/>'
    return g


def top(cx, cy, r, islak=False):
    if islak:
        return (f'<g><circle cx="{cx}" cy="{cy}" r="{r}" fill="#4e3522" stroke="#2e1d10" stroke-width="5"/>'
                f'<ellipse cx="{cx-r*.35}" cy="{cy-r*.4}" rx="{r*.3}" ry="{r*.18}" fill="#fff" opacity=".45"/>'
                f'<path d="M{cx+r*.55} {cy+r*.6} q6 22 0 34 q-8 -10 0 -34" fill="#64b5f6"/></g>')
    return (f'<g><circle cx="{cx}" cy="{cy}" r="{r}" fill="#a1825a" stroke="#6d4c30" stroke-width="5"/>'
            f'<path d="M{cx-r*.5} {cy-r*.3} l{r*.3} {r*.2} l{r*.15} -{r*.3} M{cx+r*.1} {cy+r*.2} l{r*.35} {r*.1}" stroke="#6d4c30" stroke-width="4" fill="none"/></g>')


def kirinti(cx, cy, n=16):
    return "".join(f'<circle cx="{cx - 110 + _rnd(i+51)*220:.0f}" cy="{cy - _rnd(i+61)*30:.0f}" r="{6 + _rnd(i+71)*12:.0f}" fill="#a1825a" stroke="#6d4c30" stroke-width="3"/>' for i in range(n))


def cizel_ayak(x, ust, alt):
    """Tek çizel ayağı (yandan, kavisli) ust: çatı hizası, alt: uç derinliği."""
    return (f'<path d="M{x} {ust} L{x} {ust+(alt-ust)*.55} Q{x} {alt} {x+48} {alt}" stroke="#c62828" stroke-width="20" fill="none" stroke-linecap="round"/>'
            f'<path d="M{x+30} {alt-12} l36 10 l-34 10 Z" fill="#455a64"/>')


def traktor_g(x, y, s, cls="iktrk"):
    return f'<g class="{cls}" transform="translate({x} {y}) scale({s})">{cizim.traktor("normal")}</g>'


def _tam(p, kelime, vars):
    """Kelimenin TAM eşleştiği ilk kare (ör. "top" → "toprak" değil)."""
    import re
    for w, t in zip(p.get("metin", "").split(), p.get("kelime_t", [])):
        if re.sub(r"[^\wçğıöşü]", "", w.lower()) == kelime:
            return int(round(t * dv.FPS))
    return vars


# ------------------------------------------------------------------ sahneler
def s_ikdayi(p):
    A = p.get("_a", {})
    g = arka.manzara(gunes=False)
    g += '<rect x="0" y="0" width="1080" height="1150" fill="#546e7a" opacity=".35"/>'
    g += bulut(760, 560, 1.1) + bulut(330, 620, .8, "#90a4ae") + damlalar(560, 980, 620, 16)
    g += '<path d="M380 1130 Q720 1100 1080 1130 L1080 1250 L380 1250 Z" fill="#4e3522" opacity=".9"/>'
    g += birikinti(640, 1160, 120, 22) + birikinti(900, 1190, 150, 26) + birikinti(520, 1215, 80, 14)
    g += dv.kisi(260, 2050, 1.42, "kasketli", "bel", "mutlu", "kisi-dayi")
    g += U
    if p.get("kanca"):
        g += pop(hap(540, 196, p["kanca"], KIRMIZI, "#fff", 34), A.get("kanca", 6), 540, 196)
    g += '<g class="balon" data-x="540" data-y="420">' + dayi.balon(70, 250, 940, 300, p.get("balon", ["?"]), 300, 640, 52) + '</g>'
    return g, (400, 900, 1.0, 1.08)


DORT = [("🧱", "Ezilir"), ("⏳", "Yıllarca"), ("✋", "Avuç testi"), ("❓", "Dördüncüsü?")]


def s_iksoru(p):
    A = p.get("_a", {})
    g = arka.manzara(gunes=False)
    g += dv.kisi(150, 1960, .92, "kasketli", "bel", "endise", "kisi-dayi")
    g += dv.kisi(915, 1980, .98, "genc", "isaret", "mutlu", "kisi-usta")
    g += U + pop('<g><rect x="90" y="430" width="900" height="130" rx="65" fill="#fff" stroke="#c62828" stroke-width="7" filter="url(#golge)"/>'
                 '<text x="540" y="516" text-anchor="middle" font-size="48" font-weight="900" fill="#c62828">🚜 Traktör çeker, toprak çekmez!</text></g>', A.get("cek", 9999), 540, 495)
    for i, (e, ad) in enumerate(DORT):
        x = 165 + i * 250
        son = i == 3
        g += pop(f'<g><circle cx="{x}" cy="690" r="74" fill="{KIRMIZI if son else YESIL}" stroke="{ALTIN}" stroke-width="6" filter="url(#golge)"/>'
                 f'<text x="{x}" y="714" text-anchor="middle" font-size="64">{e}</text>'
                 f'<text x="{x}" y="806" text-anchor="middle" font-size="30" font-weight="900" fill="#14281A">{ad}</text></g>', A.get("dort", 9999) + i * 6, x, 690)
    g += pop(hap(540, 890, "⭐ 4.: Girdiysen ne yapmalı?", KOYU, "#FFD54F", 38), A.get("bilen", 9999), 540, 890)
    return g, (540, 900, 1.0, 1.05)


def _panel(x0, ad, renk, islak, A, t):
    """Toprak kesiti paneli: x0..x0+420, y 560..900; üstte lastik."""
    Y0, Y1 = 730, 900
    g = f'<rect x="{x0}" y="560" width="420" height="340" rx="28" fill="#e3f2fd" stroke="{renk}" stroke-width="6" filter="url(#golge)"/>'
    g += f'<clipPath id="pk{x0}"><rect x="{x0+6}" y="566" width="408" height="328" rx="24"/></clipPath><g clip-path="url(#pk{x0})">'
    if islak:
        # teker gömülmüş: yüzey tekerin altında çukur
        g += f'<path d="M{x0} {Y0} H{x0+130} Q{x0+210} {Y0+150} {x0+290} {Y0} H{x0+420} V{Y1} H{x0} Z" fill="{ISLAK}"/>'
        g += gozenek(x0, Y0 + 40, 420, Y1 - Y0 - 40, True, 30, "#8d6e4a")
        g += '<g class="batik">' + lastik_yan(x0 + 210, Y0 - 5, 75) + '</g>'
        g += f'<ellipse cx="{x0+90}" cy="{Y0-4}" rx="50" ry="9" fill="#5c7f99" opacity=".9"/>'
    else:
        g += f'<path d="M{x0} {Y0} H{x0+420} V{Y1} H{x0} Z" fill="{TOPRAK}"/>'
        g += gozenek(x0, Y0 + 10, 420, Y1 - Y0 - 10, False, 34)
        g += lastik_yan(x0 + 210, Y0 - 73, 75)
    g += '</g>'
    g += hap(x0 + 210, 560, ad, renk, "#fff", 30)
    return pop(g, t, x0 + 210, 730)


def s_ikezilir(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += _panel(80, "🌤️ TAVINDA", YESIL, False, A, A.get("tav", 6))
    g += _panel(580, "💧 ISLAK", KIRMIZI, True, A, A.get("islak", 12))
    g += pop(hap(540, 975, "📚 Islak toprak sıkışmaya çok yatkın", KOYU, "#fff", 34), A.get("uzman", 9999), 540, 975)
    g += pop(hap(540, 1070, "🚜 Ağır makine gözenekleri ezer", KIRMIZI, "#fff", 36), A.get("agir", 9999), 540, 1070)
    g += pop('<g><rect x="100" y="1130" width="880" height="130" rx="40" fill="#fff" stroke="#2F5737" stroke-width="7" filter="url(#golge)"/>'
             '<text x="310" y="1210" text-anchor="middle" font-size="40" font-weight="900" fill="#2F5737">✅ Tavında işle</text>'
             '<text x="760" y="1210" text-anchor="middle" font-size="40" font-weight="900" fill="#c62828">❌ Islakken işleme</text>'
             '<path d="M540 1150 V1240" stroke="#ccc" stroke-width="4"/></g>', A.get("kural", 9999), 540, 1195)
    g += U + ss.rozet(1, 4, KIRMIZI) + dv.baslik("1. ISLAK TOPRAK EZİLİR", YESIL)
    return g, (540, 860, 1.0, 1.02)


def s_ikyillar(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += kart(90, 560, 900, 430, "#fff", 34, 'stroke="#c62828" stroke-width="6"')
    base, k = 915, 14
    g += f'<path d="M150 {base} H930" stroke="#14281A" stroke-width="6"/>'
    g += '<text x="540" y="618" text-anchor="middle" font-size="34" font-weight="900" fill="#14281A">📉 Sıkışan tarlada verim kaybı</text>'
    for x, yil, yuz, t in [(240, "1. YIL", 15, A.get("ilk", 9999)), (640, "10. YIL", 3, A.get("on", 9999))]:
        h = yuz * k
        g += pop(f'<g><rect x="{x}" y="{base-h}" width="200" height="{h}" rx="12" fill="#e53935"/>'
                 f'<text x="{x+100}" y="{base-h-20}" text-anchor="middle" font-size="64" font-weight="900" fill="#c62828">-%{yuz}</text>'
                 f'<text x="{x+100}" y="{base+52}" text-anchor="middle" font-size="36" font-weight="900" fill="#14281A">{yil}</text></g>', t, x + 100, base - h / 2)
    g += pop(hap(580, 515, "📚 Ağır makinelerle araştırma", KOYU, "#fff", 32), A.get("arastirma", 9999), 580, 515)
    for i, (e, ad, key) in enumerate([("💧", "Su süzülmez", "su"), ("🌱", "Kök havasız", "kok"), ("🟡", "Ekin sararır", "ekin")]):
        x = 230 + i * 310
        g += pop(f'<g><rect x="{x-140}" y="1060" width="280" height="190" rx="30" fill="#fff" stroke="#8a6420" stroke-width="6" filter="url(#golge)"/>'
                 f'<text x="{x}" y="1150" text-anchor="middle" font-size="70">{e}</text>'
                 f'<text x="{x}" y="1218" text-anchor="middle" font-size="34" font-weight="900" fill="#14281A">{ad}</text></g>', A.get(key, 9999), x, 1155)
    g += U + ss.rozet(2, 4, KIRMIZI) + dv.baslik("2. ZARARI YILLARCA SÜRER", YESIL)
    return g, (540, 860, 1.0, 1.02)


def s_ikavuc(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += pop(hap(580, 515, "📏 ~20 cm derinden bir avuç al", KOYU, "#fff", 34), A.get("yirmi", 9999), 580, 515)
    g += pop(hap(540, 1095, "✋ Sık ➜ yere at ➜ bak", MAVI, "#fff", 40), A.get("sik", 9999), 540, 1095)
    # sol: tavında
    sol = ('<g><rect x="80" y="580" width="420" height="440" rx="30" fill="#fff" stroke="#2F5737" stroke-width="6" filter="url(#golge)"/>'
           + top(290, 720, 70) + '<path d="M290 805 V850" stroke="#2F5737" stroke-width="8" stroke-linecap="round"/><path d="M272 840 L290 868 L308 840" fill="#2F5737"/>'
           + kirinti(290, 920) + hap(290, 580, "✅ TAVINDA", YESIL, "#fff", 30)
           + '<text x="290" y="990" text-anchor="middle" font-size="34" font-weight="900" fill="#2F5737">Dağılır ➜ ÇIK 🚜</text></g>')
    sag = ('<g><rect x="580" y="580" width="420" height="440" rx="30" fill="#fff" stroke="#c62828" stroke-width="6" filter="url(#golge)"/>'
           + top(790, 720, 70, True) + '<path d="M790 805 V850" stroke="#c62828" stroke-width="8" stroke-linecap="round"/><path d="M772 840 L790 868 L808 840" fill="#c62828"/>'
           + top(790, 900, 46, True) + hap(790, 580, "❌ ISLAK", KIRMIZI, "#fff", 30)
           + '<text x="790" y="990" text-anchor="middle" font-size="32" font-weight="900" fill="#c62828">Dağılmaz ➜ BEKLE ⏳</text></g>')
    g += pop(sol, A.get("top", 9999), 290, 800) + pop(sag, A.get("lastik", 9999), 790, 800)
    g += pop(hap(540, 1200, "🏀 Lastik top gibi ya da 🤚 ele yapışır", KIRMIZI, "#fff", 34), A.get("lastik", 9999) + 20, 540, 1200)
    g += U + ss.rozet(3, 4, "#b8860b") + dv.baslik("3. AVUÇ TESTİ", YESIL)
    return g, (540, 860, 1.0, 1.02)


def s_ikkaydet(p):
    g, kam = ss.s_skaydet(p)
    A = p.get("_a", {})
    g += pop(hap(450, 470, "📤 Tarlası olan komşuna gönder!", MAVI, "#fff", 34), A.get("gonder", 9999), 450, 470)
    return g, kam


def s_ikmecbur(p):
    A = p.get("_a", {})
    g = zemin_krem()
    Y = 760  # yüzey
    g += f'<rect x="80" y="{Y}" width="920" height="230" rx="18" fill="{TOPRAK}"/>'
    g += f'<rect x="80" y="{Y+95}" width="920" height="50" fill="{SIKI}"/>' + "".join(
        f'<path d="M{100+k*60} {Y+100} l40 0" stroke="#4a3d32" stroke-width="5"/>' for k in range(15))
    g += f'<text x="980" y="{Y+130}" text-anchor="end" font-size="28" font-weight="900" fill="#fff">🧱 Sıkışan katman</text>'
    # tek iz (aynı iz)
    g += f'<path d="M80 {Y-4} H1000" stroke="#5d4037" stroke-width="10" stroke-dasharray="26 14"/>'
    g += traktor_g(700, Y, .42)
    g += pop(hap(580, 480, "⚠️ Mecbur girersen", KIRMIZI, "#fff", 38), A.get("mecbur", 9999), 580, 480)
    # çizel: sol tarafta, sıkışan katmanı yaran ayaklar + çatlaklar
    hx, hy = 700 - 235 * .42, Y - 120 * .42  # traktör askı noktası
    cz = (f'<g><rect x="230" y="{Y-120}" width="250" height="34" rx="10" fill="#c62828"/>'
          f'<path d="M480 {Y-103} L{hx:.0f} {hy:.0f}" stroke="#37474f" stroke-width="14" stroke-linecap="round"/>'
          + "".join(cizel_ayak(250 + k * 90, Y - 90, Y + 135) for k in range(3))
          + "".join(f'<path d="M{230+k*70} {Y+98} l18 22 l-12 14 l20 18" stroke="#fff3e0" stroke-width="5" fill="none"/>' for k in range(5))
          + '</g>')
    g += pop(cz, A.get("cizel", 9999), 300, Y)
    for i, (txt, key) in enumerate([("⚖️ Yükü hafiflet", "yuk"), ("🔁 Gereksiz tur atma", "tur"), ("🛤️ Hep aynı izden git", "iz")]):
        g += pop(hap(540, 1030 + i * 70, txt, YESIL, "#fff", 34), A.get(key, 9999), 540, 1030 + i * 70)
    g += pop(hap(540, 1238, "🔧 Tav gelince çizelle parçala", KOYU, "#FFD54F", 34), A.get("cizel", 9999), 540, 1238)
    g += U + ss.rozet(4, 4, KIRMIZI) + dv.baslik("4. MECBUR GİRERSEN", YESIL)
    return g, (540, 860, 1.0, 1.02)


def kapak_islak(p):
    """Konuya özel kapak: arduvaz mavisi zemin; yağmur bulutu + damlalar; derin teker izli, su dolu tarla; büyük dertli Hasan Dayı. Cevap yok."""
    g = ('<defs><linearGradient id="ki_z" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d1620"/><stop offset="1" stop-color="#3b5266"/></linearGradient></defs>'
         '<rect width="1080" height="1920" fill="url(#ki_z)"/>')
    g += bulut(330, 760, 1.35, "#cfd8dc") + bulut(790, 700, 1.1, "#eceff1")
    g += "".join(f'<path d="M{140 + _rnd(i+3)*820:.0f} {820 + _rnd(i+9)*260:.0f} l-8 34" stroke="#90caf9" stroke-width="7" stroke-linecap="round" opacity=".8"/>' for i in range(40))
    g += '<path d="M0 1120 Q540 1080 1080 1120 V1920 H0 Z" fill="#3e2a1a"/>'
    # perspektifle iki derin iz (ufuktan öne genişler), içleri su dolu
    for ux, ax1, ax2 in [(400, 40, 330), (560, 560, 850)]:
        g += f'<path d="M{ux-12} 1105 L{ux+12} 1105 L{ax2} 1920 L{ax1} 1920 Z" fill="#24170d"/>'
        g += f'<path d="M{ux-6} 1118 L{ux+6} 1118 L{ax2-45} 1920 L{ax1+45} 1920 Z" fill="#5c7f99" opacity=".85"/>'
    g += birikinti(150, 1180, 90, 16) + birikinti(860, 1150, 110, 18)
    g += dv.kisi(850, 2000, .95, "kasketli", "bel", "endise", "kisi-dayi")
    return g


dv.KAPAK_GORSEL["islak"] = kapak_islak

dv.SAHNELER.update({"ikdayi": s_ikdayi, "iksoru": s_iksoru, "ikezilir": s_ikezilir, "ikyillar": s_ikyillar, "ikavuc": s_ikavuc,
                    "ikkaydet": s_ikkaydet, "ikmecbur": s_ikmecbur})
dv.ANIM_EK.update({
    "ikdayi": lambda p, kt, n: {"kanca": 6},
    "iksoru": lambda p, kt, n: {"cek": _kt(kt, "traktör", 20) - 3, "dort": _kt(kt, "dört", 60) - 3, "bilen": _kt(kt, "dördüncüsü", 90) - 3},
    "ikezilir": lambda p, kt, n: {"tav": 6, "islak": 14, "uzman": _kt(kt, "uzmanlara", 40) - 3, "agir": _kt(kt, "ağır", 100) - 3, "kural": _kt(kt, "kural", 160) - 3},
    "ikyillar": lambda p, kt, n: {"arastirma": _kt(kt, "ağır", 40) - 3, "ilk": _kt(kt, "ilk", 80) - 3, "on": _kt(kt, "sonra", 140) - 3,
                                  "su": _kt(kt, "su", 200) - 3, "kok": _kt(kt, "kök", 230) - 3, "ekin": _kt(kt, "ekin", 260) - 3},
    "ikavuc": lambda p, kt, n: {"yirmi": _kt(kt, "yirmi", 30) - 3, "sik": _kt(kt, "sık", 70) - 3, "top": _tam(p, "top", 110) - 3, "lastik": _kt(kt, "lastik", 190) - 3},
    "ikkaydet": lambda p, kt, n: {"kaydet": _kt(kt, "kaydet", 8) - 2, "gonder": _kt(kt, "gönder", 80) - 3},
    "ikmecbur": lambda p, kt, n: {"mecbur": _kt(kt, "mecbur", 10) - 3, "yuk": _kt(kt, "yükü", 60) - 3, "tur": _kt(kt, "gereksiz", 90) - 3,
                                  "iz": _kt(kt, "aynı", 120) - 3, "cizel": _kt(kt, "çizelle", 200) - 3},
})
dv.JS_EK += r"""
function yagmur(el,t){ $$('.dml',el).forEach(d=>{ const x=+d.dataset.x, y=+d.dataset.y, i=+d.dataset.i; const q=((t*0.05+i/16)%1);
  d.setAttribute('transform',`translate(${(x-q*20).toFixed(1)} ${(y+q*480).toFixed(1)})`); d.setAttribute('opacity',(q<0.9?0.85:0).toFixed(2)); }); }
Object.assign(SAHNE,{
 ikdayi(el,t){ clouds(el,t); sallan(el,t); balon(el,t); poplar(el,t); yagmur(el,t); },
 iksoru(el,t){ clouds(el,t); poplar(el,t); },
 ikezilir(el,t){ bslk(el,t); poplar(el,t); },
 ikyillar(el,t){ bslk(el,t); poplar(el,t); },
 ikavuc(el,t){ bslk(el,t); poplar(el,t); },
 ikkaydet(el,t){ SAHNE.skaydet(el,t); },
 ikmecbur(el,t){ bslk(el,t); poplar(el,t); wheels(el,t,2); },
});
"""
