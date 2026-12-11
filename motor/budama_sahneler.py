"""Dayı Soruyor #20 — Budama artığı: "Budama bitti, asıl hata şimdi başlıyor" (kullanıcı onayı 11.12.2026).
  bddayi    dayı + bahçe kenarında dal yığını; kanca + balon
  bdsoru    usta: asıl hata şimdi; 4 konu ikonu (4.'sü gizli ❓)
  bdyigin   1. YIĞINI BEKLETME: dal yığını + böcek/mantar; tarım müdürlüğü uyarısı (barınak)
  bdhasta   2. HASTALIKLI DALI AYIR: sağlam / hastalıklı dal; uzaklaştır-imha, toprağa serme; aletleri dezenfekte et
  bdkaydet  skaydet + "bahçesi olan komşuna gönder"
  bdyakma   3. YAKMAK DA BIRAKMAK DA KAYIP: yanan yığın / bırakılan yığın; çevre kirliliği + hastalık-zararlı artışı
  bdparcala 4. PARÇALA, TOPRAĞA VER: traktör + dal sap parçalama makinesi; Antalya portakal bahçesi araştırması (2. yıl organik madde + besin ↑; diskaro: su ↑)
  bdurun    sitedeki iki ürün: sıfır 135.000 TL / sıfır ayarında 2. el 110.000 TL + rozetler
Kapak: kapak_budama (mürdüm zemin, dev dal yığını + içinden bakan böcek gözleri + mantar, budanmış ağaç, büyük Hasan Dayı).
Kaynaklar: Erzincan İl Tarım ve Orman Müd. "Meyve ağaçlarında budama" (budama artıkları ve bahçe kenarındaki çalılıklar hastalık ve zararlıların en iyi barınak yeri),
TOB badem dal kanseri talimatı / Iğdır Üni. ilaçlama programı (hastalıklı kısımlar bahçeden uzaklaştırılmalı, imha), Ankara Üni. budama ders notu (aletler dezenfekte edilmezse
hastalık ağaçtan ağaca bulaşır), Dergipark (bağ-bahçe artıklarının bırakılması/yakılması çevre kirliliği + hastalık-zararlı artışı; dal parçalama makineleri),
Batı Akdeniz TAE Antalya portakal bahçesi (kuyruk milinden hareketli parçalayıcı + diskaro/freze; 2. yıl OM, KDK, N, P, K artışı; diskaro ile yarayışlı su artışı).
Sahne içeriği y <= 1270.
"""
import math
import dayi_video as dv
import dayi
import arka
import cizim
import soguk_sahneler as ss
from toprak_sahneler import pop, hap, zemin_krem, _kt, emo
from marka_sahneler import _uri

U = "<!--UST-->"
YESIL, KIRMIZI, KOYU, ALTIN, MAVI = "#2F5737", "#c62828", "#14281A", "#E2B654", "#1565c0"


# ------------------------------------------------------------------ çizimler
def _rnd(i, a=1.0):
    return (math.sin(i * 12.9898) * 43758.5453) % 1 * a


def yigin(cx, cy, w, h, n=60, renk=("#6d4c41", "#5d4037", "#8d6e63", "#4e342e")):
    """Dal yığını; (cx,cy) taban ortası, w genişlik, h yükseklik."""
    g = f'<g><ellipse cx="{cx}" cy="{cy}" rx="{w/2+10}" ry="18" fill="#000" opacity=".18"/>'
    for i in range(n):
        t = _rnd(i + 1)
        yy = cy - _rnd(i + 7) * h * (1 - abs(t - .5) * 1.2)
        xx = cx - w / 2 + t * w
        L = 60 + _rnd(i + 3) * 120
        a = -40 + _rnd(i + 5) * 80
        dx, dy = L / 2 * math.cos(math.radians(a)), L / 2 * math.sin(math.radians(a))
        c = renk[i % len(renk)]
        g += f'<path d="M{xx-dx:.0f} {yy-dy:.0f} L{xx+dx:.0f} {yy+dy:.0f}" stroke="{c}" stroke-width="{6+_rnd(i+9)*6:.0f}" stroke-linecap="round"/>'
        if i % 3 == 0:
            g += f'<path d="M{xx:.0f} {yy:.0f} l{14+_rnd(i)*16:.0f} -{18+_rnd(i+2)*14:.0f}" stroke="{c}" stroke-width="4" stroke-linecap="round"/>'
    return g + '</g>'


def gozler(cx, cy, s=1.0, cls=""):
    return (f'<g class="{cls}" transform="translate({cx} {cy}) scale({s})"><ellipse cx="-14" cy="0" rx="11" ry="14" fill="#fff59d"/><ellipse cx="14" cy="0" rx="11" ry="14" fill="#fff59d"/>'
            '<circle cx="-12" cy="3" r="5" fill="#212121"/><circle cx="16" cy="3" r="5" fill="#212121"/></g>')


def mantar(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-7" y="-26" width="14" height="26" rx="5" fill="#efebe9"/>'
            '<path d="M-26 -22 Q0 -56 26 -22 Z" fill="#c62828"/><circle cx="-8" cy="-34" r="4" fill="#fff"/><circle cx="9" cy="-30" r="3" fill="#fff"/></g>')


def dal(x1, y1, x2, y2, hasta=False, w=22):
    g = (f'<g><path d="M{x1} {y1} L{x2} {y2}" stroke="#795548" stroke-width="{w}" stroke-linecap="round"/>'
         f'<path d="M{x1} {y1} L{x2} {y2}" stroke="#a1887f" stroke-width="{w*0.3:.0f}" stroke-linecap="round" opacity=".5" transform="translate(0 -{w*0.2:.0f})"/>')
    for k in range(3):
        t = 0.25 + k * 0.25
        bx, by = x1 + (x2 - x1) * t, y1 + (y2 - y1) * t
        g += f'<path d="M{bx:.0f} {by:.0f} l{18 if k % 2 else -10} -{50 - k*8}" stroke="#795548" stroke-width="{w*0.45:.0f}" stroke-linecap="round"/>'
        if not hasta:
            g += f'<ellipse cx="{bx + (18 if k % 2 else -10):.0f}" cy="{by - (50 - k*8):.0f}" rx="9" ry="13" fill="#7cb342"/>'
    if hasta:
        for k in range(4):
            t = 0.15 + k * 0.22
            bx, by = x1 + (x2 - x1) * t, y1 + (y2 - y1) * t
            g += (f'<ellipse cx="{bx:.0f}" cy="{by:.0f}" rx="{w*0.75:.0f}" ry="{w*0.5:.0f}" fill="#3e2723"/>'
                  f'<circle cx="{bx+6:.0f}" cy="{by+w*0.5:.0f}" r="5" fill="#ff8f00"/>')
    return g + '</g>'


def ates(cx, cy, s=1.0):
    return (f'<g class="ates" data-x="{cx}" data-y="{cy}" transform="translate({cx} {cy}) scale({s})">'
            '<path d="M-60 0 Q-70 -80 -20 -130 Q-24 -70 10 -60 Q0 -120 40 -170 Q50 -90 70 -60 Q80 -30 60 0 Z" fill="#ff7043"/>'
            '<path d="M-30 0 Q-34 -50 -4 -80 Q0 -40 20 -40 Q24 -70 40 -90 Q50 -40 36 0 Z" fill="#ffca28"/></g>')


def duman(cx, cy):
    return "".join(f'<circle class="dmn" data-x="{cx}" data-y="{cy}" data-i="{i}" r="{26+i*6}" fill="#9e9e9e" opacity="0"/>' for i in range(6))


def bocekler(cx, cy, n=5, cls="bcl"):
    return "".join(f'<g class="{cls}" data-x="{cx + _rnd(i+11)*260-130:.0f}" data-y="{cy - _rnd(i+13)*120:.0f}" data-i="{i}">'
                   f'<ellipse cx="0" cy="0" rx="14" ry="10" fill="#33691e"/><circle cx="12" cy="-2" r="6" fill="#1b5e20"/>'
                   '<path d="M-6 6 l-6 8 M0 8 l0 9 M6 6 l6 8" stroke="#1b5e20" stroke-width="3"/></g>' for i in range(n))


def parcalayici(s=1.0):
    """Arkaya asılan dal sap parçalama makinesi (yandan); yerel (0,0) = askı noktası, makine solda."""
    return (f'<g transform="scale({s})">'
            '<path d="M-360 -200 H-60 Q-30 -200 -30 -170 V-40 H-360 Z" fill="#c62828" stroke="#7f0000" stroke-width="6"/>'
            '<path d="M-360 -200 H-60 Q-30 -200 -30 -170 V-160 H-360 Z" fill="#212121"/>'
            '<rect x="-335" y="-140" width="270" height="40" rx="10" fill="#e53935"/>'
            '<text x="-200" y="-110" text-anchor="middle" font-size="30" font-weight="900" fill="#fff">PARÇALAMA</text>'
            '<path d="M-360 -40 H-30 V-20 H-360 Z" fill="#424242"/>'
            '<circle cx="-330" cy="-36" r="36" fill="#455a64" stroke="#263238" stroke-width="6"/>'
            '<path d="M-30 -150 L40 -120 M-30 -70 L40 -60" stroke="#37474f" stroke-width="14" stroke-linecap="round"/>'
            '<path d="M-40 -180 Q20 -190 60 -135" stroke="#9e9e9e" stroke-width="10" fill="none" stroke-dasharray="20 8"/>'
            '</g>')


def tr_parca(X, Y, S):
    """Traktör (sağa bakar) + arkasında parçalayıcı; X,Y = traktör arka teker zemin teması."""
    g = f'<g transform="translate({X} {Y}) scale({S})">'
    g += f'<g transform="translate(-235 0)">{parcalayici(1.0)}</g>'
    g += cizim.traktor("normal")
    return g + '</g>'


def _urun_kart(x, y, w, foto, ad, fiyat, ikinci, A, t):
    g = (f'<g><defs><clipPath id="uk{x}"><rect x="{x+16}" y="{y+16}" width="{w-32}" height="300" rx="22"/></clipPath></defs>'
         f'<rect x="{x}" y="{y}" width="{w}" height="560" rx="34" fill="#fff" stroke="{YESIL}" stroke-width="6" filter="url(#golge)"/>'
         f'<g clip-path="url(#uk{x})"><image href="{_uri(foto)}" x="{x+16}" y="{y+16}" width="{w-32}" height="300" preserveAspectRatio="xMidYMid slice"/></g>'
         f'<rect x="{x+26}" y="{y+26}" width="{170 if ikinci else 110}" height="52" rx="26" fill="{"#8a6420" if ikinci else YESIL}"/>'
         f'<text x="{x+26+(85 if ikinci else 55)}" y="{y+62}" text-anchor="middle" font-size="30" font-weight="900" fill="#fff">{"2. EL" if ikinci else "SIFIR"}</text>'
         f'<text x="{x+w/2}" y="{y+372}" text-anchor="middle" font-size="34" font-weight="900" fill="#14281A">{ad}</text>'
         f'<rect x="{x+40}" y="{y+398}" width="{w-80}" height="76" rx="38" fill="{ALTIN}"/>'
         f'<text x="{x+w/2}" y="{y+450}" text-anchor="middle" font-size="46" font-weight="900" fill="#14281A">{f"{fiyat:,}".replace(",", ".")} TL</text>')
    perks = ["💳 Taksit", "🔄 Takas"] if ikinci else ["🏦 5 yıl kredi", "💳 Taksit", "🔄 Takas"]
    g += f'<text x="{x+w/2}" y="{y+525}" text-anchor="middle" font-size="24" font-weight="900" fill="{YESIL}">{" · ".join(perks)}</text></g>'
    return pop(g, t, x + w / 2, y + 280)


# ------------------------------------------------------------------ sahneler
def s_bddayi(p):
    A = p.get("_a", {})
    g = arka.manzara()
    g += yigin(790, 1150, 440, 230, 70)
    g += gozler(700, 1080, .8, "goz") + gozler(860, 1110, .7, "goz")
    g += dv.kisi(260, 2050, 1.42, "kasketli", "bel", "mutlu", "kisi-dayi")
    g += U
    if p.get("kanca"):
        g += pop(hap(540, 196, p["kanca"], KIRMIZI, "#fff", 34), A.get("kanca", 6), 540, 196)
    g += '<g class="balon" data-x="540" data-y="420">' + dayi.balon(70, 250, 940, 300, p.get("balon", ["?"]), 300, 640, 52) + '</g>'
    return g, (400, 900, 1.0, 1.08)


DORT = [("🪵", "Yığın"), ("🦠", "Hastalıklı dal"), ("🔥", "Yakmak"), ("❓", "Dördüncüsü?")]


def s_bdsoru(p):
    A = p.get("_a", {})
    g = arka.manzara()
    g += dv.kisi(150, 1960, .92, "kasketli", "bel", "endise", "kisi-dayi")
    g += dv.kisi(915, 1980, .98, "genc", "isaret", "mutlu", "kisi-usta")
    g += U + pop('<g><rect x="110" y="430" width="860" height="130" rx="65" fill="#fff" stroke="#c62828" stroke-width="7" filter="url(#golge)"/>'
                 '<text x="540" y="516" text-anchor="middle" font-size="50" font-weight="900" fill="#c62828">⚠️ Asıl hata şimdi başlıyor</text></g>', A.get("asil", 9999), 540, 495)
    for i, (e, ad) in enumerate(DORT):
        x = 165 + i * 250
        son = i == 3
        g += pop(f'<g><circle cx="{x}" cy="690" r="74" fill="{KIRMIZI if son else YESIL}" stroke="{ALTIN}" stroke-width="6" filter="url(#golge)"/>'
                 f'<text x="{x}" y="714" text-anchor="middle" font-size="64">{e}</text>'
                 f'<text x="{x}" y="806" text-anchor="middle" font-size="30" font-weight="900" fill="#14281A">{ad}</text></g>', A.get("dort", 9999) + i * 6, x, 690)
    g += pop(hap(540, 890, "⭐ 4.'yü bilen dalı bir daha yakmaz", KOYU, "#FFD54F", 36), A.get("bilen", 9999), 540, 890)
    return g, (540, 900, 1.0, 1.05)


def s_bdyigin(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += '<rect x="70" y="900" width="940" height="60" rx="20" fill="#8d6e4a"/>'
    g += yigin(540, 905, 640, 330, 90)
    g += pop(bocekler(540, 820, 6) + mantar(300, 905, 1.3) + mantar(790, 905, 1.1) + mantar(700, 905, .8)
             + gozler(470, 760, 1.0) + gozler(640, 790, .9), A.get("barinak", 9999), 540, 780)
    g += pop(hap(560, 528, "❌ Bahçe kenarında bekletme", KIRMIZI, "#fff", 38), A.get("bekletme", 9999), 560, 528)
    g += pop(hap(540, 1040, "🏛️ Tarım müdürlüğü uyarıyor", KOYU, "#fff", 34), A.get("tarim", 9999), 540, 1040)
    g += pop('<g><rect x="100" y="1110" width="880" height="140" rx="40" fill="#fff" stroke="#c62828" stroke-width="7" filter="url(#golge)"/>'
             '<text x="540" y="1170" text-anchor="middle" font-size="40" font-weight="900" fill="#14281A">🐛 Hastalık ve zararlıların</text>'
             '<text x="540" y="1226" text-anchor="middle" font-size="40" font-weight="900" fill="#c62828">en iyi barınağı 🏠</text></g>', A.get("barinak", 9999), 540, 1180)
    g += U + ss.rozet(1, 4, KIRMIZI) + dv.baslik("1. YIĞINI BEKLETME", YESIL)
    return g, (540, 860, 1.0, 1.02)


def s_bdhasta(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += '<rect x="80" y="520" width="440" height="330" rx="30" fill="#fff" stroke="#43a047" stroke-width="6" filter="url(#golge)"/>'
    g += '<rect x="560" y="520" width="440" height="330" rx="30" fill="#fff" stroke="#c62828" stroke-width="6" filter="url(#golge)"/>'
    g += dal(130, 780, 470, 640) + dal(610, 780, 950, 640, True)
    g += hap(300, 520, "✅ SAĞLAM", YESIL, "#fff", 32) + hap(780, 520, "❌ HASTALIKLI", KIRMIZI, "#fff", 32)
    g += pop(hap(540, 930, "🚫 Bahçeden uzaklaştır, imha et", KIRMIZI, "#fff", 36), A.get("uzak", 9999), 540, 930)
    g += pop(hap(540, 1030, "❌ Parçalayıp toprağa serme", KOYU, "#FFD54F", 36), A.get("serme", 9999), 540, 1030)
    g += pop('<g><rect x="100" y="1100" width="880" height="150" rx="40" fill="#e3f2fd" stroke="#1565c0" stroke-width="7" filter="url(#golge)"/>'
             '<text x="200" y="1200" text-anchor="middle" font-size="72">✂️</text><text x="300" y="1200" text-anchor="middle" font-size="64">🧴</text>'
             '<text x="380" y="1162" font-size="38" font-weight="900" fill="#14281A">Makası, testereyi</text>'
             '<text x="380" y="1216" font-size="38" font-weight="900" fill="#1565c0">dezenfekte et</text></g>', A.get("dezenfekte", 9999), 540, 1175)
    g += pop(hap(780, 445, "🌳 ➜ 🌳 Ağaçtan ağaca geçer", MAVI, "#fff", 30), A.get("agac", 9999), 780, 445)
    g += U + ss.rozet(2, 4, KIRMIZI) + dv.baslik("2. HASTALIKLI DALI AYIR", YESIL)
    return g, (540, 860, 1.0, 1.02)


def s_bdkaydet(p):
    g, kam = ss.s_skaydet(p)
    A = p.get("_a", {})
    g += pop(hap(450, 470, "📤 Bahçesi olan komşuna gönder!", MAVI, "#fff", 34), A.get("gonder", 9999), 450, 470)
    return g, kam


def s_bdyakma(p):
    A = p.get("_a", {})
    g = zemin_krem()
    for x0, ad, renk in [(80, "🔥 YAKMAK", KIRMIZI), (560, "🪵 ÖYLECE BIRAKMAK", "#8a6420")]:
        g += f'<rect x="{x0}" y="560" width="440" height="420" rx="30" fill="#e8f5e9" stroke="{renk}" stroke-width="6" filter="url(#golge)"/>'
        g += f'<rect x="{x0}" y="900" width="440" height="80" rx="0" fill="#8d6e4a"/>'
        g += hap(x0 + 220, 560, ad, renk, "#fff", 30)
    g += yigin(300, 905, 300, 140, 40, ("#4e342e", "#3e2723", "#5d4037")) + ates(300, 900, 1.15) + duman(300, 740)
    g += yigin(780, 905, 300, 160, 45) + bocekler(780, 860, 4, "bcl")
    g += pop(hap(540, 470, "📚 Araştırmalara göre", KOYU, "#fff", 34), A.get("arastirma", 9999), 540, 470)
    g += pop(hap(540, 1080, "🌫️ Çevreyi kirletir", "#616161", "#fff", 38), A.get("kirlet", 9999), 540, 1080)
    g += pop(hap(540, 1200, "🦠 Hastalık ve zararlı artar", KIRMIZI, "#fff", 38), A.get("hastalik", 9999), 540, 1200)
    g += U + ss.rozet(3, 4, "#b8860b") + dv.baslik("3. YAKMAK DA BIRAKMAK DA KAYIP", YESIL, fs=48)
    return g, (540, 860, 1.0, 1.02)


def s_bdparcala(p):
    A = p.get("_a", {})
    g = zemin_krem()
    Y = 870
    g += f'<rect x="70" y="{Y}" width="940" height="50" rx="16" fill="#8d6e4a"/>'
    # önde dal sırası (traktörün sağı), arkada talaş (solda)
    g += "".join(f'<path d="M{760+k*60} {Y-6} l{40} -{8 + (k % 2) * 6}" stroke="#6d4c41" stroke-width="9" stroke-linecap="round"/>' for k in range(4))
    g += "".join(f'<circle cx="{100 + (k*37) % 230}" cy="{Y-4-(k*13) % 14}" r="{4 + k % 3}" fill="{["#a1887f", "#d7ccc8", "#8d6e63"][k % 3]}"/>' for k in range(26))
    g += tr_parca(560, Y, .5)
    g += pop(hap(560, 528, "♻️ Sağlam dal = toprağın yemeği", YESIL, "#fff", 36), A.get("parcala", 9999), 560, 528)
    g += pop(hap(540, 985, "🍊 Antalya · portakal bahçesi · 2 yıl", "#ef6c00", "#fff", 32), A.get("arastirma", 9999), 540, 985)
    g += pop('<g><rect x="100" y="1040" width="880" height="125" rx="36" fill="#fff" stroke="#2F5737" stroke-width="7" filter="url(#golge)"/>'
             '<text x="540" y="1092" text-anchor="middle" font-size="36" font-weight="900" fill="#14281A">2. yılda toprağın</text>'
             '<text x="540" y="1143" text-anchor="middle" font-size="38" font-weight="900" fill="#2F5737">organik maddesi ⬆️ · besini ⬆️</text></g>', A.get("organik", 9999), 540, 1075)
    g += pop(hap(540, 1228, "💧 Diskaroyla: toprağın tuttuğu su ⬆️", MAVI, "#fff", 34), A.get("su", 9999), 540, 1228)
    g += U + ss.rozet(4, 4, KIRMIZI) + dv.baslik("4. PARÇALA, TOPRAĞA VER", YESIL)
    return g, (540, 860, 1.0, 1.02)


def s_bdurun(p):
    """Tek büyük ürün kartı (kullanıcı 11.12.2026: 2. eli kaldır, "135.000 TL'den başlayan fiyatlarla")."""
    A = p.get("_a", {})
    g = zemin_krem()
    x, y, w, h = 70, 375, 940, 862
    kg = (f'<defs><clipPath id="ukbuyuk"><rect x="{x+18}" y="{y+18}" width="{w-36}" height="470" rx="26"/></clipPath></defs>'
          f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="38" fill="#fff" stroke="{YESIL}" stroke-width="7" filter="url(#golge)"/>'
          f'<g clip-path="url(#ukbuyuk)"><image href="{_uri(p["foto1"])}" x="{x+18}" y="{y+18}" width="{w-36}" height="470" preserveAspectRatio="xMidYMid slice"/></g>'
          f'<rect x="{x+34}" y="{y+34}" width="150" height="62" rx="31" fill="{YESIL}"/>'
          f'<text x="{x+109}" y="{y+76}" text-anchor="middle" font-size="36" font-weight="900" fill="#fff">SIFIR</text>'
          f'<text x="540" y="{y+560}" text-anchor="middle" font-size="50" font-weight="900" fill="#14281A">Dal Sap Parçalama Makineleri</text>'
          f'<rect x="230" y="{y+590}" width="620" height="100" rx="50" fill="{ALTIN}"/>'
          f'<text x="540" y="{y+661}" text-anchor="middle" font-size="64" font-weight="900" fill="#14281A">135.000 TL\'den</text>'
          f'<rect x="150" y="{y+710}" width="780" height="72" rx="20" fill="{KIRMIZI}"/>'
          f'<text x="540" y="{y+760}" text-anchor="middle" font-size="44" font-weight="900" fill="#fff">BAŞLAYAN FİYATLARLA</text>'
          f'<text x="540" y="{y+838}" text-anchor="middle" font-size="34" font-weight="900" fill="{YESIL}">🏦 5 yıl kredi · 💳 Taksit · 🔄 Takas</text>')
    g += pop(kg, A.get("sifir", 6), 540, y + h / 2)
    g += U + dv.baslik("DAL SAP PARÇALAMA", YESIL)
    return g, (540, 860, 1.0, 1.02)


def kapak_budama(p):
    """Konuya özel kapak: mürdüm zemin; bahçe kenarında dev dal yığını, içinden bakan böcek gözleri + mantar; budanmış ağaç; büyük dertli Hasan Dayı."""
    g = ('<defs><linearGradient id="kb_z" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c0d1f"/><stop offset="1" stop-color="#55305c"/></linearGradient></defs>'
         '<rect width="1080" height="1920" fill="url(#kb_z)"/>'
         + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" opacity=".05"/>' for x, y, r in [(150, 760, 150), (960, 720, 110), (880, 1700, 260)]))
    g += '<path d="M0 1190 Q540 1160 1080 1190 V1300 H0 Z" fill="#4e342e"/>'
    # budanmış ağaç (arka)
    g += ('<g transform="translate(860 1190)"><path d="M-18 0 L-12 -260 L12 -260 L18 0 Z" fill="#5d4037"/>'
          '<path d="M0 -240 L-90 -380 M0 -240 L80 -390 M-2 -300 L-30 -420 M4 -300 L40 -430" stroke="#5d4037" stroke-width="16" stroke-linecap="round"/></g>')
    g += yigin(400, 1195, 700, 420, 120)
    g += gozler(300, 1060, 1.3) + gozler(480, 1000, 1.1) + gozler(560, 1110, 1.2) + gozler(220, 1130, .9)
    g += mantar(150, 1195, 1.6) + mantar(640, 1195, 1.3)
    g += dv.kisi(850, 2000, .95, "kasketli", "bel", "endise", "kisi-dayi")
    return g


dv.KAPAK_GORSEL["budama"] = kapak_budama

dv.SAHNELER.update({"bddayi": s_bddayi, "bdsoru": s_bdsoru, "bdyigin": s_bdyigin, "bdhasta": s_bdhasta, "bdkaydet": s_bdkaydet,
                    "bdyakma": s_bdyakma, "bdparcala": s_bdparcala, "bdurun": s_bdurun})
dv.ANIM_EK.update({
    "bddayi": lambda p, kt, n: {"kanca": 6},
    "bdsoru": lambda p, kt, n: {"asil": _kt(kt, "asıl", 20) - 3, "dort": _kt(kt, "dört", 60) - 3, "bilen": _kt(kt, "dördüncüsünü", 90) - 3},
    "bdyigin": lambda p, kt, n: {"bekletme": _kt(kt, "bekletme", 40) - 3, "tarim": _kt(kt, "tarım", 80) - 3, "barinak": _kt(kt, "hastalık", 140) - 3},
    "bdhasta": lambda p, kt, n: {"uzak": _kt(kt, "uzaklaştırılıp", 100) - 3, "serme": _kt(kt, "parçalayıp", 140) - 3,
                                 "dezenfekte": _kt(kt, "dezenfekte", 220) - 3, "agac": _kt(kt, "ağaçtan", 260) - 3},
    "bdkaydet": lambda p, kt, n: {"kaydet": _kt(kt, "kaydet", 8) - 2, "gonder": _kt(kt, "gönder", 80) - 3},
    "bdyakma": lambda p, kt, n: {"arastirma": _kt(kt, "araştırmalara", 20) - 3, "kirlet": _kt(kt, "kirletiyor", 120) - 3, "hastalik": _kt(kt, "hastalık", 150) - 3},
    "bdparcala": lambda p, kt, n: {"parcala": _kt(kt, "parçala", 30) - 3, "arastirma": _kt(kt, "antalya", 80) - 3,
                                   "organik": _kt(kt, "organik", 200) - 3, "su": _kt(kt, "su", 300) - 3},
    "bdurun": lambda p, kt, n: {"sifir": 6},
})
dv.JS_EK += r"""
function dumanlar(el,t){ $$('.dmn',el).forEach(c=>{ const x=+c.dataset.x, y=+c.dataset.y, i=+c.dataset.i; const q=((t*0.02+i/6)%1);
  c.setAttribute('cx',(x+Math.sin(q*6+i)*30).toFixed(1)); c.setAttribute('cy',(y-q*240).toFixed(1)); c.setAttribute('opacity',(0.5*(1-q)).toFixed(2)); }); }
function bocekle(el,t){ $$('.bcl',el).forEach(b=>{ const x=+b.dataset.x, y=+b.dataset.y, i=+b.dataset.i;
  b.setAttribute('transform',`translate(${(x+Math.sin(t*0.08+i)*24).toFixed(1)} ${(y+Math.cos(t*0.1+i*2)*10).toFixed(1)})`); }); }
function alevler(el,t){ $$('.ates',el).forEach(a=>{ const x=+a.dataset.x, y=+a.dataset.y; const s=1.15*(1+Math.sin(t*0.5)*0.05);
  a.setAttribute('transform',`translate(${x} ${y}) scale(${s.toFixed(3)} ${(s*(1+Math.sin(t*0.7)*0.06)).toFixed(3)})`); }); }
function kirp(el,t){ $$('.goz',el).forEach((g,i)=>{ const k=((t+i*17)%70)<4?0.15:1; const tr=g.getAttribute('transform').replace(/ scale\([^)]*\)$/,'');
  if(!g.dataset.s) g.dataset.s=g.getAttribute('transform').match(/scale\(([^)]*)\)/)[1]; const s=+g.dataset.s; g.setAttribute('transform',`${tr} scale(${s} ${(s*k).toFixed(3)})`); }); }
Object.assign(SAHNE,{
 bddayi(el,t){ clouds(el,t); sallan(el,t); balon(el,t); poplar(el,t); kirp(el,t); },
 bdsoru(el,t){ clouds(el,t); poplar(el,t); },
 bdyigin(el,t){ bslk(el,t); poplar(el,t); bocekle(el,t); },
 bdhasta(el,t){ bslk(el,t); poplar(el,t); },
 bdkaydet(el,t){ SAHNE.skaydet(el,t); },
 bdyakma(el,t){ bslk(el,t); poplar(el,t); bocekle(el,t); alevler(el,t); dumanlar(el,t); },
 bdparcala(el,t){ bslk(el,t); poplar(el,t); wheels(el,t,2); },
 bdurun(el,t){ bslk(el,t); poplar(el,t); },
});
"""
