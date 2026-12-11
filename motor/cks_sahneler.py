"""Dayı Soruyor #17 — ÇKS kayıt yenileme son gün 31 Aralık 2026 (kullanıcı onayı 11.12.2026).
  cdayi     dayı + takvim yaprağı (31 ARALIK); kanca + balon ("ÇKS'yi ocakta yaparım")
  csoru     usta: kapı 31 Aralık'ta kapanır; 4 destek kartı (mazot, gübre, sertifikalı tohum, prim) → ❌
  cuc       3 konu ikonu (değişiklik yok / değişiklik var / beyan)
  cedevlet  1. DEĞİŞİKLİK YOKSA: telefon şeması (ara ÇKS → Kayıt Yenileme → parseller → ürün → onayla) + Tarım Cebimde
  cmudurluk 2. DEĞİŞİKLİK VARSA: ilk kayıt / tapu-hisse / kira → e-Devlet yetmez → evrakla ziraat odası / ilçe tarım müdürlüğü; yazılı kira sözleşmesi
  cdmud     "İşte senin işin müdürlükte Dayı" (bina + iki karakter)
  ckaydet   skaydet + "Komşuna da gönder"
  cbeyan    3. BEYAN = TARLA: kâğıtta buğday, tarlada arpa → destek gider; ekim değişirse baharda ürün güncelleme
  cson      son güne bırakma (sistem yoğun); güncel ÇKS → TARSİM + düşük faizli kredi
Kapak: kapak_cks (bordo zemin, dev takvim yaprağı 31 ARALIK + kırmızı daire + SON GÜN damgası, büyük Hasan Dayı).
Kaynaklar: Sözcü (31.12.2026'ya kadar yenilemeyen 2027'de mazot, gübre, sertifikalı tohum, prim desteğinden yararlanamaz);
Tarım ve Orman Bak. (e-Devlet: arama 'ÇKS' → Çiftçi Kayıt Sistemi Kayıt Yenileme Başvurusu); Milli Gazete/gazetebirlik (ilk kayıt / arazi değişikliği
→ İl/İlçe Tarım ve Orman Müdürlüğü ya da ziraat odası, kira için yazılı sözleşme, Tarım Cebimde, beyan fiili üretimle örtüşmeli, ürün güncelleme baharda);
memurlar.net (son güne bırakmayın — sistem yoğunluğu; TARSİM ve düşük faizli kredi için güncel ÇKS). Sahne içeriği y <= 1270.
"""
import dayi_video as dv
import dayi
import arka
import soguk_sahneler as ss
from toprak_sahneler import pop, hap, zemin_krem, _kt

U = "<!--UST-->"
YESIL, KIRMIZI, KOYU, ALTIN = "#2F5737", "#c62828", "#14281A", "#E2B654"


# ------------------------------------------------------------------ çizimler
def takvim(gun="31", ay="ARALIK", yil="2026", daire=True, damga=False):
    """Duvar takvimi yaprağı; (0,0) merkez, ~360x420."""
    g = ('<g><rect x="-180" y="-200" width="360" height="410" rx="26" fill="#fff" stroke="#14281A" stroke-width="6" filter="url(#golge)"/>'
         '<path d="M-180 -110 V-174 Q-180 -200 -154 -200 H154 Q180 -200 180 -174 V-110 Z" fill="#c62828"/>'
         f'<text x="0" y="-136" text-anchor="middle" font-size="50" font-weight="900" fill="#fff" letter-spacing="3">{ay}</text>'
         f'<text x="0" y="90" text-anchor="middle" font-size="210" font-weight="900" fill="#14281A">{gun}</text>'
         f'<text x="0" y="170" text-anchor="middle" font-size="40" font-weight="800" fill="#7a6a48">{yil}</text>')
    for x in (-110, -40, 40, 110):  # spiral halkalar
        g += f'<rect x="{x-9}" y="-224" width="18" height="48" rx="9" fill="#90a4ae" stroke="#455a64" stroke-width="4"/>'
    if daire:
        g += ('<path class="tdaire" d="M-120 10 C-130 -90 -30 -120 60 -100 C150 -80 150 60 90 110 C20 150 -110 130 -126 30" '
              'stroke="#ff1744" stroke-width="14" fill="none" stroke-linecap="round"/>')
    if damga:
        g += ('<g transform="translate(255 -60) rotate(10)"><rect x="-140" y="-48" width="280" height="96" rx="14" fill="#c62828" stroke="#fff" stroke-width="8" filter="url(#golge)"/>'
              '<text x="0" y="22" text-anchor="middle" font-size="58" font-weight="900" fill="#fff" letter-spacing="2">SON GÜN</text></g>')
    return g + '</g>'


def telefon_cerceve(x0=110, y0=420, w=440, h=840):
    return (f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="56" fill="#1c1c1c" filter="url(#golge)"/>'
            f'<rect x="{x0+18}" y="{y0+60}" width="{w-36}" height="{h-110}" rx="20" fill="#fff"/>'
            f'<rect x="{x0+w/2-50}" y="{y0+26}" width="100" height="14" rx="7" fill="#444"/>'
            f'<circle cx="{x0+w/2}" cy="{y0+h-26}" r="14" fill="#444"/>')


def ekran_ust(baslik="e-Devlet"):
    """Telefon ekranı üst çubuğu (genel şema, resmi logo değil)."""
    return (f'<rect x="128" y="480" width="404" height="96" rx="20" fill="#c62828"/><rect x="128" y="540" width="404" height="36" fill="#c62828"/>'
            f'<text x="330" y="542" text-anchor="middle" font-size="40" font-weight="900" fill="#fff">{baslik}</text>')


def ekran(icerik, baslik="e-Devlet"):
    """Ekranın tamamını kaplayan opak katman (sonraki ekran öncekini örter)."""
    return f'<g><rect x="128" y="480" width="404" height="730" rx="20" fill="#fff"/>{ekran_ust(baslik)}{icerik}</g>'


def bina(x, y, s=1.0, tabela1="İLÇE TARIM", tabela2="MÜDÜRLÜĞÜ"):
    """Resmi bina (sütunlu); (x,y) zemin ortası."""
    return (f'<g transform="translate({x} {y}) scale({s})">'
            '<rect x="-230" y="-330" width="460" height="330" fill="#eceff1" stroke="#90a4ae" stroke-width="6"/>'
            '<path d="M-260 -330 L0 -450 L260 -330 Z" fill="#cfd8dc" stroke="#90a4ae" stroke-width="6"/>'
            '<rect x="-200" y="-300" width="400" height="80" rx="10" fill="#2F5737"/>'
            f'<text x="0" y="-268" text-anchor="middle" font-size="30" font-weight="900" fill="#fff">{tabela1}</text>'
            f'<text x="0" y="-232" text-anchor="middle" font-size="30" font-weight="900" fill="#E2B654">{tabela2}</text>'
            + "".join(f'<rect x="{-190 + k*95}" y="-200" width="34" height="200" fill="#fff" stroke="#b0bec5" stroke-width="4"/>' for k in range(5))
            + '<rect x="-46" y="-130" width="92" height="130" rx="8" fill="#6d4c41"/><circle cx="30" cy="-64" r="6" fill="#E2B654"/>'
            '<rect x="-260" y="-4" width="520" height="20" rx="6" fill="#b0bec5"/>'
            '<path d="M200 -450 V-560" stroke="#555" stroke-width="8"/><rect x="200" y="-560" width="90" height="60" fill="#e30a17"/>'
            '<circle cx="232" cy="-530" r="17" fill="#fff"/><circle cx="238" cy="-530" r="14" fill="#e30a17"/>'
            '<path d="M258 -530 l-14 5 l9 -12 v15 l-9 -12 Z" fill="#fff"/></g>')


def belge(x, y, s, baslik, renk="#2F5737", imza=True):
    g = (f'<g transform="translate({x} {y}) scale({s})"><rect x="-130" y="-170" width="260" height="340" rx="14" fill="#fff" stroke="#90a4ae" stroke-width="5" filter="url(#golge)"/>'
         f'<rect x="-130" y="-170" width="260" height="62" rx="14" fill="{renk}"/><rect x="-130" y="-130" width="260" height="22" fill="{renk}"/>'
         f'<text x="0" y="-128" text-anchor="middle" font-size="30" font-weight="900" fill="#fff">{baslik}</text>'
         + "".join(f'<rect x="-100" y="{-80 + k*40}" width="{200 - (k % 2) * 50}" height="12" rx="6" fill="#cfd8dc"/>' for k in range(5)))
    if imza:
        g += '<path d="M-90 135 q20 -30 40 0 t40 0 t40 -10" stroke="#1565c0" stroke-width="6" fill="none" stroke-linecap="round"/><circle cx="80" cy="128" r="26" fill="none" stroke="#c62828" stroke-width="5"/>'
    return g + '</g>'


def basak(x, y, s=1.0, tur="bugday"):
    """Tek başak; arpa uzun kılçıklı."""
    g = f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 Q4 -120 0 -220" stroke="#9e8a2e" stroke-width="7" fill="none"/>'
    for k in range(6):
        yy = -220 - k * 26
        g += f'<ellipse cx="-11" cy="{yy}" rx="11" ry="17" fill="#e0b84a" transform="rotate(-25 -11 {yy})"/><ellipse cx="11" cy="{yy}" rx="11" ry="17" fill="#d4a93c" transform="rotate(25 11 {yy})"/>'
        if tur == "arpa":
            g += f'<path d="M-14 {yy-10} l-30 -70 M14 {yy-10} l30 -70" stroke="#c9a33a" stroke-width="3"/>'
    return g + '</g>'


DESTEK = [("⛽", "Mazot"), ("🧪", "Gübre"), ("🌱", "Sertifikalı tohum"), ("💰", "Prim")]
IKON3 = [("📱", "Değişiklik yok"), ("🏢", "Değişiklik var"), ("📝", "Beyan")]


# ------------------------------------------------------------------ sahneler
def s_cdayi(p):
    A = p.get("_a", {})
    g = arka.manzara()
    g += f'<g class="ctakvim" data-x="790" data-y="800" transform="translate(790 800) rotate(6) scale(.78)">{takvim()}</g>'
    g += dv.kisi(260, 2050, 1.42, "kasketli", "bel", "mutlu", "kisi-dayi")
    g += U
    if p.get("kanca"):
        g += pop(hap(540, 196, p["kanca"], KIRMIZI, "#fff", 34), A.get("kanca", 6), 540, 196)
    g += '<g class="balon" data-x="540" data-y="420">' + dayi.balon(70, 250, 940, 300, p.get("balon", ["?"]), 300, 640, 52) + '</g>'
    return g, (400, 900, 1.0, 1.08)


def s_csoru(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += f'<g transform="translate(470 640) scale(.86)">{takvim(damga=False)}</g>'
    g += pop('<g><circle cx="700" cy="560" r="64" fill="#14281A"/><text x="700" y="586" text-anchor="middle" font-size="72">🔒</text></g>', A.get("kapanir", 9999), 700, 560)
    for i, (e, ad) in enumerate(DESTEK):
        x, y = (80 if i % 2 == 0 else 560), (900 if i < 2 else 1080)
        g += pop(f'<g><rect x="{x}" y="{y}" width="440" height="140" rx="30" fill="#fff" stroke="#2F5737" stroke-width="6" filter="url(#golge)"/>'
                 f'<text x="{x+80}" y="{y+92}" text-anchor="middle" font-size="70">{e}</text>'
                 f'<text x="{x+150}" y="{y+88}" font-size="{38 if len(ad) < 10 else 30}" font-weight="900" fill="#14281A">{ad}</text></g>',
                 A.get(f"d{i}", 9999), x + 220, y + 70)
        g += pop(f'<g><circle cx="{x+400}" cy="{y+20}" r="40" fill="#c62828" stroke="#fff" stroke-width="6"/>'
                 f'<path d="M{x+384} {y+4} l32 32 M{x+416} {y+4} l-32 32" stroke="#fff" stroke-width="9" stroke-linecap="round"/></g>',
                 A.get("alamaz", 9999) + i * 3, x + 400, y + 20)
    g += U + dv.baslik("⏳ SON GÜN: 31 ARALIK", KIRMIZI) + dv.pip(925, 460, 110)
    return g, (540, 860, 1.0, 1.02)


def s_cuc(p):
    A = p.get("_a", {})
    g = arka.manzara()
    g += dv.kisi(150, 1960, .92, "kasketli", "bel", "normal", "kisi-dayi")
    g += dv.kisi(915, 1980, .98, "genc", "isaret", "mutlu", "kisi-usta")
    g += U + pop(hap(540, 470, "Üç şeye bakalım 👇", YESIL, "#fff", 44), A.get("uc", 6), 540, 470)
    for i, (e, ad) in enumerate(IKON3):
        x = 240 + i * 300
        g += pop(f'<g><circle cx="{x}" cy="640" r="84" fill="#2F5737" stroke="#E2B654" stroke-width="7" filter="url(#golge)"/>'
                 f'<text x="{x}" y="668" text-anchor="middle" font-size="78">{e}</text>'
                 f'<text x="{x}" y="780" text-anchor="middle" font-size="34" font-weight="900" fill="#14281A">{ad}</text></g>', A.get("uc", 6) + 8 + i * 6, x, 640)
    g += pop(hap(540, 900, "⚠️ Üçüncüyü atlayan desteği kaybedebilir", KIRMIZI, "#fff", 34), A.get("ucuncu", 9999), 540, 900)
    return g, (540, 900, 1.0, 1.05)


def s_cedevlet(p):
    A = p.get("_a", {})
    g = zemin_krem() + telefon_cerceve()
    # ekran 0: arama kutusu boş
    g += ekran('<rect x="150" y="610" width="360" height="70" rx="35" fill="#f1f3f4" stroke="#bdbdbd" stroke-width="3"/>'
               '<text x="190" y="656" font-size="30" fill="#9e9e9e">🔎 Ara…</text>'
               + "".join(f'<rect x="150" y="{720 + k*90}" width="360" height="64" rx="14" fill="#f5f5f5"/>' for k in range(5)))
    # ekran 1: ÇKS yazıldı + sonuç satırı
    g += pop(ekran('<rect x="150" y="610" width="360" height="70" rx="35" fill="#fff" stroke="#c62828" stroke-width="4"/>'
                   '<text x="190" y="657" font-size="34" font-weight="900" fill="#14281A">🔎 ÇKS<tspan fill="#c62828">|</tspan></text>'
                   '<g class="sonuc"><rect x="150" y="712" width="360" height="190" rx="16" fill="#e8f5e9" stroke="#2F5737" stroke-width="4"/>'
                   '<text x="170" y="760" font-size="28" font-weight="900" fill="#14281A">Çiftçi Kayıt Sistemi</text>'
                   '<text x="170" y="800" font-size="28" font-weight="900" fill="#14281A">Kayıt Yenileme</text>'
                   '<text x="170" y="840" font-size="28" font-weight="900" fill="#14281A">Başvurusu</text>'
                   '<text x="470" y="880" text-anchor="middle" font-size="36">👆</text></g>'
                   + "".join(f'<rect x="150" y="{930 + k*90}" width="360" height="64" rx="14" fill="#f5f5f5"/>' for k in range(3))), A.get("ara", 9999), 330, 840)
    # ekran 2: parseller
    satir = lambda y, t: (f'<rect x="150" y="{y}" width="360" height="84" rx="14" fill="#f5f5f5" stroke="#cfd8dc" stroke-width="3"/>'
                          f'<text x="172" y="{y+54}" font-size="30" font-weight="800" fill="#14281A">{t}</text>'
                          f'<circle cx="470" cy="{y+42}" r="24" fill="#2F5737"/><path d="M458 {y+42} l9 10 l17 -19" stroke="#fff" stroke-width="6" fill="none"/>')
    g += pop(ekran('<text x="330" y="650" text-anchor="middle" font-size="34" font-weight="900" fill="#14281A">Parsellerim</text>'
                   + satir(690, "🗺️ Parsel 1 · 12 da") + satir(800, "🗺️ Parsel 2 · 8 da") + satir(910, "🗺️ Parsel 3 · 5 da"), "ÇKS"), A.get("parsel", 9999), 330, 840)
    # ekran 3: ürün beyanı
    g += pop('<g><rect x="150" y="1010" width="360" height="90" rx="16" fill="#fff8e1" stroke="#E2B654" stroke-width="5"/>'
             '<text x="172" y="1068" font-size="32" font-weight="900" fill="#14281A">🌾 Ürün: Buğday ▾</text></g>', A.get("urun", 9999), 330, 1055)
    # ekran 4: onayla
    g += pop('<g class="onay"><rect x="170" y="1120" width="320" height="76" rx="38" fill="#2F5737" filter="url(#golge)"/>'
             '<text x="330" y="1171" text-anchor="middle" font-size="38" font-weight="900" fill="#fff">✓ ONAYLA</text></g>', A.get("onay", 9999), 330, 1158)
    # sağ sütun adımları
    adim = [("✅ Değişiklik yok", "yok", YESIL), ("🔎 Ara: ÇKS", "ara", KOYU), ("📄 Kayıt Yenileme", "sec", KOYU),
            ("🗺️ Parsellere bak", "parsel", KOYU), ("🌾 Ürünü yaz", "urun", KOYU), ("👍 Onayla", "onay", YESIL)]
    for i, (t, k, r) in enumerate(adim):
        g += pop(hap(810, 470 + i * 110, t, r, "#fff", 30, 440), A.get(k, 9999), 810, 470 + i * 110)
    g += pop(hap(810, 1150, "📲 Tarım Cebimde de olur", "#1565c0", "#fff", 30, 450), A.get("cebimde", 9999), 810, 1150)
    g += U + ss.rozet(1, 3, KIRMIZI) + dv.baslik("1. DEĞİŞİKLİK YOKSA", YESIL)
    return g, (540, 860, 1.0, 1.02)


def s_cmudurluk(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += bina(790, 900, .92)
    sol = [("🆕 İlk kez kayıt", "ilk"), ("📜 Tapu · hisse değişti", "tapu"), ("🤝 Kira bilgisi değişti", "kira")]
    for i, (t, k) in enumerate(sol):
        g += pop(hap(290, 520 + i * 110, t, "#3e2723", "#fff", 30, 450), A.get(k, 9999), 290, 520 + i * 110)
    g += pop(hap(290, 860, "📱 e-Devlet yetmez ❌", KIRMIZI, "#fff", 30, 450), A.get("yetmez", 9999), 290, 860)
    g += pop('<g><path d="M300 960 Q520 1010 700 950" stroke="#2F5737" stroke-width="14" fill="none" stroke-dasharray="22 14" stroke-linecap="round"/>'
             '<path d="M720 942 L680 930 L694 972 Z" fill="#2F5737"/></g>', A.get("evrak", 9999), 520, 980)
    g += pop(hap(540, 1060, "📂 Evrakla: ziraat odası ya da ilçe tarım müdürlüğü", YESIL, "#fff", 30), A.get("evrak", 9999), 540, 1060)
    g += pop(belge(150, 1180, .42, "KİRA") + hap(600, 1190, "✍️ Kiralık tarlaya yazılı kira sözleşmesi şart", "#14281A", "#FFD54F", 28, 760),
             A.get("sozlesme", 9999), 540, 1180)
    g += U + ss.rozet(2, 3, KIRMIZI) + dv.baslik("2. DEĞİŞİKLİK VARSA", YESIL)
    return g, (540, 860, 1.0, 1.02)


def s_cdmud(p):
    A = p.get("_a", {})
    g = arka.manzara()
    g += bina(560, 1180, .62)
    g += dv.kisi(170, 1960, .92, "kasketli", "bel", "endise", "kisi-dayi")
    g += dv.kisi(915, 1980, .98, "genc", "isaret", "mutlu", "kisi-usta")
    g += U + pop(hap(540, 470, "🤝 Kira değişti → müdürlüğe 📂", YESIL, "#fff", 40), A.get("is", 4), 540, 470)
    return g, (540, 1000, 1.0, 1.05)


def s_ckaydet(p):
    g, kam = ss.s_skaydet(p)
    A = p.get("_a", {})
    g += pop(hap(420, 470, "📤 Komşuna da gönder!", "#1565c0", "#fff", 36), A.get("gonder", 9999), 420, 470)
    return g, kam


def s_cbeyan(p):
    A = p.get("_a", {})
    g = zemin_krem()
    # sol: kâğıt
    g += ('<g transform="translate(270 680)"><rect x="-200" y="-200" width="400" height="400" rx="22" fill="#fff" stroke="#90a4ae" stroke-width="6" filter="url(#golge)"/>'
          '<text x="0" y="-130" text-anchor="middle" font-size="40" font-weight="900" fill="#14281A">📄 KÂĞITTA</text>'
          '<rect x="-160" y="-90" width="320" height="12" rx="6" fill="#cfd8dc"/><rect x="-160" y="-60" width="240" height="12" rx="6" fill="#cfd8dc"/>'
          '<rect x="-170" y="-10" width="340" height="110" rx="16" fill="#fff8e1" stroke="#E2B654" stroke-width="5"/>'
          '<text x="0" y="62" text-anchor="middle" font-size="46" font-weight="900" fill="#14281A">BUĞDAY</text>'
          '<text x="0" y="170" text-anchor="middle" font-size="70">🌾</text></g>')
    # sağ: tarla
    g += ('<g transform="translate(810 680)"><rect x="-200" y="-200" width="400" height="400" rx="22" fill="#dcedc8" stroke="#689f38" stroke-width="6" filter="url(#golge)"/>'
          '<text x="0" y="-130" text-anchor="middle" font-size="40" font-weight="900" fill="#14281A">🚜 TARLADA</text>'
          '<rect x="-200" y="120" width="400" height="80" fill="#8d6e63"/>'
          + "".join(basak(-150 + k * 60, 130, .48, "arpa") for k in range(6)) +
          '<rect x="-110" y="-90" width="220" height="70" rx="14" fill="#fff" stroke="#689f38" stroke-width="4"/>'
          '<text x="0" y="-41" text-anchor="middle" font-size="42" font-weight="900" fill="#14281A">ARPA</text></g>')
    g += pop('<g><circle cx="540" cy="680" r="70" fill="#2F5737" stroke="#fff" stroke-width="8" filter="url(#golge)"/><text x="540" y="712" text-anchor="middle" font-size="96" font-weight="900" fill="#fff">=</text></g>',
             A.get("ayni", 9999), 540, 680)
    g += pop('<g><circle cx="540" cy="680" r="76" fill="#c62828" stroke="#fff" stroke-width="8" filter="url(#golge)"/><text x="540" y="712" text-anchor="middle" font-size="96" font-weight="900" fill="#fff">≠</text></g>',
             A.get("arpa", 9999), 540, 680)
    g += pop(hap(540, 960, "❌ Beyan tutmazsa destek gider", KIRMIZI, "#fff", 38), A.get("gider", 9999), 540, 960)
    g += pop(hap(540, 1075, "🔄 Ekimini değiştirdin mi?", "#3e2723", "#fff", 34), A.get("degis", 9999), 540, 1075)
    g += pop(hap(540, 1180, "🌸 Baharda ürün güncelleme döneminde düzelt", YESIL, "#fff", 30), A.get("bahar", 9999), 540, 1180)
    g += U + ss.rozet(3, 3, "#b8860b") + dv.baslik("3. BEYAN = TARLA", YESIL)
    return g, (540, 860, 1.0, 1.02)


def s_cson(p):
    A = p.get("_a", {})
    g = zemin_krem()
    for i, d in enumerate(["28", "29", "30", "31"]):
        x = 210 + i * 220
        son = d == "31"
        g += (f'<g transform="translate({x} 560)"><rect x="-90" y="-100" width="180" height="200" rx="18" fill="#fff" stroke="{"#c62828" if son else "#90a4ae"}" stroke-width="{8 if son else 5}" filter="url(#golge)"/>'
              f'<path d="M-90 -50 V-82 Q-90 -100 -72 -100 H72 Q90 -100 90 -82 V-50 Z" fill="{"#c62828" if son else "#78909c"}"/>'
              '<text x="0" y="-62" text-anchor="middle" font-size="24" font-weight="900" fill="#fff">ARALIK</text>'
              f'<text x="0" y="62" text-anchor="middle" font-size="96" font-weight="900" fill="{"#c62828" if son else "#14281A"}">{d}</text></g>')
    g += pop(hap(540, 790, "⏳ Son günlerde sistem yoğunlaşıyor", KIRMIZI, "#fff", 34), A.get("yogun", 9999), 540, 790)
    kart = lambda y, e, t: (f'<g><rect x="120" y="{y}" width="840" height="110" rx="28" fill="#fff" stroke="#1565c0" stroke-width="6" filter="url(#golge)"/>'
                            f'<text x="200" y="{y+74}" text-anchor="middle" font-size="62">{e}</text>'
                            f'<text x="260" y="{y+70}" font-size="40" font-weight="900" fill="#14281A">{t}</text></g>')
    g += pop(kart(900, "🛡️", "TARSİM sigortası"), A.get("tarsim", 9999), 540, 955)
    g += pop(kart(1030, "🏦", "Düşük faizli tarım kredisi"), A.get("kredi", 9999), 540, 1085)
    g += pop(hap(540, 1215, "👉 Hepsi için güncel ÇKS kaydı istenir", YESIL, "#fff", 32), A.get("istenir", 9999), 540, 1215)
    g += U + dv.baslik("SON GÜNE BIRAKMA", KIRMIZI)
    return g, (540, 860, 1.0, 1.02)


def kapak_cks(p):
    """Konuya özel kapak: bordo zemin, dev takvim yaprağı 31 ARALIK (kırmızı daire + SON GÜN damgası), büyük dertli Hasan Dayı."""
    g = ('<defs><linearGradient id="kc_z" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a0606"/><stop offset="1" stop-color="#7f1d1d"/></linearGradient></defs>'
         '<rect width="1080" height="1920" fill="url(#kc_z)"/>'
         + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" opacity=".05"/>' for x, y, r in [(150, 800, 160), (960, 760, 120), (880, 1700, 260)]))
    g += f'<g transform="translate(390 960) rotate(-6) scale(1.42)">{takvim(damga=True)}</g>'
    g += dv.kisi(850, 2000, .95, "kasketli", "bel", "endise", "kisi-dayi")
    return g


dv.KAPAK_GORSEL["cks"] = kapak_cks

dv.SAHNELER.update({"cdayi": s_cdayi, "csoru": s_csoru, "cuc": s_cuc, "cedevlet": s_cedevlet, "cmudurluk": s_cmudurluk,
                    "cdmud": s_cdmud, "ckaydet": s_ckaydet, "cbeyan": s_cbeyan, "cson": s_cson})
dv.ANIM_EK.update({
    "cdayi": lambda p, kt, n: {"kanca": 6},
    "csoru": lambda p, kt, n: {"kapanir": _kt(kt, "kapı", 40) - 3, "d0": _kt(kt, "mazot", 90) - 3, "d1": _kt(kt, "gübre", 105) - 3,
                               "d2": _kt(kt, "sertifikalı", 120) - 3, "d3": _kt(kt, "prim", 140) - 3, "alamaz": _kt(kt, "alamaz", 160) - 2},
    "cuc": lambda p, kt, n: {"uc": 4, "ucuncu": _kt(kt, "üçüncüsünü", 60) - 3},
    "cedevlet": lambda p, kt, n: {"yok": _kt(kt, "değişiklik", 20) - 3, "ara": _kt(kt, "arama", 120) - 3, "sec": _kt(kt, "Çiftçi", 160) - 3,
                                  "parsel": _kt(kt, "Parsellerine", 220) - 3, "urun": _kt(kt, "ekeceğin", 250) - 3, "onay": _kt(kt, "onayla", 280) - 3,
                                  "cebimde": _kt(kt, "Tarım", 300) - 3},
    "cmudurluk": lambda p, kt, n: {"ilk": _kt(kt, "ilk", 20) - 3, "tapu": _kt(kt, "tapun", 50) - 3, "kira": _kt(kt, "kira", 80) - 3,
                                   "yetmez": _kt(kt, "yetmez", 110) - 3, "evrak": _kt(kt, "Evrakla", 140) - 3, "sozlesme": _kt(kt, "Kiraladığın", 220) - 3},
    "cdmud": lambda p, kt, n: {"is": 4},
    "ckaydet": lambda p, kt, n: {"kaydet": _kt(kt, "kaydet", 8) - 2, "gonder": _kt(kt, "gönder", 90) - 3},
    "cbeyan": lambda p, kt, n: {"ayni": _kt(kt, "aynı", 40) - 3, "arpa": _kt(kt, "arpa", 110) - 3, "gider": _kt(kt, "gider", 130) - 3,
                                "degis": _kt(kt, "değiştirirsen", 160) - 3, "bahar": _kt(kt, "baharda", 190) - 3},
    "cson": lambda p, kt, n: {"son": 4, "yogun": _kt(kt, "yoğunlaşıyor", 60) - 6, "tarsim": _kt(kt, "TARSİM", 110) - 3,
                              "kredi": _kt(kt, "kredisi", 140) - 4, "istenir": _kt(kt, "isteniyor", 170) - 3},
})
dv.JS_EK += r"""
Object.assign(SAHNE,{
 cdayi(el,t){ clouds(el,t); sallan(el,t); balon(el,t); poplar(el,t); const k=$('.ctakvim',el); if(k){ const x=+k.dataset.x,y=+k.dataset.y;
   k.setAttribute('transform',`translate(${x} ${y+Math.sin(t*0.07)*8}) rotate(${6+Math.sin(t*0.05)*2}) scale(.78)`);} },
 csoru(el,t){ pipf(el,t); bslk(el,t); poplar(el,t); },
 cuc(el,t){ clouds(el,t); poplar(el,t); },
 cedevlet(el,t){ bslk(el,t); poplar(el,t); const A=JSON.parse(el.dataset.a||'{}'), O=A.onay??280;
   const o=$('.onay',el); if(o){ const q=Math.max(0,Math.min(1,(t-O)/8)); const s=1-0.08*Math.sin(q*Math.PI); o.setAttribute('transform',`translate(330 1158) scale(${s.toFixed(3)}) translate(-330 -1158)`);} },
 cmudurluk(el,t){ bslk(el,t); poplar(el,t); },
 cdmud(el,t){ clouds(el,t); poplar(el,t); },
 ckaydet(el,t){ SAHNE.skaydet(el,t); },
 cbeyan(el,t){ bslk(el,t); poplar(el,t); },
 cson(el,t){ bslk(el,t); poplar(el,t); },
});
"""
