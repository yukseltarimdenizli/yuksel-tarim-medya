"""Hasan Dayı'nın Hafta Sonu — Kahvede tarım muhabbeti (26.12.2026; kullanıcı isteği 19.12: numarasız, esprili, ~1 dk).
Köy kahvesi: soba, duvar saati, pencerede akşam, önde kareli örtülü masa + tavla + ince belli çay bardakları.
  khgiris  ikisi masada; üstte hap
  khsari   KAHVE GAZETESİ · HABER 1: Mehmet'in sarı traktörü "SARI KIZ 💛" + Dayı'nın küs traktörü
  khaku    usta: ❌ traktör küsmez → 🔋 soğukta akü zayıflar → 🔧 aküne baktır
  khilac   HABER 2: "2 kat ilaç = 2 kat ölür mü?" ; cevap=True → etiketteki doz ✅, fazlası ❌ ürüne ❌ cebe
  khay     HABER 3: dolunay → "çift çıkar?" ; cevap=True → ay ❌, toprağın TAVI ✅
  khcay    Dayı çay kaldırır: "Çaylar benden!"
  khyorum  "Sizin kahvede en çok ne konuşulur?" → yorumlara yazın
Bilgiler: akü kapasitesi soğukta düşer (genel bilgi); pestisit dozu etiketteki gibi uygulanır (etiket = yasal kullanım talimatı);
ekim zamanı toprağın tavına göre. Titreme/nefes YOK; kıyafet palto/mont. Kapak: kapak_kahve (Dayı elinde çay, BÜYÜK).
"""
import math
import dayi_video as dv
import dayi
import cizim
from toprak_sahneler import pop, hap, _kt

U = "<!--UST-->"
YESIL, KIRMIZI, KOYU, ALTIN = "#2F5737", "#c62828", "#14281A", "#E2B654"
DAYI, USTA = "kasketli_palto", "genc_mont"
MASA_Y = 1500

DEFS = ('<defs><linearGradient id="kh_duvar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c98d56"/><stop offset="1" stop-color="#e3b98a"/></linearGradient>'
        '<linearGradient id="kh_pencere" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3c3f78"/><stop offset=".55" stop-color="#b46a86"/><stop offset="1" stop-color="#f3a86b"/></linearGradient>'
        '<pattern id="kh_ortu" width="44" height="44" patternUnits="userSpaceOnUse"><rect width="44" height="44" fill="#f6ece0"/>'
        '<rect width="22" height="22" fill="#b5483c" opacity=".55"/><rect x="22" y="22" width="22" height="22" fill="#b5483c" opacity=".55"/>'
        '<rect x="22" width="22" height="22" fill="#e2b9ad" opacity=".5"/><rect y="22" width="22" height="22" fill="#e2b9ad" opacity=".5"/></pattern>'
        '<radialGradient id="kh_ates" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff1a8"/><stop offset=".5" stop-color="#ff9a2e"/><stop offset="1" stop-color="#c2410c"/></radialGradient>'
        '<radialGradient id="kh_isik" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffcf7a" stop-opacity=".55"/><stop offset="1" stop-color="#ffcf7a" stop-opacity="0"/></radialGradient>'
        '<linearGradient id="kh_sari" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe066"/><stop offset="1" stop-color="#e0a800"/></linearGradient>'
        '<linearGradient id="kh_yesil" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a9a5f"/><stop offset="1" stop-color="#2F5737"/></linearGradient></defs>')


def cay(x, y, s=1.0, buhar=True):
    """İnce belli çay bardağı tabağıyla; (x,y) tabak ortası."""
    g = f'<g transform="translate({x} {y}) scale({s})">'
    g += '<ellipse cx="0" cy="0" rx="62" ry="16" fill="#f1f1f1" stroke="#9e9e9e" stroke-width="3"/><ellipse cx="0" cy="-2" rx="40" ry="8" fill="#dcdcdc"/>'
    g += ('<path d="M-30 -120 Q-34 -84 -16 -64 Q-30 -40 -24 -6 L24 -6 Q30 -40 16 -64 Q34 -84 30 -120 Z" fill="#a8401a" opacity=".92"/>'
          '<path d="M-30 -120 Q-34 -84 -16 -64 Q-30 -40 -24 -6 L24 -6 Q30 -40 16 -64 Q34 -84 30 -120" fill="none" stroke="#fff" stroke-opacity=".75" stroke-width="4"/>'
          '<ellipse cx="0" cy="-120" rx="30" ry="6" fill="#c9582a" stroke="#fff" stroke-opacity=".8" stroke-width="3"/>'
          '<path d="M-20 -110 Q-24 -86 -10 -70" stroke="#fff" stroke-opacity=".55" stroke-width="5" fill="none" stroke-linecap="round"/>'
          '<path d="M18 -132 L44 -150" stroke="#c9c9c9" stroke-width="5" stroke-linecap="round"/>')
    if buhar:
        g += '<g class="khbuhar">' + "".join(
            f'<path d="M{dx} -135 q-14 -26 0 -52 q14 -26 0 -52" stroke="#fff" stroke-opacity=".6" stroke-width="7" fill="none" stroke-linecap="round"/>'
            for dx in (-12, 12)) + '</g>'
    return g + '</g>'


def tavla(x, y, s=1.0):
    g = f'<g transform="translate({x} {y}) scale({s})">'
    g += '<path d="M-200 -40 L200 -40 L230 40 L-230 40 Z" fill="#6d3b1f"/><path d="M-185 -32 L185 -32 L210 32 L-210 32 Z" fill="#e7cf9c"/>'
    g += '<rect x="-6" y="-40" width="12" height="80" fill="#4e2a14"/>'
    for k in range(6):
        for side in (-1, 1):
            xx = side * (30 + k * 30)
            g += f'<path d="M{xx-12} -32 L{xx} -2 L{xx+12} -32 Z" fill="{"#8b1e1e" if k % 2 else "#2F5737"}"/>'
            g += f'<path d="M{xx-14} 32 L{xx} 2 L{xx+14} 32 Z" fill="{"#2F5737" if k % 2 else "#8b1e1e"}"/>'
    for i, (xx, yy, c) in enumerate([(-150, -18, "#fff"), (-120, -18, "#fff"), (120, 20, "#222"), (150, 20, "#222"), (60, -18, "#222")]):
        g += f'<ellipse cx="{xx}" cy="{yy}" rx="13" ry="7" fill="{c}" stroke="#555" stroke-width="2"/>'
    g += '<rect x="-60" y="-20" width="22" height="22" rx="4" fill="#fff" stroke="#333" stroke-width="2" transform="rotate(12 -49 -9)"/><circle cx="-49" cy="-9" r="3" fill="#333"/>'
    return g + '</g>'


def kahve_ic():
    g = DEFS + '<rect width="1080" height="1920" fill="url(#kh_duvar)"/>'
    g += '<rect x="0" y="0" width="1080" height="70" fill="#8a5a33"/>'
    # pencere (akşam)
    g += ('<rect x="680" y="300" width="330" height="470" rx="12" fill="#6d4426"/><rect x="700" y="320" width="290" height="430" fill="url(#kh_pencere)"/>'
          '<circle cx="900" cy="640" r="40" fill="#ffd38a" opacity=".85"/>'
          '<path d="M700 690 C780 650 860 680 990 640 V750 H700 Z" fill="#4b3a5a"/>'
          '<rect x="840" y="320" width="10" height="430" fill="#6d4426"/><rect x="700" y="530" width="290" height="10" fill="#6d4426"/>'
          '<path d="M660 280 H1030 V300 H660 Z" fill="#5a3820"/><path d="M670 300 Q700 520 690 790 H660 V300 Z" fill="#b23a2e"/><path d="M1020 300 Q990 520 1000 790 H1030 V300 Z" fill="#b23a2e"/>')
    # duvar saati
    g += ('<circle cx="470" cy="300" r="82" fill="#5a3820"/><circle cx="470" cy="300" r="68" fill="#fbf4ea"/>'
          + "".join(f'<circle cx="{470+56*math.sin(math.radians(k*30)):.0f}" cy="{300-56*math.cos(math.radians(k*30)):.0f}" r="5" fill="#5a3820"/>' for k in range(12))
          + '<path d="M470 300 L470 258 M470 300 L500 318" stroke="#2b1d14" stroke-width="8" stroke-linecap="round"/><circle cx="470" cy="300" r="7" fill="#c0392b"/>')
    # çerçeveli resim + raf
    g += ('<rect x="380" y="430" width="190" height="140" fill="#6d4426"/><rect x="394" y="444" width="162" height="112" fill="#9cc7e8"/>'
          '<path d="M394 520 C440 500 480 515 556 498 V556 H394 Z" fill="#6a9a4c"/><circle cx="520" cy="472" r="14" fill="#ffe08a"/>')
    g += '<rect x="330" y="720" width="300" height="16" fill="#6d4426"/>' + "".join(cay(370 + k * 70, 718, .45, False) for k in range(4))
    # soba + boru
    g += ('<rect x="150" y="240" width="40" height="560" fill="#3a3a3a"/><path d="M150 240 Q150 200 190 200 H330 V240 H190 Z" fill="#3a3a3a"/>'
          '<circle class="khisik" cx="170" cy="1000" r="260" fill="url(#kh_isik)"/>'
          '<rect x="70" y="800" width="200" height="320" rx="30" fill="#2b2b2b"/><rect x="62" y="790" width="216" height="30" rx="10" fill="#444"/>'
          '<rect class="khates" x="110" y="900" width="120" height="90" rx="16" fill="url(#kh_ates)"/>'
          '<rect x="110" y="900" width="120" height="90" rx="16" fill="none" stroke="#555" stroke-width="8"/>'
          '<rect x="90" y="1120" width="22" height="50" fill="#2b2b2b"/><rect x="228" y="1120" width="22" height="50" fill="#2b2b2b"/>'
          '<path d="M110 1060 h120" stroke="#555" stroke-width="6"/>')
    # lambri
    g += '<rect x="0" y="1060" width="1080" height="860" fill="#7a4b2e"/>' + "".join(f'<path d="M{x} 1060 V1920" stroke="#5f3a22" stroke-width="4"/>' for x in range(60, 1080, 90))
    g += '<rect x="0" y="1050" width="1080" height="18" fill="#5a3820"/>'
    return g


def masa(cay_sol=True, cay_sag=True, tavla_var=True):
    y = MASA_Y
    g = f'<rect x="-20" y="{y}" width="1120" height="{1920-y}" fill="url(#kh_ortu)"/>'
    g += f'<rect x="-20" y="{y-14}" width="1120" height="22" rx="8" fill="#6d3b1f"/><rect x="-20" y="{y+8}" width="1120" height="30" fill="#000" opacity=".15"/>'
    if tavla_var:
        g += tavla(540, y + 110, 1.0)
    if cay_sol:
        g += cay(250, y + 120, 1.0)
    if cay_sag:
        g += cay(860, y + 120, 1.0)
    return g


def iki(poz_d="bel", poz_u="bel", ifade_d="mutlu"):
    return (dv.kisi(290, 1800, .9, DAYI, poz_d, ifade_d, "kisi-dayi")
            + dv.kisi(800, 1810, .9, USTA, poz_u, "mutlu", "kisi-usta"))


def gazete(y, h, baslik):
    return (f'<rect x="60" y="{y}" width="960" height="{h}" rx="22" fill="#fbf6ea" stroke="{KOYU}" stroke-width="6" filter="url(#golge)"/>'
            f'<rect x="60" y="{y}" width="960" height="96" rx="22" fill="{KOYU}"/><rect x="60" y="{y+70}" width="960" height="26" fill="{KOYU}"/>'
            f'<text x="540" y="{y+66}" text-anchor="middle" font-size="44" font-weight="900" fill="#fbf6ea" letter-spacing="2">{baslik}</text>')


def traktor_renkli(x, y, s, renk="kh_sari", cls="khtrk"):
    t = cizim.traktor("mutlu").replace("url(#kaput)", f"url(#{renk})")
    return f'<g class="{cls}" transform="translate({x} {y}) scale({s})">{t}</g>'


def kus_yuz(x, y):
    """Traktörün kaputuna küs surat: çatık kaş, yan bakış, büzük ağız."""
    return (f'<g transform="translate({x} {y})"><ellipse cx="-34" cy="0" rx="22" ry="20" fill="#fff" stroke="#222" stroke-width="4"/>'
            f'<ellipse cx="34" cy="0" rx="22" ry="20" fill="#fff" stroke="#222" stroke-width="4"/>'
            f'<circle cx="-44" cy="4" r="9" fill="#222"/><circle cx="24" cy="4" r="9" fill="#222"/>'
            f'<path d="M-58 -30 L-14 -18 M58 -30 L14 -18" stroke="#222" stroke-width="8" stroke-linecap="round"/>'
            f'<path d="M-16 42 Q0 30 16 42" stroke="#222" stroke-width="6" fill="none" stroke-linecap="round"/></g>')


def s_khgiris(p):
    A = p.get("_a", {})
    g = kahve_ic() + iki(p.get("poz_d", "salla"), p.get("poz_u", "bel")) + masa()
    g += U + pop(hap(540, 235, p.get("ust", "☕ KAHVEDE BUGÜN HABER ÇOK!"), KOYU, "#FFD54F", 48), A.get("uc", 6), 540, 235)
    return g, (540, 960, 1.0, 1.0)


def s_khsari(p):
    A = p.get("_a", {})
    g = kahve_ic() + iki("isaret", "bel") + masa()
    g += U + gazete(160, 760, "📰 KAHVE GAZETESİ · HABER 1")
    g += pop('<rect x="100" y="290" width="420" height="560" rx="18" fill="#fff3c4"/>' + traktor_renkli(225, 770, .42, "kh_sari", "khtrk1")
             + hap(310, 340, "SARI KIZ 💛", "#e0a800", "#14281A", 44) + '<text x="310" y="820" text-anchor="middle" font-size="32" font-weight="800" fill="#6b5a1e">Mehmet\'in traktörü</text>',
             A.get("sari", 6), 310, 560)
    g += pop('<rect x="560" y="290" width="420" height="560" rx="18" fill="#e8eef0"/>' + traktor_renkli(685, 770, .42, "kh_yesil", "khtrk2")
             + f'<g transform="translate({685+339*.42:.0f} {770-347*.42:.0f}) scale(.72)">' + kus_yuz(0, 0) + '</g>' + hap(770, 340, "KÜS 😤", "#455a64", "#fff", 44)
             + '<text x="770" y="820" text-anchor="middle" font-size="32" font-weight="800" fill="#455a64">Dayı\'nınki</text>',
             A.get("kus", 9999), 770, 560)
    return g, (540, 960, 1.0, 1.0)


def aku(cx, cy, s=1.0):
    g = f'<g transform="translate({cx} {cy}) scale({s})">'
    g += ('<rect x="-150" y="-110" width="300" height="220" rx="24" fill="#263238" filter="url(#golge)"/><rect x="-150" y="-110" width="300" height="56" rx="24" fill="#37474f"/>'
          '<rect x="-110" y="-150" width="50" height="42" rx="8" fill="#c62828"/><rect x="60" y="-150" width="50" height="42" rx="8" fill="#455a64"/>'
          '<text x="-85" y="-118" text-anchor="middle" font-size="40" font-weight="900" fill="#fff">+</text><text x="85" y="-118" text-anchor="middle" font-size="40" font-weight="900" fill="#fff">–</text>'
          '<rect x="-110" y="10" width="220" height="56" rx="14" fill="#cfd8dc"/><rect class="khakudolu" x="-104" y="16" width="60" height="44" rx="10" fill="#e53935"/>'
          '<path d="M-40 -30 L-60 -6 M40 -30 L60 -6" stroke="#fff" stroke-width="7" stroke-linecap="round"/>'
          '<path d="M-20 -6 Q0 -18 20 -6" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round"/>')
    return g + '</g>'


def s_khaku(p):
    A = p.get("_a", {})
    g = kahve_ic() + iki("bel", "isaret") + masa()
    g += U + '<rect x="60" y="160" width="960" height="760" rx="30" fill="#fbf6ea" stroke="#1565c0" stroke-width="6" filter="url(#golge)"/>'
    g += pop(hap(540, 240, "❌ Traktör küsmez!", KIRMIZI, "#fff", 52), A.get("kusmez", 6), 540, 240)
    g += pop(aku(330, 520, 1.15) + '<text x="640" y="470" font-size="110">❄️</text>'
             + '<text x="640" y="590" font-size="46" font-weight="900" fill="#14281A">Soğukta akü</text>'
             + '<text x="640" y="650" font-size="46" font-weight="900" fill="#c62828">zayıflar</text>', A.get("aku", 9999), 540, 520)
    g += pop(hap(540, 830, "🔧 Aküne baktır!", YESIL, "#fff", 54), A.get("bak", 9999), 540, 830)
    return g, (540, 960, 1.0, 1.0)


def ilac_sise(cx, cy, s=1.0, etiket=False):
    g = f'<g transform="translate({cx} {cy}) scale({s})">'
    g += ('<rect x="-90" y="-150" width="180" height="300" rx="30" fill="#e3f2fd" stroke="#1565c0" stroke-width="6"/>'
          '<rect x="-40" y="-200" width="80" height="60" rx="10" fill="#1565c0"/><rect x="-90" y="20" width="180" height="130" rx="20" fill="#7cb342" opacity=".55"/>'
          '<rect x="-74" y="-100" width="148" height="140" rx="12" fill="#fff" stroke="#90a4ae" stroke-width="4"/>'
          '<text x="0" y="-62" text-anchor="middle" font-size="30" font-weight="900" fill="#1565c0">ETİKET</text>')
    if etiket:
        g += ('<rect x="-62" y="-38" width="124" height="54" rx="10" fill="#FFD54F" stroke="#c62828" stroke-width="5"/>'
              '<text x="0" y="0" text-anchor="middle" font-size="32" font-weight="900" fill="#14281A">DOZ ✓</text>')
    else:
        g += "".join(f'<rect x="-56" y="{-36+k*22}" width="{112-k*20}" height="10" rx="5" fill="#cfd8dc"/>' for k in range(3))
    return g + '</g>'


def s_khilac(p):
    A = p.get("_a", {})
    cevap = p.get("cevap")
    g = kahve_ic() + iki("isaret" if not cevap else "bel", "bel" if not cevap else "isaret") + masa()
    g += U + gazete(160, 760, "📰 KAHVE GAZETESİ · HABER 2")
    if not cevap:
        g += pop(ilac_sise(330, 560, 1.05) + '<text x="330" y="370" text-anchor="middle" font-size="70" font-weight="900" fill="#c62828">×2</text>'
                 + ilac_sise(330, 560, 1.05).replace('translate(330 560)', 'translate(380 600)'), A.get("sise", 6), 340, 560)
        g += pop('<text x="760" y="480" text-anchor="middle" font-size="58" font-weight="900" fill="#14281A">2 kat ilaç</text>'
                 '<text x="760" y="560" text-anchor="middle" font-size="58" font-weight="900" fill="#14281A">=</text>'
                 '<text x="760" y="640" text-anchor="middle" font-size="58" font-weight="900" fill="#c62828">2 kat ölür?</text>'
                 '<text x="760" y="760" text-anchor="middle" font-size="90">🐛🤔</text>', A.get("soru", 9999), 760, 600)
    else:
        g += pop(ilac_sise(300, 590, 1.25, True), A.get("sise", 6), 300, 590)
        g += pop(hap(745, 400, "📏 Doz etikette yazar", YESIL, "#fff", 36, 470), A.get("doz", 9999), 745, 400)
        g += pop(hap(745, 540, "Fazlası:", KOYU, "#FFD54F", 40, 470), A.get("fazla", 9999), 745, 540)
        g += pop(hap(745, 660, "🌾 ürüne yaramaz ❌", KIRMIZI, "#fff", 36, 470), A.get("urun", 9999), 745, 660)
        g += pop(hap(745, 780, "💸 cebe yaramaz ❌", KIRMIZI, "#fff", 36, 470), A.get("cep", 9999), 745, 780)
    return g, (540, 960, 1.0, 1.0)


def dolunay(cx, cy, r):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r*1.5}" fill="url(#kh_isik)"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff4c9"/>'
            f'<circle cx="{cx-r*.3}" cy="{cy-r*.2}" r="{r*.18}" fill="#eadfae"/><circle cx="{cx+r*.25}" cy="{cy+r*.3}" r="{r*.24}" fill="#eadfae"/>'
            f'<circle cx="{cx+r*.35}" cy="{cy-r*.35}" r="{r*.1}" fill="#eadfae"/>')


def tav_toprak(cx, cy, s=1.0):
    """Tavında toprak kesiti: nemli koyu katman, damlalar, filiz."""
    g = f'<g transform="translate({cx} {cy}) scale({s})">'
    g += ('<rect x="-190" y="-40" width="380" height="200" rx="20" fill="#8a5a3c"/><rect x="-190" y="-40" width="380" height="70" rx="20" fill="#6b4a2e"/>'
          '<path d="M-190 30 C-120 10 -60 50 0 30 C60 10 120 50 190 30 V160 H-190 Z" fill="#5a3c24"/>'
          + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#3e2a18" opacity=".6"/>' for x, y, r in [(-120, 80, 10), (40, 100, 12), (130, 70, 8), (-40, 120, 9)])
          + "".join(f'<path d="M{x} {y} q-13 22 0 30 q13 -8 0 -30 Z" fill="#4fc3f7"/>' for x, y in [(-90, 50), (60, 60), (150, 95), (-150, 90)])
          + '<path d="M0 -40 Q-4 -110 0 -150" stroke="#43a047" stroke-width="10" fill="none" stroke-linecap="round"/>'
          '<path d="M0 -110 Q-60 -150 -80 -110 Q-40 -96 0 -110 Z M0 -130 Q60 -175 86 -135 Q44 -118 0 -130 Z" fill="#66bb6a"/>'
          '<rect x="-170" y="168" width="340" height="56" rx="28" fill="#4fc3f7"/><text x="0" y="207" text-anchor="middle" font-size="34" font-weight="900" fill="#0d3b66">nem kıvamında</text>')
    return g + '</g>'


def s_khay(p):
    A = p.get("_a", {})
    cevap = p.get("cevap")
    g = kahve_ic() + iki("isaret" if not cevap else "bel", "bel" if not cevap else "isaret") + masa()
    g += U + gazete(160, 760, "📰 KAHVE GAZETESİ · HABER 3")
    if not cevap:
        g += pop(dolunay(330, 560, 160), A.get("ay", 6), 330, 560)
        g += pop('<text x="760" y="470" text-anchor="middle" font-size="56" font-weight="900" fill="#14281A">Dolunayda ek,</text>'
                 '<text x="760" y="570" text-anchor="middle" font-size="60" font-weight="900" fill="#c62828">çift çıkar?</text>'
                 '<text x="760" y="720" text-anchor="middle" font-size="100">🌾🌾🤔</text>', A.get("soru", 9999), 760, 580)
    else:
        g += pop('<circle cx="260" cy="470" r="130" fill="#2d3561"/>' + dolunay(260, 470, 90) + '<path d="M180 390 L340 550 M340 390 L180 550" stroke="#c62828" stroke-width="22" stroke-linecap="round"/>'
                 + hap(260, 640, "Aya bakma", KIRMIZI, "#fff", 34, 300), A.get("ay", 6), 260, 520)
        g += pop(tav_toprak(720, 490, 1.05) + hap(720, 815, "✅ Toprağın TAVINA bak", YESIL, "#fff", 40, 560), A.get("tav", 9999), 720, 620)
    return g, (540, 960, 1.0, 1.0)


def s_khcay(p):
    A = p.get("_a", {})
    g = kahve_ic()
    g += dv.kisi(830, 1820, .82, USTA, "basparmak", "mutlu", "kisi-usta")
    x, y, s = 330, 1900, 1.25
    g += dv.kisi(x, y, s, DAYI, "salla", "mutlu", "kisi-dayi")
    g += f'<g class="khkadeh">{cay(x + 250 * s, y - 872 * s + 70, 1.15)}</g>'
    g += masa(False, True, False)
    g += U + '<g class="balon" data-x="540" data-y="420">' + dayi.balon(60, 230, 960, 280, p.get("balon", ["Her lafa bir [cevabın] var! 😄", "Hadi, [çaylar] benden! ☕"]), 330, 600, 62) + '</g>'
    return g, (540, 960, 1.0, 1.0)


def s_khyorum(p):
    A = p.get("_a", {})
    g = kahve_ic() + iki("bel", "isaret") + masa()
    g += U + '<rect x="60" y="170" width="960" height="740" rx="30" fill="#fbf6ea" stroke="#1565c0" stroke-width="6" filter="url(#golge)"/>'
    g += ('<text x="540" y="290" text-anchor="middle" font-size="52" font-weight="900" fill="#14281A">Sizin kahvede</text>'
          '<text x="540" y="360" text-anchor="middle" font-size="52" font-weight="900" fill="#14281A">en çok ne <tspan fill="#c62828">konuşulur?</tspan></text>')
    for i, (t, w) in enumerate([("💬 Mazot fiyatı…", 420), ("💬 Yağmur ne zaman?", 470), ("💬 Kimin traktörü iyi?", 520)]):
        y = 470 + i * 110
        x = 120 if i % 2 == 0 else 960 - w
        g += pop(f'<rect x="{x}" y="{y-50}" width="{w}" height="86" rx="43" fill="#e3f2fd" stroke="#1565c0" stroke-width="4"/>'
                 f'<text x="{x+30}" y="{y+8}" font-size="38" font-weight="800" fill="#14281A">{t}</text>', A.get(f"b{i}", 10 + i * 12), x + w / 2, y)
    g += pop(hap(540, 840, "👇 Yorumlara yazın!", KIRMIZI, "#fff", 52), A.get("yaz", 9999), 540, 840)
    return g, (540, 960, 1.0, 1.0)


def kapak_kahve(p):
    g = kahve_ic()
    g += '<rect width="1080" height="1920" fill="#3b1f10" opacity=".18"/>'
    x, y, s = 720, 2060, 1.05
    g += dv.kisi(x, y, s, DAYI, "salla", "mutlu", "kisi-dayi")
    g += cay(x + 250 * s, y - 872 * s + 75, 1.25, False)
    g += f'<rect x="-20" y="1700" width="1120" height="220" fill="url(#kh_ortu)"/>' + tavla(300, 1790, .9)
    return g


dv.KAPAK_GORSEL["kahve"] = kapak_kahve
dv.SAHNELER.update({"khgiris": s_khgiris, "khsari": s_khsari, "khaku": s_khaku, "khilac": s_khilac, "khay": s_khay, "khcay": s_khcay, "khyorum": s_khyorum})


def _k(kt, kok, d):
    return _kt(kt, kok, d) - 3


dv.ANIM_EK.update({
    "khgiris": lambda p, kt, n: {"uc": 6},
    "khsari": lambda p, kt, n: {"sari": _k(kt, "sarı", 20), "kus": _k(kt, "benimki", 80)},
    "khaku": lambda p, kt, n: {"kusmez": _k(kt, "küsmez", 10), "aku": _k(kt, "soğukta", 40), "bak": _k(kt, "aküne", 80)},
    "khilac": lambda p, kt, n: ({"sise": 6, "doz": _k(kt, "dozu", 30), "fazla": _k(kt, "fazlası", 60), "urun": _k(kt, "ürüne", 80), "cep": _k(kt, "cebe", 100)}
                                if p.get("cevap") else {"sise": _k(kt, "ilacı", 10), "soru": _k(kt, "böcek", 50)}),
    "khay": lambda p, kt, n: ({"ay": 6, "tav": _k(kt, "toprağın", 40)} if p.get("cevap") else {"ay": _k(kt, "dolunayda", 10), "soru": _k(kt, "çift", 40)}),
    "khcay": lambda p, kt, n: {},
    "khyorum": lambda p, kt, n: {"b0": 8, "b1": 20, "b2": 32, "yaz": _k(kt, "yorumlara", 50)},
})
dv.JS_EK += r"""
function khHep(el,t){
  $$('.khbuhar',el).forEach((b,i)=>{ const q=((t+i*13)%50)/50; b.setAttribute('transform','translate(0 '+(-q*30).toFixed(1)+')'); b.setAttribute('opacity',(Math.sin(q*Math.PI)).toFixed(2)); });
  $$('.khates',el).forEach(a=>{ a.setAttribute('opacity',(0.8+0.2*Math.sin(t/3)+0.1*Math.sin(t/1.3)).toFixed(2)); });
  $$('.khisik',el).forEach(a=>{ a.setAttribute('opacity',(0.85+0.15*Math.sin(t/4)).toFixed(2)); });
  $$('.khkadeh',el).forEach(a=>{ a.setAttribute('transform','translate(0 '+(Math.sin(t/6)*6).toFixed(1)+')'); });
  $$('.khakudolu',el).forEach(a=>{ a.setAttribute('opacity',(0.55+0.45*Math.abs(Math.sin(t/7))).toFixed(2)); });
  sallan(el,t); balon(el,t); poplar(el,t);
}
Object.assign(SAHNE,{ khgiris:khHep, khsari:khHep, khaku:khHep, khilac:khHep, khay:khHep, khcay:khHep, khyorum:khHep });
"""
