"""Dayı Soruyor #19 — Patinaj: "Bu hata her dönümde mazot yakıyor" (kullanıcı onayı 11.12.2026).
  ptdayi    dayı + çamurda tekeri boşa dönen traktör; kanca + balon
  ptsoru    usta: mazotu yakan taş gibi lastik; 5 konu ikonu
  ptkayma   1. BİRAZ KAYMA NORMAL: kayma göstergesi (ibre %12 → %10 → %2); 2 çeker %10-15, 4 çeker ~%10; hiç kaymayan = fazla ağırlık
  ptfazla   2. FAZLA KAYMA: tekeri boşa dönen traktör; %15'i geçerse mazot + zaman gider; her %1 ≈ %1 iş kaybı
  ptbasinc  3. LASTİK BASINCI: önden iki lastik (fazla şişik dar iz / doğru basınç geniş iz); kılavuzdaki tablo
  ptkaydet  skaydet + "traktörü olan komşuna gönder"
  ptagirlik 4. AĞIRLIK: ön demir ağırlık + arka lastikte su (≤%40); fazla ağırlığı çıkar; eşit; dişi bitmiş lastik
  ptolc     5. ÖLÇ: tebeşirli teker döner; bayraklı mesafe; alet toprakta 10 tur / kalkık 9 tur → %10
Kapak: kapak_patinaj (petrol mavisi zemin, çamurda tekeri dönen traktör, boş mazot göstergesi, büyük Hasan Dayı).
Kaynaklar: farm-energy.extension.org (Grisso/Helsel: en verimli kayma %10-15; her %1 fazla kayma ≈ %1 verim kaybı; %15 üstü → ağırlık (demir/lastiğe sıvı),
hava basıncı, ikiz teker, aşınmış lastik; %10 altı → ağırlığı azalt, basıncı kontrol et), Kentucky AEN-93 (4WD/MFWD ~%10, 2WD %13-15; üretici tablosu),
Alberta PAMI (2WD %10-15, 4WD %8-12; ölçüm yüklü/yüksüz tur karşılaştırması), Texas A&M L-2050 (%10 altı → fazla ağırlık, sıkışma),
MSU (lastiğe sıvı %40'ı geçme, aynı akstaki lastiklere eşit), Janulevičius 2015 (normal kaymada basınç düşürmek kaymayı ve yakıtı azaltır).
Sahne içeriği y <= 1270.
"""
import math
import dayi_video as dv
import dayi
import arka
import cizim
import soguk_sahneler as ss
from toprak_sahneler import pop, hap, zemin_krem, _kt

U = "<!--UST-->"
YESIL, KIRMIZI, KOYU, ALTIN, MAVI = "#2F5737", "#c62828", "#14281A", "#E2B654", "#1565c0"


# ------------------------------------------------------------------ çizimler
def _ac(p):
    """kayma yüzdesi (0-30) → derece (-90 sol, +90 sağ)."""
    return -90 + p * 6


def _yay(cx, cy, r, p1, p2, renk, w):
    a1, a2 = math.radians(_ac(p1) - 90), math.radians(_ac(p2) - 90)
    x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
    x2, y2 = cx + r * math.cos(a2), cy + r * math.sin(a2)
    return f'<path d="M{x1:.1f} {y1:.1f} A{r} {r} 0 0 1 {x2:.1f} {y2:.1f}" stroke="{renk}" stroke-width="{w}" fill="none"/>'


def gosterge(cx, cy, r, sabit=None):
    """Yarım daire kayma göstergesi; ibre .ibre (JS döndürür) ya da sabit açı."""
    g = f'<g><path d="M{cx-r-40} {cy} A{r+40} {r+40} 0 0 1 {cx+r+40} {cy} Z" fill="#fff" stroke="#14281A" stroke-width="6" filter="url(#golge)"/>'
    g += _yay(cx, cy, r, 0, 10, "#ffb300", 46) + _yay(cx, cy, r, 10, 15, "#43a047", 46) + _yay(cx, cy, r, 15, 30, "#e53935", 46)
    for p, t in [(10, "%10"), (15, "%15")]:
        a = math.radians(_ac(p) - 90)
        tx, ty = cx + (r - 72) * math.cos(a), cy + (r - 72) * math.sin(a)
        g += f'<text x="{tx:.0f}" y="{ty+12:.0f}" text-anchor="middle" font-size="32" font-weight="900" fill="#14281A">{t}</text>'
    for p, t, renk in [(4, "AĞIR", "#ff8f00"), (12.5, "VERİMLİ", "#2e7d32"), (24, "BOŞA", "#c62828")]:
        a = math.radians(_ac(p) - 90)
        tx, ty = cx + (r + 100) * math.cos(a), cy + (r + 100) * math.sin(a)
        g += f'<text x="{tx:.0f}" y="{ty+10:.0f}" text-anchor="middle" font-size="34" font-weight="900" fill="{renk}">{t}</text>'
    ac = _ac(sabit) if sabit is not None else _ac(0)
    g += (f'<g class="ibre" data-cx="{cx}" data-cy="{cy}" transform="rotate({ac} {cx} {cy})">'
          f'<path d="M{cx-12} {cy} L{cx} {cy-r+16} L{cx+12} {cy} Z" fill="#14281A"/></g>'
          f'<circle cx="{cx}" cy="{cy}" r="24" fill="#14281A"/><circle cx="{cx}" cy="{cy}" r="10" fill="{ALTIN}"/>')
    return g + '</g>'


def camur(x, y, n=8, s=1.0):
    """Arka tekerin arkasına sıçrayan çamur; JS konumlar."""
    return "".join(f'<circle class="camur" data-x="{x}" data-y="{y}" data-i="{i}" data-s="{s}" r="{(9 + (i % 3) * 5) * s:.0f}" fill="#5d3b22" opacity="0"/>' for i in range(n))


def traktor_g(x, y, s, cls="ptrk"):
    return f'<g class="{cls}" transform="translate({x} {y}) scale({s})">{cizim.traktor("normal")}</g>'


def lastik_on(cx, yer, tip):
    """Önden lastik kesiti. tip='sisik' dar iz, 'dogru' geniş iz."""
    if tip == "sisik":
        g = (f'<rect x="{cx-95}" y="{yer-300}" width="190" height="300" rx="95" fill="#1c1c1c"/>'
             + "".join(f'<path d="M{cx-58} {yer-262+k*36} L{cx} {yer-240+k*36} L{cx+58} {yer-262+k*36}" stroke="#4a4a4a" stroke-width="13" fill="none" stroke-linecap="round"/>' for k in range(7)))
        iz, renk = 50, KIRMIZI
    else:
        g = (f'<path d="M{cx-95} {yer-210} Q{cx-95} {yer-300} {cx} {yer-300} Q{cx+95} {yer-300} {cx+95} {yer-210} L{cx+112} {yer-40} Q{cx+112} {yer} {cx+80} {yer} '
             f'L{cx-80} {yer} Q{cx-112} {yer} {cx-112} {yer-40} Z" fill="#1c1c1c"/>'
             + "".join(f'<path d="M{cx-66} {yer-262+k*36} L{cx} {yer-240+k*36} L{cx+66} {yer-262+k*36}" stroke="#4a4a4a" stroke-width="13" fill="none" stroke-linecap="round"/>' for k in range(7)))
        iz, renk = 150, YESIL
    g += f'<rect x="{cx-iz/2}" y="{yer-6}" width="{iz}" height="22" rx="8" fill="{renk}" stroke="#fff" stroke-width="4"/>'
    return g


def manometre(cx, cy, aci, renk):
    return (f'<g><circle cx="{cx}" cy="{cy}" r="58" fill="#fff" stroke="#14281A" stroke-width="6" filter="url(#golge)"/>'
            f'<path d="M{cx-38} {cy+20} A44 44 0 1 1 {cx+38} {cy+20}" stroke="#cfd8dc" stroke-width="10" fill="none"/>'
            f'<g transform="rotate({aci} {cx} {cy})"><path d="M{cx-6} {cy} L{cx} {cy-44} L{cx+6} {cy} Z" fill="{renk}"/></g>'
            f'<circle cx="{cx}" cy="{cy}" r="9" fill="#14281A"/></g>')


def bayrak(x, y, renk="#e53935"):
    return (f'<g><path d="M{x} {y} V{y-150}" stroke="#5d4037" stroke-width="8"/>'
            f'<path d="M{x} {y-150} L{x+80} {y-125} L{x} {y-100} Z" fill="{renk}"/></g>')


# ------------------------------------------------------------------ sahneler
def s_ptdayi(p):
    A = p.get("_a", {})
    g = arka.manzara()
    g += '<path d="M380 1120 Q720 1080 1080 1120 L1080 1200 L380 1200 Z" fill="#5d3b22" opacity=".85"/>'
    g += traktor_g(700, 1150, .5) + camur(610, 1090, 8, .9)
    g += dv.kisi(260, 2050, 1.42, "kasketli", "bel", "endise", "kisi-dayi")
    g += U
    if p.get("kanca"):
        g += pop(hap(540, 196, p["kanca"], KIRMIZI, "#fff", 34), A.get("kanca", 6), 540, 196)
    g += '<g class="balon" data-x="540" data-y="420">' + dayi.balon(70, 250, 940, 300, p.get("balon", ["?"]), 300, 640, 52) + '</g>'
    return g, (400, 900, 1.0, 1.08)


BES = [("🛞", "Biraz kayma"), ("⚠️", "Fazla kayma"), ("🎈", "Basınç"), ("⚖️", "Ağırlık"), ("📏", "Ölç")]


def s_ptsoru(p):
    A = p.get("_a", {})
    g = arka.manzara()
    g += dv.kisi(150, 1960, .92, "kasketli", "bel", "endise", "kisi-dayi")
    g += dv.kisi(915, 1980, .98, "genc", "isaret", "mutlu", "kisi-usta")
    g += U + pop('<g><rect x="130" y="430" width="820" height="130" rx="65" fill="#fff" stroke="#c62828" stroke-width="7" filter="url(#golge)"/>'
                 '<text x="540" y="516" text-anchor="middle" font-size="52" font-weight="900" fill="#c62828">🛞 Taş gibi lastik = ⛽ mazot</text></g>', A.get("mazot", 9999), 540, 495)
    for i, (e, ad) in enumerate(BES):
        x = 140 + i * 200
        son = i == 4
        g += pop(f'<g><circle cx="{x}" cy="680" r="68" fill="{KIRMIZI if son else YESIL}" stroke="{ALTIN}" stroke-width="6" filter="url(#golge)"/>'
                 f'<text x="{x}" y="702" text-anchor="middle" font-size="60">{e}</text>'
                 f'<text x="{x}" y="790" text-anchor="middle" font-size="27" font-weight="900" fill="#14281A">{ad}</text></g>', A.get("bes", 9999) + i * 5, x, 680)
    g += pop(hap(540, 870, "⭐ 5.'yi çoğu kişi hiç denememiş", KOYU, "#FFD54F", 36), A.get("besinci", 9999), 540, 870)
    return g, (540, 900, 1.0, 1.05)


def s_ptkayma(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += gosterge(540, 860, 300)
    g += pop(hap(300, 990, "🚜 2 çeker: %10-15", YESIL, "#fff", 34), A.get("iki", 9999), 300, 990)
    g += pop(hap(790, 990, "🚜 4 çeker: ~%10", YESIL, "#fff", 34), A.get("dort", 9999), 790, 990)
    g += pop(hap(540, 1090, "❌ Hiç kaymıyorsa: fazla ağırlık", KIRMIZI, "#fff", 34), A.get("hic", 9999), 540, 1090)
    g += pop(hap(330, 1195, "⛽ Mazot yakar", "#8a6420", "#fff", 34), A.get("mazot", 9999), 330, 1195)
    g += pop(hap(770, 1195, "🧱 Toprağı sıkıştırır", "#8a6420", "#fff", 34), A.get("sikis", 9999), 770, 1195)
    g += U + ss.rozet(1, 5, YESIL) + dv.baslik("1. BİRAZ KAYMA NORMAL", YESIL)
    return g, (540, 860, 1.0, 1.02)


def s_ptfazla(p):
    A = p.get("_a", {})
    g = arka.manzara()
    g += '<path d="M0 960 Q540 920 1080 960 L1080 1060 L0 1060 Z" fill="#5d3b22" opacity=".9"/>'
    g += traktor_g(560, 1000, .56) + camur(455, 930, 10, 1.1)
    g += pop('<g><rect x="700" y="380" width="300" height="110" rx="24" fill="#c62828" stroke="#fff" stroke-width="6" filter="url(#golge)"/>'
             '<text x="850" y="455" text-anchor="middle" font-size="58" font-weight="900" fill="#fff">%15+</text></g>', A.get("gecerse", 9999), 850, 435)
    g += pop(hap(540, 1110, "🌀 Teker boşa döner", KIRMIZI, "#fff", 38), A.get("bosa", 9999), 540, 1110)
    g += pop(hap(330, 1215, "⛽ Mazot gider", "#8a6420", "#fff", 36), A.get("mazot", 9999), 330, 1215)
    g += pop(hap(760, 1215, "⏱️ Zaman gider", "#8a6420", "#fff", 36), A.get("zaman", 9999), 760, 1215)
    g += pop('<g><rect x="110" y="520" width="860" height="150" rx="40" fill="#fff" stroke="#c62828" stroke-width="8" filter="url(#golge)"/>'
             '<text x="540" y="588" text-anchor="middle" font-size="44" font-weight="900" fill="#14281A">Her %1 fazla kayma</text>'
             '<text x="540" y="645" text-anchor="middle" font-size="44" font-weight="900" fill="#c62828">≈ %1 iş kaybı 📉</text></g>', A.get("asan", 9999), 540, 595)
    g += U + ss.rozet(2, 5, KIRMIZI) + dv.baslik("2. FAZLA KAYMA", KIRMIZI)
    return g, (540, 860, 1.0, 1.02)


def s_ptbasinc(p):
    A = p.get("_a", {})
    g = zemin_krem()
    YER = 990
    g += f'<rect x="70" y="{YER}" width="940" height="70" rx="20" fill="#8d6e4a"/>'
    g += lastik_on(300, YER, "sisik") + lastik_on(780, YER, "dogru")
    g += manometre(300, 560, 70, KIRMIZI) + manometre(780, 560, 0, YESIL)
    g += hap(300, 650, "🎈 FAZLA ŞİŞİK", KIRMIZI, "#fff", 32) + hap(780, 650, "✅ DOĞRU BASINÇ", YESIL, "#fff", 32)
    g += pop(hap(300, 1120, "Dar iz → çok kayar", KIRMIZI, "#fff", 32), A.get("yuzey", 9999), 300, 1120)
    g += pop(hap(780, 1120, "Geniş iz → iyi tutar", YESIL, "#fff", 32), A.get("yuzey", 9999) + 10, 780, 1120)
    g += pop(hap(540, 1225, "📖 Kılavuzdaki tabloya göre ayarla", KOYU, "#FFD54F", 36), A.get("kilavuz", 9999), 540, 1225)
    g += pop(hap(540, 470, "❌ Göz kararı değil!", KIRMIZI, "#fff", 36), A.get("goz", 9999), 540, 470)
    g += U + ss.rozet(3, 5, "#b8860b") + dv.baslik("3. LASTİK BASINCI", YESIL)
    return g, (540, 860, 1.0, 1.02)


def s_ptkaydet(p):
    g, kam = ss.s_skaydet(p)
    A = p.get("_a", {})
    g += pop(hap(450, 470, "📤 Traktörü olan komşuna gönder!", MAVI, "#fff", 34), A.get("gonder", 9999), 450, 470)
    return g, kam


def s_ptagirlik(p):
    A = p.get("_a", {})
    g = zemin_krem()
    X, Y, S = 470, 1000, .62
    g += f'<rect x="70" y="{Y}" width="940" height="40" rx="14" fill="#8d6e4a"/>'
    g += traktor_g(X, Y, S)
    # arka lastikte su (en fazla %40): alt kısım
    cx, cy, r = X, Y - 165 * S, 165 * S
    h = 2 * r * 0.4
    g += pop(f'<g><defs><clipPath id="suk"><circle cx="{cx}" cy="{cy}" r="{r*0.93:.0f}"/></clipPath></defs>'
             f'<rect clip-path="url(#suk)" x="{cx-r}" y="{cy+r-h:.0f}" width="{2*r:.0f}" height="{h:.0f}" fill="#42a5f5" opacity=".6"/>'
             f'<path d="M{cx-r*0.9:.0f} {cy+r-h:.0f} H{cx+r*0.9:.0f}" stroke="#fff" stroke-width="5" stroke-dasharray="12 8"/></g>', A.get("su", 9999), cx, cy)
    # ön demir ağırlık
    fx, fy = X + 545 * S, Y - 150 * S
    g += pop(f'<g><rect x="{fx-34:.0f}" y="{fy-12:.0f}" width="40" height="24" rx="4" fill="#263238"/>' + "".join(f'<rect x="{fx+k*16:.0f}" y="{fy-46:.0f}" width="14" height="92" rx="4" fill="#455a64" stroke="#263238" stroke-width="3"/>' for k in range(5)) + '</g>',
             A.get("demir", 9999), fx + 40, fy)
    g += pop(hap(560, 525, "⬆️ Çok kayıyor → ağırlık ekle", YESIL, "#fff", 32), A.get("ekle", 9999), 560, 525)
    g += pop(hap(830, 615, "🔩 Demir ağırlık", "#455a64", "#fff", 32), A.get("demir", 9999), 830, 615)
    g += pop(hap(230, 615, "💧 Lastiğe su", MAVI, "#fff", 32), A.get("su", 9999), 230, 615)
    g += pop(hap(540, 1110, "⬇️ %10'un altında kayıyorsa fazlasını çıkar", KOYU, "#FFD54F", 30), A.get("alt", 9999), 540, 1110)
    # 2. bölüm: alt bant
    g += pop('<g><rect x="120" y="1066" width="840" height="100" rx="24" fill="#F7F1E3"/>'
             + hap(300, 1115, "💧 Su en fazla %40", MAVI, "#fff", 32) + '</g>', A.get("kirk", 9999), 540, 1115)
    g += pop(hap(780, 1115, "⚖️ İki lastiğe eşit", YESIL, "#fff", 32), A.get("esit", 9999), 780, 1115)
    g += pop(hap(540, 1215, "🛞 Dişi bitmiş lastik de kaydırır", KIRMIZI, "#fff", 34), A.get("dis", 9999), 540, 1215)
    g += U + ss.rozet(4, 5, "#b8860b") + dv.baslik("4. AĞIRLIK", YESIL)
    return g, (540, 860, 1.0, 1.02)


def s_ptolc(p):
    A = p.get("_a", {})
    g = zemin_krem()
    YER = 1000
    g += f'<rect x="70" y="{YER}" width="940" height="50" rx="16" fill="#8d6e4a"/>'
    cx, cy, r = 290, YER - 230, 230
    g += cizim.teker(cx, cy, r)
    g += pop(f'<g class="whl" data-cx="{cx}" data-cy="{cy}"><rect x="{cx-12}" y="{cy-r*0.78:.0f}" width="24" height="{r*0.36:.0f}" rx="8" fill="#fff" stroke="#bdbdbd" stroke-width="3"/></g>',
             A.get("tebesir", 9999), cx, cy - r * 0.6)
    g += pop(hap(300, 1083, "✍️ Tebeşirle işaret", KOYU, "#fff", 30), A.get("tebesir", 9999), 300, 1083)
    g += pop(bayrak(600, YER) + bayrak(960, YER) + f'<path d="M600 {YER-40} H960" stroke="#14281A" stroke-width="6"/>'
             f'<path d="M600 {YER-58} v36 M960 {YER-58} v36" stroke="#14281A" stroke-width="6"/>'
             f'<text x="780" y="{YER-62}" text-anchor="middle" font-size="32" font-weight="900" fill="#14281A">Aynı mesafe</text>', A.get("mesafe", 9999), 780, YER - 60)
    kart = lambda y, ikon, t, renk: (f'<g><rect x="560" y="{y}" width="450" height="120" rx="28" fill="#fff" stroke="{renk}" stroke-width="7" filter="url(#golge)"/>'
                                     f'<text x="605" y="{y+78}" text-anchor="middle" font-size="48">{ikon}</text>'
                                     f'<text x="645" y="{y+74}" font-size="34" font-weight="900" fill="#14281A">{t}</text></g>')
    g += pop(kart(450, "🔽", "Alet toprakta", "#8a6420"), A.get("toprakta", 9999), 795, 510)
    g += pop(kart(590, "🔼", "Alet kalkık", MAVI), A.get("kalkik", 9999), 795, 650)
    g += pop(f'<g><rect x="912" y="456" width="90" height="108" rx="20" fill="#8a6420"/><text x="957" y="532" text-anchor="middle" font-size="58" font-weight="900" fill="#fff">10</text></g>',
             A.get("on", 9999), 950, 510)
    g += pop(f'<g><rect x="912" y="596" width="90" height="108" rx="20" fill="{MAVI}"/><text x="957" y="672" text-anchor="middle" font-size="58" font-weight="900" fill="#fff">9</text></g>',
             A.get("dokuz", 9999), 950, 650)
    g += pop('<g><rect x="110" y="1120" width="860" height="140" rx="40" fill="#2F5737" stroke="#E2B654" stroke-width="7" filter="url(#golge)"/>'
             '<text x="540" y="1180" text-anchor="middle" font-size="40" font-weight="900" fill="#fff">(10 − 9) ÷ 10 = %10</text>'
             '<text x="540" y="1236" text-anchor="middle" font-size="38" font-weight="900" fill="#FFD54F">✅ Tam kıvamında</text></g>', A.get("sonuc", 9999), 540, 1190)
    g += U + ss.rozet(5, 5, KIRMIZI) + dv.baslik("5. ÖLÇ!", KIRMIZI)
    return g, (540, 860, 1.0, 1.02)


def kapak_patinaj(p):
    """Konuya özel kapak: petrol mavisi zemin; çamurda tekeri dönen traktör + sıçrayan çamur; boş mazot göstergesi; büyük dertli Hasan Dayı."""
    g = ('<defs><linearGradient id="kp_z" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#04181d"/><stop offset="1" stop-color="#0e4f5a"/></linearGradient></defs>'
         '<rect width="1080" height="1920" fill="url(#kp_z)"/>'
         + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" opacity=".05"/>' for x, y, r in [(150, 760, 150), (960, 720, 110), (880, 1700, 260)]))
    g += '<path d="M0 1170 Q540 1130 1080 1170 V1300 H0 Z" fill="#5d3b22"/>'
    g += traktor_g(330, 1190, .78, "ktrk")
    for i, (dx, dy, r) in enumerate([(-170, -120, 26), (-230, -190, 20), (-290, -110, 24), (-250, -40, 18), (-320, -200, 16), (-200, -260, 14), (-150, -40, 20)]):
        g += f'<circle cx="{330+dx}" cy="{1190+dy}" r="{r}" fill="#6d4426"/>'
    g += ('<path d="M170 1050 q-40 -20 -70 -10 M180 1010 q-50 -40 -90 -40" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" opacity=".7"/>')
    # boş mazot göstergesi (üst yarım daire; ibre E'de)
    gx, gy = 860, 700
    g += (f'<g><circle cx="{gx}" cy="{gy}" r="112" fill="#fff" stroke="#14281A" stroke-width="8" filter="url(#golge)"/>'
          f'<path d="M{gx-80} {gy+10} A80 80 0 0 1 {gx+80} {gy+10}" stroke="#cfd8dc" stroke-width="16" fill="none"/>'
          f'<path d="M{gx-80} {gy+10} A80 80 0 0 1 {gx-57} {gy-47}" stroke="#e53935" stroke-width="16" fill="none"/>'
          f'<text x="{gx-74}" y="{gy+56}" text-anchor="middle" font-size="34" font-weight="900" fill="#e53935">E</text>'
          f'<text x="{gx+74}" y="{gy+56}" text-anchor="middle" font-size="34" font-weight="900" fill="#14281A">F</text>'
          f'<text x="{gx}" y="{gy+84}" text-anchor="middle" font-size="40">⛽</text>'
          f'<g transform="rotate(-78 {gx} {gy+10})"><path d="M{gx-7} {gy+10} L{gx} {gy-66} L{gx+7} {gy+10} Z" fill="#e53935"/></g>'
          f'<circle cx="{gx}" cy="{gy+10}" r="12" fill="#14281A"/></g>')
    g += dv.kisi(850, 2000, .95, "kasketli", "bel", "endise", "kisi-dayi")
    return g


dv.KAPAK_GORSEL["patinaj"] = kapak_patinaj

dv.SAHNELER.update({"ptdayi": s_ptdayi, "ptsoru": s_ptsoru, "ptkayma": s_ptkayma, "ptfazla": s_ptfazla, "ptbasinc": s_ptbasinc,
                    "ptkaydet": s_ptkaydet, "ptagirlik": s_ptagirlik, "ptolc": s_ptolc})
dv.ANIM_EK.update({
    "ptdayi": lambda p, kt, n: {"kanca": 6},
    "ptsoru": lambda p, kt, n: {"mazot": _kt(kt, "mazotu", 10) - 3, "bes": _kt(kt, "beş", 60) - 3, "besinci": _kt(kt, "beşincisini", 90) - 3},
    "ptkayma": lambda p, kt, n: {"iki": _kt(kt, "iki", 60) - 3, "dort": _kt(kt, "dört", 120) - 3, "hic": _kt(kt, "hiç", 200) - 3,
                                 "mazot": _kt(kt, "mazot", 260) - 3, "sikis": _kt(kt, "sıkıştırır", 300) - 3,
                                 "n1": _kt(kt, "yüzde", 70), "n2": _kt(kt, "dört", 120), "n3": _kt(kt, "hiç", 200)},
    "ptfazla": lambda p, kt, n: {"gecerse": _kt(kt, "geçerse", 40) - 3, "bosa": _kt(kt, "boşa", 70) - 3, "mazot": _kt(kt, "mazot", 100) - 3,
                                 "zaman": _kt(kt, "zaman", 120) - 3, "asan": _kt(kt, "aşan", 160) - 3},
    "ptbasinc": lambda p, kt, n: {"yuzey": _kt(kt, "yüzeyle", 80) - 3, "goz": _kt(kt, "göz", 140) - 3, "kilavuz": _kt(kt, "kılavuzundaki", 170) - 3},
    "ptkaydet": lambda p, kt, n: {"kaydet": _kt(kt, "kaydet", 8) - 2, "gonder": _kt(kt, "gönder", 80) - 3},
    "ptagirlik": lambda p, kt, n: {"ekle": _kt(kt, "ekle", 60) - 3, "demir": _kt(kt, "demir", 80) - 3, "su": _kt(kt, "su", 100) - 3,
                                   "alt": _kt(kt, "altında", 140) - 3, "kirk": _kt(kt, "kırkı", 200) - 3, "esit": _kt(kt, "eşit", 230) - 3, "dis": _kt(kt, "dişi", 260) - 3},
    "ptolc": lambda p, kt, n: {"tebesir": _kt(kt, "tebeşirle", 60) - 3, "mesafe": _kt(kt, "mesafe", 120) - 3, "toprakta": _kt(kt, "topraktayken", 140) - 3,
                               "kalkik": _kt(kt, "kalkıkken", 200) - 3, "on": _kt(kt, "on", 280) - 3, "dokuz": _kt(kt, "dokuz", 300) - 3,
                               "sonuc": _kt(kt, "kıvamında", 340) - 10},
})
dv.JS_EK += r"""
function camurlar(el,t){ $$('.camur',el).forEach(c=>{ const x=+c.dataset.x, y=+c.dataset.y, i=+c.dataset.i, s=+c.dataset.s;
  const q=((t*0.06+i*0.137)%1); const dx=-(60+i*9)*q*2.2*s, dy=-(180+i*12)*q*s + 260*q*q*s;
  c.setAttribute('cx',(x+dx).toFixed(1)); c.setAttribute('cy',(y+dy).toFixed(1)); c.setAttribute('opacity',(q<0.9?0.9:0).toFixed(2)); }); }
function ibreler(el,t){ const A=JSON.parse(el.dataset.a||'{}'); const k=[[0,0],[A.n1??70,12],[A.n2??120,10],[A.n3??200,2]];
  let v=0; for(let j=1;j<k.length;j++){ if(t>=k[j][0]){ const q=Math.min(1,(t-k[j][0])/12); v=k[j-1][1]+(k[j][1]-k[j-1][1])*ease(q);} }
  const g=$('.ibre',el); if(g){ const a=-90+v*6+Math.sin(t*0.5)*0.8; g.setAttribute('transform',`rotate(${a.toFixed(2)} ${g.dataset.cx} ${g.dataset.cy})`);} }
Object.assign(SAHNE,{
 ptdayi(el,t){ clouds(el,t); sallan(el,t); balon(el,t); poplar(el,t); wheels(el,t,14); camurlar(el,t); },
 ptsoru(el,t){ clouds(el,t); poplar(el,t); },
 ptkayma(el,t){ bslk(el,t); poplar(el,t); ibreler(el,t); },
 ptfazla(el,t){ clouds(el,t); bslk(el,t); poplar(el,t); wheels(el,t,16); camurlar(el,t); },
 ptbasinc(el,t){ bslk(el,t); poplar(el,t); },
 ptkaydet(el,t){ SAHNE.skaydet(el,t); },
 ptagirlik(el,t){ bslk(el,t); poplar(el,t); },
 ptolc(el,t){ bslk(el,t); poplar(el,t); wheels(el,t,3); },
});
"""
