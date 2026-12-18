"""Dayı Soruyor #24 — Don vurdu, sigortan ödemedi mi? (TARSİM; kullanıcı onayı 18.12.2026, storyboard). Ürün reklamı YOK, yalnız imza.
Kıyafet: kış haftası — dayı palto + atkı, usta mont (ayaz_sahneler'deki aztepki/soguk_zemin ile).
  tsdayi    soğuk tarla, elinde poliçe (kırmızı ?), dertli dayı; kanca + balon
  tssoru    usta: poliçeni okudun mu? 4 başlık ikonu (4.: süreler)
  tspolice  1. POLİÇEDE NE VAR: tarla ürünü standart sigorta (dolu paketi) teminatları ✓; DON ✗ KURAKLIK ✗
  tsverim   2. BUĞDAYDA DON + KURAKLIK: köy bazlı verim sigortası (kuru tarım; kuraklık, don, sıcak rüzgâr) %70; köy geneline göre hesap; parsel bazlı pilot 3 il
  tsgelir   2. (devam) gelir koruma sigortası (buğday, arpa, çavdar, tritikale; verim + fiyat) %60; "Acentene sor: bende hangi paket var?"
  tsbahce   3. BAHÇE/BAĞ: meyvede don ayrı teminat %70; kış donu 2027'de 9 → 25 ürün (ceviz, badem, nar, incir, dut, kestane…)
  tssure    4. SÜRELER: don 10 gün, dolu ve diğerleri 15 gün; ihbar: mobil, internet, acente; ürüne dokunmadan foto; itiraz 7 gün yazılı 2. tespit
  tskapanis usta + "Sizin poliçede don var mı?" + "Yarın: Makineye hibe alacaksan dur!" + takip
Kapak: kapak_sigorta (koyu mor zemin, kırağılı poliçe + kırmızı soru işareti, büyük paltolu Hasan Dayı).
Kaynaklar: Tarım ve Orman Bak. TRGM TARSİM SSS (tarla ürünleri: dolu, fırtına, hortum, yangın, deprem, heyelan, taşıt çarpması, sel ve su baskını,
yaban domuzu); 12109 sayılı CB Kararı / RG 10.12.2026 (köy bazlı verim sigortası: kuru tarımda buğday, arpa, çavdar, yulaf, tritikale, nohut,
kırmızı-yeşil mercimek, yağlık ayçiçeği; dolu paketi dışındaki kuraklık, don, sıcak rüzgâr, sıcak hava dalgası, aşırı nem, aşırı yağış;
parsel bazlı pilot Tekirdağ, Kayseri, Şanlıurfa; prim desteği genel %50, don ve kış donu, köy bazlı %70); Köy Bazlı Kuraklık Verim Sigortası
Genel Şartları (köy genelinde verim kaybı); 12108 sayılı Karar (gelir koruma: buğday, arpa, çavdar, tritikale; verim + fiyat; %60);
Bakan Yumaklı 2027 açıklaması / hukukcularevi (kış donu 9 → 25 ürün; eklenen ceviz, badem, nar, incir, dut, kestane…);
TARSİM genel şartları (ihbar: don 10 gün, diğer 15 gün; ikinci tespit için 7 gün, yazılı); Milliyet (ihbar: sesli yanıt, TARSİM mobil,
tarsim.gov.tr, acente). Sahne içeriği y <= 1270.
"""
import dayi_video as dv
import dayi
import soguk_sahneler as ss
from toprak_sahneler import pop, hap, zemin_krem, _kt
from kardes_sahneler import _nci
from ayaz_sahneler import soguk_zemin, nefes, kiragi, tik_daire, kar_tanesi

U = "<!--UST-->"
YESIL, KIRMIZI, KOYU, ALTIN, MAVI, MOR = "#2F5737", "#c62828", "#14281A", "#E2B654", "#1565c0", "#4a148c"


def police(x, y, s=1.0, soru=True, ayaz=False):
    """Poliçe kâğıdı; (x,y) merkez, ~360x460."""
    g = (f'<g transform="translate({x} {y}) scale({s})">'
         '<rect x="-180" y="-230" width="360" height="460" rx="18" fill="#fffdf5" stroke="#14281A" stroke-width="7" filter="url(#golge)"/>'
         '<rect x="-180" y="-230" width="360" height="86" rx="18" fill="#2F5737"/><rect x="-180" y="-160" width="360" height="16" fill="#2F5737"/>'
         '<text x="0" y="-170" text-anchor="middle" font-size="46" font-weight="900" fill="#FFD54F">POLİÇE</text>'
         + "".join(f'<rect x="-140" y="{-110 + k*52}" width="{280 - (k % 3)*50}" height="16" rx="8" fill="#cfd8dc"/>' for k in range(7))
         + '<path d="M60 190 q20 -30 40 0 q20 30 40 0" stroke="#1565c0" stroke-width="5" fill="none"/>')
    if ayaz:
        g += kiragi(-180, -230, 360, 460, 70, 5)
    if soru:
        g += ('<g transform="translate(90 60) rotate(-12)"><circle r="98" fill="#c62828" stroke="#fff" stroke-width="10" opacity=".95"/>'
              '<text y="52" text-anchor="middle" font-size="150" font-weight="900" fill="#fff">?</text></g>')
    return g + '</g>'


def satir(x, y, w, emo, metin, ok=True, fs=34):
    renk = YESIL if ok else KIRMIZI
    return (f'<g><rect x="{x}" y="{y}" width="{w}" height="78" rx="22" fill="#fff" stroke="{renk}" stroke-width="5" filter="url(#golge)"/>'
            f'<text x="{x+22}" y="{y+54}" font-size="40">{emo}</text>'
            f'<text x="{x+80}" y="{y+52}" font-size="{fs}" font-weight="900" fill="#14281A">{metin}</text>'
            + tik_daire(x + w - 40, y + 39, ok, 26) + '</g>')


def cip(x, y, metin, renk="#2F5737", fs=30):
    w = 40 + len(metin) * fs * .58
    return (f'<g><rect x="{x - w/2:.0f}" y="{y-30}" width="{w:.0f}" height="60" rx="30" fill="{renk}"/>'
            f'<text x="{x}" y="{y+11}" text-anchor="middle" font-size="{fs}" font-weight="900" fill="#fff">{metin}</text></g>')


def rozet_yuzde(x, y, yuzde, alt="devletten", renk="#c62828"):
    return (f'<g transform="translate({x} {y})"><circle r="92" fill="#FFD54F" stroke="{renk}" stroke-width="10" filter="url(#golge)"/>'
            f'<text y="14" text-anchor="middle" font-size="64" font-weight="900" fill="{renk}">%{yuzde}</text>'
            f'<text y="54" text-anchor="middle" font-size="24" font-weight="900" fill="#14281A">{alt}</text></g>')


DORT = [("📄", "Poliçede ne var?"), ("🌾", "Buğdayda don"), ("🍑", "Bahçe, bağ"), ("⏰", "Süreler")]


def s_tsdayi(p):
    A = p.get("_a", {})
    g = soguk_zemin()
    g += f'<g class="tspol">{police(800, 980, .95)}</g>'
    g += dv.kisi(300, 2050, 1.42, "kasketli_palto", "bel", "endise", "kisi-dayi")
    g += nefes(470, 1270)
    g += U
    if p.get("kanca"):
        g += pop(hap(540, 196, p["kanca"], KIRMIZI, "#fff", 34), A.get("kanca", 6), 540, 196)
    g += '<g class="balon" data-x="540" data-y="420">' + dayi.balon(70, 250, 940, 300, p.get("balon", ["?"]), 300, 640, 52) + '</g>'
    return g, (400, 900, 1.0, 1.08)


def s_tssoru(p):
    A = p.get("_a", {})
    g = soguk_zemin()
    g += dv.kisi(150, 1960, .92, "kasketli_palto", "bel", "endise", "kisi-dayi")
    g += dv.kisi(915, 1980, .98, "genc_mont", "isaret", "mutlu", "kisi-usta")
    g += U + pop('<g><rect x="90" y="430" width="900" height="130" rx="65" fill="#fff" stroke="#2F5737" stroke-width="7" filter="url(#golge)"/>'
                 '<text x="540" y="516" text-anchor="middle" font-size="48" font-weight="900" fill="#2F5737">📄 Poliçeni hiç okudun mu?</text></g>', A.get("cek", 9999), 540, 495)
    for i, (e, ad) in enumerate(DORT):
        x = 165 + i * 250
        son = i == 3
        g += pop(f'<g><circle cx="{x}" cy="690" r="74" fill="{KIRMIZI if son else MOR}" stroke="{ALTIN}" stroke-width="6" filter="url(#golge)"/>'
                 f'<text x="{x}" y="714" text-anchor="middle" font-size="64">{e}</text>'
                 f'<text x="{x}" y="806" text-anchor="middle" font-size="{30 if len(ad) < 14 else 27}" font-weight="900" fill="#14281A" stroke="#fff" stroke-width="6" paint-order="stroke">{ad}</text></g>', A.get("dort", 9999) + i * 6, x, 690)
    g += pop(hap(540, 890, "⭐ 4.: Hakkın olan para kaçmasın!", KOYU, "#FFD54F", 38), A.get("bilen", 9999), 540, 890)
    return g, (540, 900, 1.0, 1.05)


TEMINAT = [("🌨️", "Dolu", "dolu"), ("🌪️", "Fırtına", "fırtına"), ("🌀", "Hortum", "hortum"), ("🔥", "Yangın", "yangın"), ("🏚️", "Deprem", "deprem"),
           ("⛰️", "Heyelan", "heyelan"), ("🌊", "Sel, su baskını", "sel"), ("🚜", "Taşıt çarpması", "taşıt"), ("🐗", "Yaban domuzu", "yaban")]


def s_tspolice(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += pop(hap(540, 530, "🌾 Tarla ürünlerinde standart sigorta", YESIL, "#fff", 36), A.get("standart", 9999), 540, 530)
    for i, (e, t, k) in enumerate(TEMINAT):
        c, r = i % 2, i // 2
        x, y = 90 + c * 460, 590 + r * 88
        g += pop(satir(x, y, 440, e, t, True, 32 if len(t) < 12 else 28), A.get(k, 9999), x + 220, y + 39)
    g += pop('<g><rect x="90" y="1045" width="900" height="200" rx="30" fill="#ffebee" stroke="#c62828" stroke-width="7" filter="url(#golge)"/>'
             '<text x="140" y="1127" font-size="52">❄️</text><text x="210" y="1125" font-size="44" font-weight="900" fill="#14281A">Don</text>'
             + tik_daire(480, 1111, False, 34) +
             '<text x="560" y="1127" font-size="52">☀️</text><text x="630" y="1125" font-size="44" font-weight="900" fill="#14281A">Kuraklık</text>'
             + tik_daire(930, 1111, False, 34) +
             '<text x="540" y="1211" text-anchor="middle" font-size="38" font-weight="900" fill="#c62828">Bu listede YOK!</text></g>', A.get("don", 9999), 540, 1145)
    g += U + ss.rozet(1, 4, MOR) + dv.baslik("1. POLİÇEDE NE VAR?", MOR)
    return g, (540, 860, 1.0, 1.02)


def koy_haritasi(x, y, s=1.0, sen=4):
    """Köy parselleri ızgarası; 'sen' indeksli parsel kırmızı (zararlı), diğerleri yeşil."""
    g = f'<g transform="translate({x} {y}) scale({s})">'
    for k in range(12):
        c, r = k % 4, k // 4
        renk = "#c62828" if k == sen else ["#7cb342", "#9ccc65", "#8bc34a"][k % 3]
        g += f'<rect x="{c*86}" y="{r*70}" width="80" height="64" rx="8" fill="{renk}" stroke="#fff" stroke-width="4"/>'
    g += f'<text x="{(sen%4)*86+40}" y="{(sen//4)*70+44}" text-anchor="middle" font-size="30" font-weight="900" fill="#fff">SEN</text>'
    return g + '</g>'


def s_tsverim(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += pop('<g><rect x="90" y="440" width="900" height="420" rx="30" fill="#fff" stroke="#2F5737" stroke-width="7" filter="url(#golge)"/>'
             '<text x="130" y="512" font-size="44" font-weight="900" fill="#2F5737">🏘️ Köy bazlı verim sigortası</text>'
             '<text x="130" y="560" font-size="30" font-weight="800" fill="#455a64">Kuru tarımda:</text></g>', A.get("koy", 9999), 540, 650)
    for i, (t, k) in enumerate([("Buğday", "buğday"), ("Arpa", "arpa"), ("Çavdar", "çavdar"), ("Nohut", "nohut"), ("Mercimek", "mercimek")]):
        x = [190, 330, 470, 610, 775][i]
        g += pop(cip(x, 615, t, "#8d6e3c", 28), A.get(k, 9999), x, 615)
    for i, (t, k) in enumerate([("☀️ Kuraklık", "kuraklık"), ("❄️ Don", "don"), ("🌬️ Sıcak rüzgâr", "sıcak")]):
        x = [235, 420, 635][i]
        g += pop(cip(x, 710, t, MAVI, 30), A.get(k, 9999), x, 710)
    g += pop('<text x="130" y="810" font-size="32" font-weight="900" fill="#14281A">→ verim kaybını karşılar</text>', A.get("kayip", 9999), 300, 800)
    g += pop(rozet_yuzde(875, 785, 70), A.get("yetmis", 9999), 875, 785)
    g += pop('<g><rect x="90" y="890" width="900" height="290" rx="30" fill="#fff8e1" stroke="#e65100" stroke-width="7" filter="url(#golge)"/>'
             '<text x="130" y="954" font-size="38" font-weight="900" fill="#e65100">⚠️ Dikkat: köyün geneline bakılır</text>'
             + koy_haritasi(150, 975, .8) +
             '<text x="520" y="1040" font-size="30" font-weight="900" fill="#14281A">Senin tarlan zarar</text>'
             '<text x="520" y="1082" font-size="30" font-weight="900" fill="#14281A">görse de hesap</text>'
             '<text x="520" y="1124" font-size="30" font-weight="900" fill="#c62828">köy ortalamasıyla</text></g>', A.get("dikkat", 9999), 540, 1035)
    g += pop(hap(540, 1228, "Parsel bazlı: şimdilik 3 ilde deneme", KOYU, "#FFD54F", 32), A.get("parsel", 9999), 540, 1228)
    g += U + ss.rozet(2, 4, YESIL) + dv.baslik("2. BUĞDAYDA DON + KURAKLIK", YESIL, fs=50)
    return g, (540, 860, 1.0, 1.02)


def s_tsgelir(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += pop('<g><rect x="90" y="440" width="900" height="480" rx="30" fill="#fff" stroke="#1565c0" stroke-width="7" filter="url(#golge)"/>'
             '<text x="130" y="512" font-size="44" font-weight="900" fill="#1565c0">📈 Gelir koruma sigortası</text></g>', A.get("gelir", 9999), 540, 680)
    for i, t in enumerate(["Buğday", "Arpa", "Çavdar", "Tritikale"]):
        x = [200, 355, 510, 690][i]
        g += pop(cip(x, 590, t, "#8d6e3c", 30), A.get("urun", 9999) + i * 5, x, 590)
    g += pop('<g><rect x="130" y="650" width="560" height="100" rx="24" fill="#e3f2fd"/><text x="160" y="716" font-size="40" font-weight="900" fill="#14281A">🌾 Verim düşerse</text>'
             + tik_daire(650, 700, True, 28) + '</g>', A.get("verim", 9999), 410, 700)
    g += pop('<g><rect x="130" y="770" width="560" height="100" rx="24" fill="#e3f2fd"/><text x="160" y="836" font-size="40" font-weight="900" fill="#14281A">💲 Fiyat düşerse</text>'
             + tik_daire(650, 820, True, 28) + '</g>', A.get("fiyat", 9999), 410, 820)
    g += pop(rozet_yuzde(845, 760, 60, renk="#1565c0"), A.get("altmis", 9999), 845, 760)
    g += pop('<g><path d="M150 980 H930 Q960 980 960 1010 V1170 Q960 1200 930 1200 H330 L260 1250 L270 1200 H150 Q120 1200 120 1170 V1010 Q120 980 150 980 Z" fill="#14281A" filter="url(#golge)"/>'
             '<text x="540" y="1060" text-anchor="middle" font-size="40" font-weight="900" fill="#FFD54F">📞 Acentene mutlaka sor:</text>'
             '<text x="540" y="1140" text-anchor="middle" font-size="52" font-weight="900" fill="#fff">"Bende hangi paket var?"</text></g>', A.get("sor", 9999), 540, 1090)
    g += U + ss.rozet(2, 4, YESIL) + dv.baslik("2. BUĞDAYDA DON + KURAKLIK", YESIL, fs=50)
    return g, (540, 860, 1.0, 1.02)


def dal(x, y, s=1.0):
    """Çiçekli meyve dalı + kırağı."""
    g = (f'<g transform="translate({x} {y}) scale({s})"><path d="M-260 60 Q-80 0 60 -30 Q180 -60 260 -130" stroke="#5d4037" stroke-width="22" fill="none" stroke-linecap="round"/>'
         '<path d="M-40 4 Q0 -70 30 -120 M120 -60 Q170 -20 230 -10" stroke="#5d4037" stroke-width="12" fill="none" stroke-linecap="round"/>')
    for cx, cy in [(-180, 30), (-60, -10), (30, -120), (100, -50), (230, -10), (250, -130), (-120, 60)]:
        g += "".join(f'<ellipse cx="{cx + 14*__import__("math").cos(a)}" cy="{cy + 14*__import__("math").sin(a)}" rx="13" ry="9" fill="#fce4ec" stroke="#f48fb1" stroke-width="2" transform="rotate({a*57.3:.0f} {cx + 14*__import__("math").cos(a):.0f} {cy + 14*__import__("math").sin(a):.0f})"/>' for a in [0, 1.26, 2.51, 3.77, 5.03])
        g += f'<circle cx="{cx}" cy="{cy}" r="7" fill="#f9a825"/>'
    g += kiragi(-260, -150, 520, 230, 50, 9)
    return g + '</g>'


def s_tsbahce(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += pop('<g><rect x="90" y="440" width="900" height="300" rx="30" fill="#fff" stroke="#ad1457" stroke-width="7" filter="url(#golge)"/></g>', A.get("bahce", 9999), 540, 590)
    g += pop(dal(330, 610, .8), A.get("bahce", 9999), 330, 600)
    g += pop('<g><text x="545" y="540" font-size="36" font-weight="900" fill="#14281A">🍑 Meyvede don</text>'
             '<text x="545" y="590" font-size="36" font-weight="900" fill="#ad1457">ayrı teminat</text></g>', A.get("ayri", 9999), 680, 560)
    g += pop(rozet_yuzde(885, 640, 70), A.get("yetmis", 9999), 885, 640)
    g += pop('<g><rect x="90" y="780" width="900" height="250" rx="30" fill="#fff" stroke="#4a148c" stroke-width="7" filter="url(#golge)"/>'
             '<text x="540" y="840" text-anchor="middle" font-size="36" font-weight="900" fill="#4a148c">❄️ Kış donu teminatı · 2027</text>'
             '<text x="330" y="960" text-anchor="middle" font-size="110" font-weight="900" fill="#90a4ae">9</text>'
             '<path d="M430 925 H600 M570 895 L610 925 L570 955" stroke="#4a148c" stroke-width="12" fill="none" stroke-linecap="round"/>'
             f'<text class="tssay" data-t="{A.get("yirmi", 9999)}" x="740" y="970" text-anchor="middle" font-size="130" font-weight="900" fill="#c62828">9</text>'
             '<text x="740" y="1010" text-anchor="middle" font-size="30" font-weight="900" fill="#14281A">ürün</text></g>', A.get("kis", 9999), 540, 905)
    for i, t in enumerate(["Ceviz", "Badem", "Nar", "İncir", "Dut", "Kestane"]):
        c, r = i % 3, i // 3
        x, y = 240 + c * 300, 1090 + r * 86
        g += pop(cip(x, y, "+ " + t, "#ad1457", 36), A.get("ceviz", 9999) + i * 6, x, y)
    g += U + ss.rozet(3, 4, "#ad1457") + dv.baslik("3. BAHÇEN, BAĞIN VARSA", "#ad1457")
    return g, (540, 860, 1.0, 1.02)


def s_tssure(p):
    A = p.get("_a", {})
    g = zemin_krem()
    kart = lambda x, renk, emo, ad, gun: (f'<g><rect x="{x}" y="440" width="430" height="300" rx="30" fill="#fff" stroke="{renk}" stroke-width="8" filter="url(#golge)"/>'
                                          f'<text x="{x+215}" y="520" text-anchor="middle" font-size="38" font-weight="900" fill="#14281A">{emo} {ad}</text>'
                                          f'<text x="{x+215}" y="650" text-anchor="middle" font-size="120" font-weight="900" fill="{renk}">{gun}</text>'
                                          f'<text x="{x+215}" y="712" text-anchor="middle" font-size="36" font-weight="900" fill="#14281A">gün içinde bildir</text></g>')
    g += pop(kart(90, KIRMIZI, "❄️", "Don", "10"), A.get("on", 9999), 305, 590)
    g += pop(kart(560, MAVI, "🌨️", "Dolu ve diğerleri", "15"), A.get("onbes", 9999), 775, 590)
    for i, (e, t, k) in enumerate([("📱", "Mobil uygulama", "mobil"), ("🌐", "İnternet", "internet"), ("🏢", "Acente", "acente")]):
        x = 210 + i * 330
        g += pop(f'<g><circle cx="{x}" cy="830" r="62" fill="#fff" stroke="#2F5737" stroke-width="6" filter="url(#golge)"/><text x="{x}" y="856" text-anchor="middle" font-size="64">{e}</text>'
                 f'<text x="{x}" y="930" text-anchor="middle" font-size="32" font-weight="900" fill="#14281A">{t}</text></g>', A.get(k, 9999), x, 830)
    g += pop('<g><rect x="90" y="970" width="900" height="110" rx="30" fill="#fff" stroke="#2F5737" stroke-width="6" filter="url(#golge)"/>'
             '<text x="140" y="1044" font-size="56">📸</text><text x="230" y="1040" font-size="38" font-weight="900" fill="#14281A">Ürüne dokunmadan fotoğrafını çek</text></g>', A.get("foto", 9999), 540, 1025)
    g += pop('<g><rect x="90" y="1105" width="900" height="140" rx="30" fill="#fff8e1" stroke="#e65100" stroke-width="7" filter="url(#golge)"/>'
             '<text x="140" y="1196" font-size="56">✍️</text><text x="230" y="1164" font-size="36" font-weight="900" fill="#14281A">Eksper sonucuna itiraz:</text>'
             '<text x="230" y="1214" font-size="36" font-weight="900" fill="#e65100">7 gün içinde yazılı, 2. tespit iste</text></g>', A.get("itiraz", 9999), 540, 1175)
    g += U + ss.rozet(4, 4, KIRMIZI) + dv.baslik("4. EN ÇOK KAÇIRILAN: SÜRELER", KIRMIZI, fs=50)
    return g, (540, 860, 1.0, 1.02)


def s_tskapanis(p):
    A = p.get("_a", {})
    g = '<rect width="1080" height="1920" fill="#2F5737"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#36633f"/>' for x, y, r in [(100, 700, 120), (1000, 1500, 200), (960, 300, 70)])
    g += '<rect x="0" y="1300" width="1080" height="620" fill="#264a2e"/>'
    g += ('<text x="540" y="400" text-anchor="middle" font-size="60" font-weight="900" fill="#fff">Sizin poliçede</text>'
          '<text x="540" y="480" text-anchor="middle" font-size="60" font-weight="900" fill="#FFD54F">don var mı? 🤔</text>'
          '<text x="540" y="568" text-anchor="middle" font-size="44" font-weight="800" fill="#fff">Yorumlara yazın 💬</text>')
    g += pop(hap(540, 680, "📺 Yarın: Makineye hibe alacaksan dur!", "#0d47a1", "#fff", 34), A.get("yarin", 9999), 540, 680)
    g += dv.kisi(300, 1770, .95, "genc_mont", "salla", "mutlu", "kisi-usta")
    g += ('<g class="takip" transform="translate(600 860)"><rect class="btn" width="400" height="110" rx="55" fill="#FE2C55" filter="url(#golge)"/>'
          '<text class="btnyazi" x="200" y="74" text-anchor="middle" font-size="50" font-weight="900" fill="#fff">+ Takip et</text><text class="el" x="230" y="200" font-size="110">👆</text></g>')
    return g, (540, 1100, 1.0, 1.03)


def kapak_sigorta(p):
    """Konuya özel kapak: koyu mor zemin; kırağılı poliçe + kırmızı soru işareti; büyük paltolu Hasan Dayı."""
    g = ('<defs><linearGradient id="ks_z" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a0633"/><stop offset=".6" stop-color="#4a148c"/><stop offset="1" stop-color="#7b1fa2"/></linearGradient></defs>'
         '<rect width="1080" height="1920" fill="url(#ks_z)"/>'
         + "".join(kar_tanesi(x, y, r, .3) for x, y, r in [(120, 780, 34), (980, 820, 28), (160, 1180, 24), (560, 1400, 20)]))
    g += f'<g transform="rotate(-8 430 1000)">{police(430, 1000, 1.25, True, True)}</g>'
    g += dv.kisi(850, 2000, .95, "kasketli_palto", "bel", "endise", "kisi-dayi")
    return g


dv.KAPAK_GORSEL["sigorta"] = kapak_sigorta

dv.SAHNELER.update({"tsdayi": s_tsdayi, "tssoru": s_tssoru, "tspolice": s_tspolice, "tsverim": s_tsverim, "tsgelir": s_tsgelir,
                    "tsbahce": s_tsbahce, "tssure": s_tssure, "tskapanis": s_tskapanis})
dv.ANIM_EK.update({
    "tsdayi": lambda p, kt, n: {"kanca": 6},
    "tssoru": lambda p, kt, n: {"cek": 4, "dort": _kt(kt, "dört", 60) - 3, "bilen": _kt(kt, "dördüncüsünü", 100) - 3},
    "tspolice": lambda p, kt, n: dict({"standart": _kt(kt, "standart", 40) - 3, "don": _kt(kt, "don", 400) - 3},
                                      **{k: _kt(kt, k, 60 + i * 10) - 2 for i, (_, _, k) in enumerate(TEMINAT)}),
    "tsverim": lambda p, kt, n: {"koy": _kt(kt, "köy", 30) - 3, "buğday": _nci(p, "buğday", 1, 60) - 2, "arpa": _kt(kt, "arpa", 70) - 2,
                                 "çavdar": _kt(kt, "çavdar", 80) - 2, "nohut": _kt(kt, "nohut", 90) - 2, "mercimek": _kt(kt, "mercimek", 100) - 2,
                                 "kuraklık": _nci(p, "kuraklık", 1, 120) - 2, "don": _nci(p, "don", 1, 130) - 2, "sıcak": _kt(kt, "sıcak", 140) - 2,
                                 "kayip": _kt(kt, "kaybını", 150) - 2, "yetmis": _kt(kt, "yüzde", 170) - 3, "dikkat": _kt(kt, "dikkat", 220) - 3,
                                 "parsel": _kt(kt, "parsel", 280) - 3},
    "tsgelir": lambda p, kt, n: {"gelir": _kt(kt, "gelir", 20) - 3, "urun": _kt(kt, "buğday", 60) - 3, "verim": _kt(kt, "verim", 100) - 3,
                                 "fiyat": _kt(kt, "fiyat", 130) - 3, "altmis": _kt(kt, "yüzde", 160) - 3, "sor": _kt(kt, "acentene", 220) - 3},
    "tsbahce": lambda p, kt, n: {"bahce": _kt(kt, "bahçen", 20) - 3, "ayri": _kt(kt, "ayrı", 60) - 3, "yetmis": _kt(kt, "yüzde", 90) - 3,
                                 "kis": _kt(kt, "kış", 140) - 3, "yirmi": _nci(p, "yirmi", 1, 190) - 3, "ceviz": _kt(kt, "ceviz", 240) - 3},
    "tssure": lambda p, kt, n: {"on": _kt(kt, "on", 60) - 3, "onbes": _kt(kt, "dolu", 100) - 3, "mobil": _kt(kt, "mobil", 150) - 3,
                                "internet": _kt(kt, "internetten", 170) - 3, "acente": _kt(kt, "acenteden", 190) - 3, "foto": _kt(kt, "ürüne", 230) - 3,
                                "itiraz": _kt(kt, "eksperin", 280) - 3},
    "tskapanis": lambda p, kt, n: {"yarin": _kt(kt, "yarın", 60) - 3, "tap": _kt(kt, "takip", n - 40)},
})
dv.JS_EK += r"""
Object.assign(SAHNE,{
 tsdayi(el,t){ clouds(el,t); balon(el,t); poplar(el,t); titre(el,t,false); nefesA(el,t); const p=$('.tspol',el); if(p) p.setAttribute('transform',`rotate(${(Math.sin(t*0.2)*4).toFixed(2)} 800 980)`); },
 tssoru(el,t){ clouds(el,t); poplar(el,t); titre(el,t,false); sallan2(el,t); },
 tspolice(el,t){ bslk(el,t); poplar(el,t); },
 tsverim(el,t){ bslk(el,t); poplar(el,t); },
 tsgelir(el,t){ bslk(el,t); poplar(el,t); },
 tsbahce(el,t){ bslk(el,t); poplar(el,t); const c=$('.tssay',el); if(c){ const T=+c.dataset.t; const q=Math.max(0,Math.min(1,(t-T)/20)); c.textContent=Math.round(9+16*q); } },
 tssure(el,t){ bslk(el,t); poplar(el,t); },
 tskapanis(el,t){ SAHNE.mkapanis(el,t); poplar(el,t); },
});
"""
