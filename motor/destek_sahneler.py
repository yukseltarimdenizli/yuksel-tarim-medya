"""Dayı Soruyor #22 — Mazot-gübre desteği "Temel Destek" oldu; planlı üretim; 2027 katsayısı; para ne zaman yatar; şartlar.
Kullanıcı onayı 17.12.2026 (storyboard). Ürün reklamı YOK, yalnız imza.
  ddayi    dayı + boş mazot bidonu (sallanır); kanca + balon ("Mazot desteği kalkmış!")
  dsoru    usta: kalkmadı, adı değişti; 4 başlık ikonu (4.: para ne zaman yatar?)
  dtemel   1. ADI DEĞİŞTİ: Mazot + Gübre kartları birleşir → TEMEL DESTEK; çubuklar mazot %50, gübre %25 (Bakanlığa göre)
  dplanli  2. LİSTEDEYSEN: TEMEL + PLANLI ÜRETİM; havza listesi (örnek); çubuklar mazot %100, gübre %50
  dhesap   3. DEKARINA NE DÜŞER: katsayı 442 TL/da; buğday-arpa-dane mısır 1.149 TL/da; 100 da = 114.900 TL
  dzaman   4. PARA NE ZAMAN: 2026 ürünü → 2027 baharı (buğday 954 TL/da); 2027 ürünü → 2028 (1.149 TL/da); "2027'de yatmaz"
  dsart    şartlar: ziraat odası kaydı aktif (kullanıcı teyidi), ÇKS 31 Aralık, beyan = tarla, kuru tarımda hububat art arda, havza listesini ilçe tarıma sor
  dkapanis usta el sallar + soru + takip
Kapak: kapak_destek (turkuaz zemin, dev boş mazot bidonu + soru işareti, büyük dertli Hasan Dayı).
Kaynaklar: 8.9.2026 Cumhurbaşkanı Kararı (2027 katsayı 442 TL/da; 2026: 367); Sabah/Bakan Yumaklı (mazot %50, gübre %25; planlıda mazot tamamı, gübre yarısı);
tarimdanhaber/milligazete (buğday-arpa-dane mısır 1.149 TL/da, 100 da 114.900 TL; 2026 üretim yılı 954 TL; 2027 ödemeleri 2028 bütçesinden);
31.10.2026 tebliğ (kuru tarımda arpa, buğday, çavdar, tritikale, yulaf art arda). Sahne içeriği y <= 1270.
"""
import dayi_video as dv
import dayi
import arka
import soguk_sahneler as ss
from toprak_sahneler import pop, hap, zemin_krem, _kt

U = "<!--UST-->"
YESIL, KIRMIZI, KOYU, ALTIN, MAVI = "#2F5737", "#c62828", "#14281A", "#E2B654", "#1565c0"


# ------------------------------------------------------------------ çizimler
def bidon(etiket="MAZOT", renk="#c62828", bos=True):
    """Bidon; (0,0) merkez, ~300x380."""
    g = ('<g><path d="M-130 -150 H60 L130 -80 V170 Q130 190 110 190 H-110 Q-130 190 -130 170 Z" fill="' + renk + '" stroke="#14281A" stroke-width="8" stroke-linejoin="round"/>'
         '<rect x="-110" y="-230" width="120" height="74" rx="18" fill="none" stroke="#14281A" stroke-width="16"/>'
         '<rect x="40" y="-190" width="54" height="70" rx="10" fill="#37474f" stroke="#14281A" stroke-width="6" transform="rotate(40 67 -155)"/>'
         '<path d="M-100 -100 L100 120 M100 -100 L-100 120" stroke="#000" stroke-opacity=".12" stroke-width="18"/>'
         '<rect x="-100" y="-30" width="200" height="74" rx="14" fill="#fff" stroke="#14281A" stroke-width="5"/>'
         f'<text x="0" y="22" text-anchor="middle" font-size="44" font-weight="900" fill="#14281A">{etiket}</text>')
    if bos:
        g += '<text x="0" y="150" text-anchor="middle" font-size="34" font-weight="900" fill="#fff" opacity=".9">BOŞ</text>'
    return g + '</g>'


def cubuk(x, y, w, emo, metin, renk, pct, t, cls="dbar", h=96):
    """Yüzde çubuğu: t anında 0'dan pct'ye dolar (JS .dbar)."""
    return (f'<g><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="#fff" stroke="{renk}" stroke-width="6" filter="url(#golge)"/>'
            f'<rect class="{cls}" data-t="{int(t)}" data-w="{w*pct/100:.0f}" x="{x}" y="{y}" width="0" height="{h}" rx="{h/2}" fill="{renk}" opacity=".28"/>'
            f'<text x="{x+30}" y="{y+h/2+16}" font-size="44">{emo}</text>'
            f'<text x="{x+100}" y="{y+h/2+14}" font-size="38" font-weight="900" fill="#14281A">{metin}</text>'
            f'<text class="dyuzde" data-t="{int(t)}" data-p="{pct}" x="{x+w-24}" y="{y+h/2+18}" text-anchor="end" font-size="52" font-weight="900" fill="{renk}" stroke="#fff" stroke-width="8" paint-order="stroke">%0</text></g>')


def kartb(x, y, w, h, renk, ust, alt, fs=54, emo=""):
    return (f'<g><rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="30" fill="{renk}" stroke="#fff" stroke-width="7" filter="url(#golge)"/>'
            + (f'<text x="{x}" y="{y-h/2+70}" text-anchor="middle" font-size="56">{emo}</text>' if emo else "")
            + f'<text x="{x}" y="{y + (38 if emo else -6)}" text-anchor="middle" font-size="{fs}" font-weight="900" fill="#fff">{ust}</text>'
            + (f'<text x="{x}" y="{y + (84 if emo else 50)}" text-anchor="middle" font-size="{int(fs*.62)}" font-weight="800" fill="#FFD54F">{alt}</text>' if alt else "")
            + '</g>')


def hesap_makinesi(x, y, s=1.0):
    g = (f'<g transform="translate({x} {y}) scale({s})"><rect x="-150" y="-210" width="300" height="420" rx="34" fill="#37474f" stroke="#14281A" stroke-width="7" filter="url(#golge)"/>'
         '<rect x="-120" y="-180" width="240" height="96" rx="12" fill="#c5e1a5"/>'
         '<text class="dsayi" x="105" y="-110" text-anchor="end" font-size="64" font-weight="900" fill="#14281A" font-family="monospace">0</text>')
    for r in range(4):
        for c in range(3):
            g += f'<rect x="{-118 + c*84}" y="{-58 + r*64}" width="68" height="50" rx="10" fill="{"#E2B654" if (r, c) == (3, 2) else "#eceff1"}"/>'
    return g + '</g>'


DORT = [("🏷️", "Yeni adı"), ("📋", "Listedeysen"), ("🧮", "Dekarına ne?"), ("💸", "Ne zaman?")]


# ------------------------------------------------------------------ sahneler
def s_ddayi(p):
    A = p.get("_a", {})
    g = arka.manzara()
    g += f'<g class="dbidon" transform="translate(790 900) scale(.9)">{bidon()}</g>'
    g += dv.kisi(260, 2050, 1.42, "kasketli", "bel", "endise", "kisi-dayi")
    g += U
    if p.get("kanca"):
        g += pop(hap(540, 196, p["kanca"], KIRMIZI, "#fff", 34), A.get("kanca", 6), 540, 196)
    g += '<g class="balon" data-x="540" data-y="420">' + dayi.balon(70, 250, 940, 300, p.get("balon", ["?"]), 300, 640, 52) + '</g>'
    return g, (400, 900, 1.0, 1.08)


def s_dsoru(p):
    A = p.get("_a", {})
    g = arka.manzara()
    g += dv.kisi(150, 1960, .92, "kasketli", "bel", "endise", "kisi-dayi")
    g += dv.kisi(915, 1980, .98, "genc", "isaret", "mutlu", "kisi-usta")
    g += U + pop('<g><rect x="90" y="430" width="900" height="130" rx="65" fill="#fff" stroke="#2F5737" stroke-width="7" filter="url(#golge)"/>'
                 '<text x="540" y="516" text-anchor="middle" font-size="50" font-weight="900" fill="#2F5737">🏷️ Kalkmadı, adı değişti!</text></g>', A.get("cek", 9999), 540, 495)
    for i, (e, ad) in enumerate(DORT):
        x = 165 + i * 250
        son = i == 3
        g += pop(f'<g><circle cx="{x}" cy="690" r="74" fill="{KIRMIZI if son else YESIL}" stroke="{ALTIN}" stroke-width="6" filter="url(#golge)"/>'
                 f'<text x="{x}" y="714" text-anchor="middle" font-size="64">{e}</text>'
                 f'<text x="{x}" y="806" text-anchor="middle" font-size="30" font-weight="900" fill="#14281A">{ad}</text></g>', A.get("dort", 9999) + i * 6, x, 690)
    g += pop(hap(540, 890, "⭐ 4.: Para ne zaman yatar?", KOYU, "#FFD54F", 38), A.get("bilen", 9999), 540, 890)
    return g, (540, 900, 1.0, 1.05)


def s_dtemel(p):
    A = p.get("_a", {})
    g = zemin_krem()
    B = A.get("birles", 9999)
    g += (f'<g class="dbirles" data-t="{B}" data-dx="270" transform="translate(270 640)">'
          + kartb(0, 0, 380, 240, "#6d4c41", "MAZOT", "desteği", 56, "⛽") + '</g>')
    g += (f'<g class="dbirles" data-t="{B}" data-dx="-270" transform="translate(810 640)">'
          + kartb(0, 0, 380, 240, "#00838f", "GÜBRE", "desteği", 56, "🧪") + '</g>')
    g += pop(kartb(540, 640, 700, 250, YESIL, "TEMEL DESTEK", "tek ödeme", 72, "🤝"), B + 10, 540, 640)
    g += pop(hap(540, 840, "📢 Bakanlığa göre karşıladığı:", KOYU, "#fff", 34), A.get("bakan", 9999), 540, 840)
    g += cubuk(110, 920, 860, "⛽", "Mazot masrafının", "#6d4c41", 50, A.get("mazot", 9999))
    g += cubuk(110, 1060, 860, "🧪", "Gübre masrafının", "#00838f", 25, A.get("gubre", 9999))
    g += pop(hap(540, 1215, "Mazot + gübre artık ayrı değil", YESIL, "#fff", 32), A.get("ayri", 9999), 540, 1215)
    g += U + ss.rozet(1, 4, YESIL) + dv.baslik("1. ADI DEĞİŞTİ", YESIL)
    return g, (540, 860, 1.0, 1.02)


def s_dplanli(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += kartb(300, 560, 400, 170, YESIL, "TEMEL", "destek", 52)
    g += pop('<g><circle cx="540" cy="560" r="52" fill="#E2B654" stroke="#fff" stroke-width="6" filter="url(#golge)"/><text x="540" y="590" text-anchor="middle" font-size="80" font-weight="900" fill="#14281A">+</text></g>', A.get("planli", 9999), 540, 560)
    g += pop(kartb(790, 560, 420, 170, MAVI, "PLANLI", "üretim desteği", 52), A.get("planli", 9999) + 6, 790, 560)
    # havza listesi (örnek)
    liste = [("🌾", "Buğday"), ("🌾", "Arpa"), ("🌽", "Dane mısır")]
    kutu = ('<g><rect x="110" y="680" width="860" height="200" rx="26" fill="#fff" stroke="#1565c0" stroke-width="6" filter="url(#golge)"/>'
            '<text x="540" y="732" text-anchor="middle" font-size="34" font-weight="900" fill="#1565c0">📋 Havzanın planlama listesi (örnek)</text>')
    for i, (e, ad) in enumerate(liste):
        x = [140, 400, 620][i]
        cx = x + 64 + len(ad) * 21 + 30
        kutu += (f'<text x="{x}" y="820" font-size="46">{e}</text><text x="{x+64}" y="814" font-size="34" font-weight="900" fill="#14281A">{ad}</text>'
                 f'<circle cx="{cx}" cy="802" r="22" fill="#2F5737"/><path d="M{cx-11} 802 l8 9 l15 -17" stroke="#fff" stroke-width="5" fill="none"/>')
    g += pop(kutu + '</g>', A.get("liste", 9999), 540, 780)
    g += cubuk(110, 930, 860, "⛽", "Mazotun", "#6d4c41", 100, A.get("tamami", 9999))
    g += cubuk(110, 1070, 860, "🧪", "Gübrenin", "#00838f", 50, A.get("yarisi", 9999))
    g += pop(hap(540, 1225, "Listede yoksan yalnız Temel Destek", "#3e2723", "#fff", 30), A.get("yok", 9999), 540, 1225)
    g += U + ss.rozet(2, 4, MAVI) + dv.baslik("2. LİSTEDEYSEN", MAVI)
    return g, (540, 860, 1.0, 1.02)


def s_dhesap(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += f'<g class="dhm" data-t="{A.get("kats", 9999)}" data-n="442">{hesap_makinesi(250, 700, .92)}</g>'
    g += pop('<g><rect x="460" y="520" width="520" height="150" rx="28" fill="#fff" stroke="#2F5737" stroke-width="6" filter="url(#golge)"/>'
             '<text x="720" y="584" text-anchor="middle" font-size="34" font-weight="900" fill="#14281A">2027 katsayısı</text>'
             '<text x="720" y="644" text-anchor="middle" font-size="54" font-weight="900" fill="#2F5737">442 TL/dekar</text></g>', A.get("kats", 9999) + 10, 720, 595)
    g += pop(kartb(720, 810, 520, 200, YESIL, "1.149 TL/da", "temel + planlı toplam", 64, "") +
             '<text x="720" y="740" text-anchor="middle" font-size="30" font-weight="900" fill="#fff">🌾 Buğday · Arpa · Dane mısır</text>', A.get("bin", 9999), 720, 810)
    g += pop('<g><rect x="110" y="1000" width="860" height="200" rx="30" fill="#FFD54F" stroke="#14281A" stroke-width="6" filter="url(#golge)"/>'
             '<text x="180" y="1124" font-size="96">💰</text>'
             '<text x="590" y="1078" text-anchor="middle" font-size="44" font-weight="900" fill="#14281A">100 dekar eken için</text>'
             '<text x="590" y="1160" text-anchor="middle" font-size="74" font-weight="900" fill="#c62828">114.900 TL</text></g>', A.get("yuz", 9999), 540, 1100)
    g += U + ss.rozet(3, 4, "#b8860b") + dv.baslik("3. DEKARINA NE DÜŞER?", YESIL)
    return g, (540, 860, 1.0, 1.02)


def s_dzaman(p):
    A = p.get("_a", {})
    g = zemin_krem()
    # zaman çizgisi
    g += '<line x1="140" y1="600" x2="940" y2="600" stroke="#90a4ae" stroke-width="12" stroke-linecap="round"/>'
    for x, yil in [(200, "2026"), (540, "2027"), (880, "2028")]:
        g += (f'<circle cx="{x}" cy="600" r="70" fill="#fff" stroke="#14281A" stroke-width="8" filter="url(#golge)"/>'
              f'<text x="{x}" y="616" text-anchor="middle" font-size="44" font-weight="900" fill="#14281A">{yil}</text>')
    g += pop('<g><path d="M250 520 Q370 430 490 520" stroke="#2F5737" stroke-width="12" fill="none" stroke-linecap="round"/><path d="M500 532 L468 500 L462 540 Z" fill="#2F5737"/>'
             '<text x="370" y="455" text-anchor="middle" font-size="44">🌾→💰</text></g>', A.get("bahar", 9999), 370, 480)
    g += pop('<g><path d="M590 520 Q710 430 830 520" stroke="#c62828" stroke-width="12" fill="none" stroke-linecap="round"/><path d="M840 532 L808 500 L802 540 Z" fill="#c62828"/>'
             '<text x="710" y="455" text-anchor="middle" font-size="44">🌾→💰</text></g>', A.get("sekiz", 9999), 710, 480)
    kart = lambda y, renk, s1, s2, f2=46: (f'<g><rect x="110" y="{y}" width="860" height="170" rx="30" fill="#fff" stroke="{renk}" stroke-width="7" filter="url(#golge)"/>'
                                    f'<text x="540" y="{y+70}" text-anchor="middle" font-size="40" font-weight="900" fill="#14281A">{s1}</text>'
                                    f'<text x="540" y="{y+134}" text-anchor="middle" font-size="{f2}" font-weight="900" fill="{renk}">{s2}</text></g>')
    g += pop(kart(790, "#c62828", "🌾 2027'de ekeceğin ürünün parası", "💰 2028'de · 1.149 TL/da"), A.get("sekiz", 9999), 540, 875)
    g += pop('<g transform="translate(730 712) rotate(-6) scale(.82)"><rect x="-190" y="-46" width="380" height="92" rx="14" fill="#c62828" stroke="#fff" stroke-width="7" filter="url(#golge)"/>'
             '<text x="0" y="18" text-anchor="middle" font-size="46" font-weight="900" fill="#fff">2027\'de YATMAZ</text></g>', A.get("yatmaz", 9999), 730, 712)
    g += pop(kart(990, "#2F5737", "🌾 2026'da ektiğinin parası", "💰 2027 baharında · buğdayda 954 TL/da", 38), A.get("bahar", 9999), 540, 1075)
    g += pop(hap(540, 1230, "⚠️ En çok karıştırılan nokta", KIRMIZI, "#fff", 34), A.get("karis", 9999), 540, 1205)
    g += U + ss.rozet(4, 4, KIRMIZI) + dv.baslik("4. PARA NE ZAMAN YATAR?", KIRMIZI)
    return g, (540, 860, 1.0, 1.02)


SART = [("🏛️", "Ziraat Odası kaydın aktif", "oda"), ("⏳", "ÇKS: 31 Aralık'a kadar", "cks"), ("📄", "Kâğıttaki ürün = tarladaki", "beyan"),
        ("🌾", "Kuru tarımda hububat art arda olur", "kuru"), ("📞", "Havza listesini ilçe tarıma sor", "sor")]


def s_dsart(p):
    A = p.get("_a", {})
    g = zemin_krem()
    for i, (e, t, k) in enumerate(SART):
        y = 470 + i * 160
        g += pop(f'<g><rect x="80" y="{y}" width="920" height="130" rx="34" fill="#fff" stroke="#2F5737" stroke-width="6" filter="url(#golge)"/>'
                 f'<text x="160" y="{y+88}" text-anchor="middle" font-size="62">{e}</text>'
                 f'<text x="230" y="{y+82}" font-size="{40 if len(t) < 28 else 34}" font-weight="900" fill="#14281A">{t}</text>'
                 f'<circle cx="935" cy="{y+65}" r="38" fill="#2F5737"/><path d="M915 {y+65} l14 16 l26 -30" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round"/></g>',
                 A.get(k, 9999), 540, y + 65)
    g += U + dv.baslik("DESTEK İÇİN ŞARTLAR", YESIL)
    return g, (540, 860, 1.0, 1.02)


def s_dkapanis(p):
    A = p.get("_a", {})
    g = '<rect width="1080" height="1920" fill="#2F5737"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#36633f"/>' for x, y, r in [(100, 700, 120), (1000, 1500, 200), (960, 300, 70)])
    g += '<rect x="0" y="1300" width="1080" height="620" fill="#264a2e"/>'
    g += (f'<text x="540" y="420" text-anchor="middle" font-size="58" font-weight="900" fill="#fff">{p.get("soru1", "Siz kaç dekar")}</text>'
          f'<text x="540" y="500" text-anchor="middle" font-size="58" font-weight="900" fill="#FFD54F">{p.get("soru2", "ekiyorsunuz?")}</text>'
          '<text x="540" y="590" text-anchor="middle" font-size="44" font-weight="800" fill="#fff">Yorumlara yazın 💬</text>')
    g += dv.kisi(300, 1770, .95, "genc", "salla", "mutlu", "kisi-usta")
    g += ('<g class="takip" transform="translate(600 860)"><rect class="btn" width="400" height="110" rx="55" fill="#FE2C55" filter="url(#golge)"/>'
          '<text class="btnyazi" x="200" y="74" text-anchor="middle" font-size="50" font-weight="900" fill="#fff">+ Takip et</text><text class="el" x="230" y="200" font-size="110">👆</text></g>')
    return g, (540, 1100, 1.0, 1.03)


def kapak_destek(p):
    """Konuya özel kapak: koyu turkuaz zemin, dev boş mazot bidonu + soru işareti, büyük dertli Hasan Dayı."""
    g = ('<defs><linearGradient id="kd_z" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#062b2a"/><stop offset="1" stop-color="#0f6e64"/></linearGradient></defs>'
         '<rect width="1080" height="1920" fill="url(#kd_z)"/>'
         + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" opacity=".05"/>' for x, y, r in [(150, 820, 160), (960, 760, 120), (880, 1700, 260)]))
    g += f'<g transform="translate(360 1000) rotate(-8) scale(1.45)">{bidon()}</g>'
    g += ('<g transform="translate(590 690)"><circle r="96" fill="#FFD54F" stroke="#fff" stroke-width="10"/>'
          '<text y="52" text-anchor="middle" font-size="150" font-weight="900" fill="#c62828">?</text></g>')
    g += dv.kisi(850, 2000, .95, "kasketli", "bel", "endise", "kisi-dayi")
    return g


dv.KAPAK_GORSEL["destek"] = kapak_destek

dv.SAHNELER.update({"ddayi": s_ddayi, "dsoru": s_dsoru, "dtemel": s_dtemel, "dplanli": s_dplanli, "dhesap": s_dhesap,
                    "dzaman": s_dzaman, "dsart": s_dsart, "dkapanis": s_dkapanis})
dv.ANIM_EK.update({
    "ddayi": lambda p, kt, n: {"kanca": 6},
    "dsoru": lambda p, kt, n: {"cek": 4, "dort": _kt(kt, "dört", 60) - 3, "bilen": _kt(kt, "dördüncüsünü", 100) - 3},
    "dtemel": lambda p, kt, n: {"ayri": _kt(kt, "ayrı", 60) - 3, "birles": _kt(kt, "temel", 70) - 6, "bakan": _kt(kt, "bakanlığa", 140) - 3,
                                "mazot": _kt(kt, "masrafının", 160) - 3, "gubre": _kt(kt, "gübrenin", 190) - 3},
    "dplanli": lambda p, kt, n: {"liste": _kt(kt, "havzanın", 60) - 3, "planli": _kt(kt, "planlı", 100) - 4,
                                 "tamami": _kt(kt, "tamamı", 160) - 3, "yarisi": _kt(kt, "yarısı", 180) - 3, "yok": _kt(kt, "yarısı", 180) + 40},
    "dhesap": lambda p, kt, n: {"kats": _kt(kt, "katsayı", 60) - 3, "bin": _kt(kt, "buğdayda", 120) - 3, "yuz": _kt(kt, "eken", 230) - 14},
    "dzaman": lambda p, kt, n: {"karis": _kt(kt, "karıştırılan", 20) - 3, "yatmaz": _kt(kt, "yatmaz", 90) - 3,
                                "sekiz": _kt(kt, "sekizde", 130) - 4, "bahar": _kt(kt, "baharında", 180) - 4},
    "dsart": lambda p, kt, n: {"oda": _kt(kt, "ziraat", 20) - 3, "cks": _kt(kt, "otuz", 80) - 3, "beyan": _kt(kt, "kâğıttaki", 130) - 3,
                               "kuru": _kt(kt, "kuru", 180) - 3, "sor": _kt(kt, "ürününün", 250) - 3},
    "dkapanis": lambda p, kt, n: {"tap": _kt(kt, "takip", n - 40)},
})
dv.JS_EK += r"""
function dbar(el,t){ $$('.dbar',el).forEach(b=>{ const T=+b.dataset.t, W=+b.dataset.w; const q=Math.max(0,Math.min(1,(t-T)/24)); b.setAttribute('width',(W*(1-Math.pow(1-q,3))).toFixed(1)); });
  $$('.dyuzde',el).forEach(s=>{ const T=+s.dataset.t, P=+s.dataset.p; const q=Math.max(0,Math.min(1,(t-T)/24)); s.textContent='%'+Math.round(P*(1-Math.pow(1-q,3))); }); }
Object.assign(SAHNE,{
 ddayi(el,t){ clouds(el,t); sallan(el,t); balon(el,t); poplar(el,t); const b=$('.dbidon',el); if(b){ b.setAttribute('transform',`translate(790 900) rotate(${Math.sin(t*0.22)*9}) scale(.9)`);} },
 dsoru(el,t){ clouds(el,t); poplar(el,t); },
 dtemel(el,t){ bslk(el,t); poplar(el,t); dbar(el,t); $$('.dbirles',el).forEach(k=>{ const T=+k.dataset.t, dx=+k.dataset.dx; const q=Math.max(0,Math.min(1,(t-T)/12));
   const x0=dx>0?270:810; k.setAttribute('transform',`translate(${x0+dx*q} 640) scale(${1-0.3*q})`); k.setAttribute('opacity',(1-q).toFixed(2)); }); },
 dplanli(el,t){ bslk(el,t); poplar(el,t); dbar(el,t); },
 dhesap(el,t){ bslk(el,t); poplar(el,t); const h=$('.dhm',el); if(h){ const T=+h.dataset.t, N=+h.dataset.n; const q=Math.max(0,Math.min(1,(t-T)/20)); $('.dsayi',h).textContent=Math.round(N*q); } },
 dzaman(el,t){ bslk(el,t); poplar(el,t); },
 dsart(el,t){ bslk(el,t); poplar(el,t); },
 dkapanis(el,t){ SAHNE.mkapanis(el,t); },
});
"""
