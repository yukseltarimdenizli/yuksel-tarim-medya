"""Dayı Soruyor #25 — Makineye hibe alacaksan dur! (Kırsal Kalkınma Yatırım Programı, Tebliğ 2026/9; kullanıcı onayı 18.12.2026, storyboard).
Ürün reklamı YOK, yalnız imza. Kıyafet: kış haftası — dayı palto + atkı, usta mont. TİTREME/NEFES YOK, normal manzara (kullanıcı 18.12.2026: don bölümü geçti).
  hbdayi    soğuk tarla, dayının elinde pulluk faturası, "Devlete ➜"; kanca + balon
  hbsoru    usta: "Dur Dayı, dur!" 4 başlık ikonu (4.: hibeyi faiziyle geri ödeme)
  hbsira    1. ÖNCE SÖZLEŞME: başvuru → onay → sözleşme → makine; sözleşmeden önceki fatura ✗ (karşılanmaz, fesih)
  hbproje   2. PROJEYE HİBE: ahır / sera / işleme / depo kutusu içinde makine ✓
  hbdisi    2. (devam) kendi yürür (biçerdöver) ✗ (örgütler hariç); traktör: kendin al, ruhsat; ikinci el ✗
  hbpara    3. PARAYI ÖNCE SEN: %50–70 KDV dahil; kalan pay sende; iş → fatura → ödeme talebi; havale/EFT ✓ elden ✗
  hbbes     4. BEŞ YIL: son ödemeden 5 yıl; sat ✗ kirala ✗ amaç ✗; hibe faiziyle geri
  hbtakvim  2026: 29 Nisan–12 Haziran kapandı; 2027 takvimi açıklanmadı; dönemde tek proje; il/ilçe tarım müdürlüğü
  hbkapanis usta + "Sizin köyde hibe alan oldu mu?" + yarınki bölüm kartı + takip
Kapak: kapak_hibe (koyu turuncu zemin, dev pulluk + "HİBE %?" etiketi, büyük paltolu Hasan Dayı).
Kaynaklar: Tebliğ 2026/9 (RG 3.4.2026, 33213) md. 4(m), 11(19), 14, 18(1),(5), 19(1)(i),(2), 35(2),(3), 38(1),(2), 40(5);
2026 Uygulama esasları (kendi yürür yalnız örgütlerde, yalnızca kendi yürür içeren proje kapsam dışı) ve ekleri (traktör taahhütnamesi);
TRGM duyuru 29.04.2026 (başvuru 29 Nisan–12 Haziran 2026); Milli Gazete 15.12.2026 (2027 takvimi açıklanmadı). Sahne içeriği y <= 1270.
"""
import dayi_video as dv
import dayi
import soguk_sahneler as ss
from toprak_sahneler import pop, hap, zemin_krem, _kt
from kardes_sahneler import _nci
from ayaz_sahneler import yarin_karti, tik_daire
import arka
from cizel_sahneler import pulluk_govde
from sigorta_sahneler import cip

U = "<!--UST-->"
YESIL, KIRMIZI, KOYU, ALTIN, MAVI, TURUNCU = "#2F5737", "#c62828", "#14281A", "#E2B654", "#1565c0", "#bf5a12"


# ------------------------------------------------------------------ çizimler
def fatura(x, y, s=1.0, tarih=None, carpi=False):
    """Fatura kâğıdı; (x,y) merkez, ~320x420."""
    g = (f'<g transform="translate({x} {y}) scale({s})">'
         '<path d="M-160 -210 H160 V190 l-26 20 l-27 -20 l-27 20 l-27 -20 l-27 20 l-26 -20 l-27 20 l-27 -20 l-27 20 l-27 -20 l-26 20 L-160 190 Z" '
         'fill="#fffdf5" stroke="#14281A" stroke-width="7" stroke-linejoin="round" filter="url(#golge)"/>'
         '<text x="0" y="-145" text-anchor="middle" font-size="50" font-weight="900" fill="#14281A">FATURA</text>'
         '<rect x="-120" y="-122" width="240" height="8" rx="4" fill="#14281A"/>'
         + ('' if tarih else '<text x="-120" y="-60" font-size="32" font-weight="800" fill="#455a64">Pulluk</text>')
         + "".join(f'<rect x="-120" y="{-25 + k*42}" width="{240 - (k % 2)*70}" height="14" rx="7" fill="#cfd8dc"/>' for k in range(4))
         + '<text x="120" y="160" text-anchor="end" font-size="40" font-weight="900" fill="#14281A">TOPLAM ₺</text>')
    if tarih:
        g += (f'<text x="0" y="-74" text-anchor="middle" font-size="27" font-weight="900" fill="{KIRMIZI}">{tarih}</text>')
    if carpi:
        g += ('<g opacity=".92" transform="translate(0 60)"><circle r="110" fill="none" stroke="#c62828" stroke-width="22"/>'
              '<path d="M-85 85 L85 -85" stroke="#c62828" stroke-width="22" stroke-linecap="round"/></g>')
    return g + '</g>'


def ikon_kart(x, y, emo, ad, renk, w=200, h=200, fs=30):
    return (f'<g><rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="28" fill="#fff" stroke="{renk}" stroke-width="7" filter="url(#golge)"/>'
            f'<text x="{x}" y="{y+18}" text-anchor="middle" font-size="84">{emo}</text>'
            f'<text x="{x}" y="{y+h/2-18}" text-anchor="middle" font-size="{fs}" font-weight="900" fill="#14281A">{ad}</text></g>')


def satir2(x, y, w, emo, metin, ok, alt=None, h=110):
    renk = YESIL if ok else KIRMIZI
    g = (f'<g><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="26" fill="#fff" stroke="{renk}" stroke-width="6" filter="url(#golge)"/>'
         f'<text x="{x+26}" y="{y+(70 if not alt else 62)}" font-size="52">{emo}</text>'
         f'<text x="{x+104}" y="{y+(68 if not alt else 50)}" font-size="40" font-weight="900" fill="#14281A">{metin}</text>')
    if alt:
        g += f'<text x="{x+104}" y="{y+92}" font-size="30" font-weight="800" fill="{renk}">{alt}</text>'
    return g + tik_daire(x + w - 52, y + h / 2, ok, 34) + '</g>'


def ok_sag(x, y, renk="#14281A"):
    return f'<path d="M{x} {y} h46 m-18 -20 l20 20 l-20 20" stroke="{renk}" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'


# ------------------------------------------------------------------ sahneler
def s_hbdayi(p):
    A = p.get("_a", {})
    g = arka.manzara()
    g += f'<g class="hbfat" transform="translate(790 1000) rotate(6)">{fatura(0, 0, 1.05)}</g>'
    g += pop(hap(790, 740, "Devlete ➜ 📮", TURUNCU, "#fff", 40), A.get("kanca", 6) + 20, 790, 740)
    g += dv.kisi(300, 2050, 1.42, "kasketli_palto", "isaret", "mutlu", "kisi-dayi")
    g += U
    if p.get("kanca"):
        g += pop(hap(540, 196, p["kanca"], KIRMIZI, "#fff", 34), A.get("kanca", 6), 540, 196)
    g += '<g class="balon" data-x="540" data-y="420">' + dayi.balon(70, 250, 940, 300, p.get("balon", ["?"]), 300, 640, 52) + '</g>'
    return g, (400, 900, 1.0, 1.08)


DORT = [("✍️", "Sıra"), ("🏗️", "Proje"), ("💳", "Para"), ("🔒", "Beş yıl")]


def s_hbsoru(p):
    A = p.get("_a", {})
    g = arka.manzara()
    g += dv.kisi(150, 1960, .92, "kasketli_palto", "bel", "endise", "kisi-dayi")
    g += dv.kisi(915, 1980, .98, "genc_mont", "isaret", "mutlu", "kisi-usta")
    g += U + pop('<g><rect x="90" y="430" width="900" height="130" rx="65" fill="#fff" stroke="#c62828" stroke-width="7" filter="url(#golge)"/>'
                 '<text x="540" y="516" text-anchor="middle" font-size="50" font-weight="900" fill="#c62828">✋ Dur Dayı, dur!</text></g>', A.get("cek", 9999), 540, 495)
    for i, (e, ad) in enumerate(DORT):
        x = 165 + i * 250
        son = i == 3
        g += pop(f'<g><circle cx="{x}" cy="690" r="74" fill="{KIRMIZI if son else TURUNCU}" stroke="{ALTIN}" stroke-width="6" filter="url(#golge)"/>'
                 f'<text x="{x}" y="714" text-anchor="middle" font-size="64">{e}</text>'
                 f'<text x="{x}" y="806" text-anchor="middle" font-size="32" font-weight="900" fill="#14281A" stroke="#fff" stroke-width="6" paint-order="stroke">{ad}</text></g>', A.get("dort", 9999) + i * 6, x, 690)
    g += pop(hap(540, 890, "⭐ 4.: Hibeyi faiziyle geri ödeme!", KOYU, "#FFD54F", 38), A.get("bilen", 9999), 540, 890)
    return g, (540, 900, 1.0, 1.05)


SIRA = [("📝", "Başvuru", "başvuru"), ("✅", "Onay", "onay"), ("✍️", "Sözleşme", "sözleşme"), ("🚜", "Makine", "makine")]


def s_hbsira(p):
    A = p.get("_a", {})
    g = zemin_krem()
    for i, (e, ad, k) in enumerate(SIRA):
        x = 165 + i * 250
        son = i == 3
        g += pop(ikon_kart(x, 560, e, ad, ALTIN if son else YESIL, 205, 200, 31), A.get(k, 9999), x, 560)
        if i < 3:
            g += pop(f'<g>{ok_sag(x + 104, 560)}</g>', A.get(k, 9999) + 4, x + 125, 560)
    g += pop(hap(800, 700, "Makine EN SON!", YESIL, "#fff", 36), A.get("son", 9999), 800, 700)
    g += pop('<g><rect x="90" y="770" width="900" height="480" rx="30" fill="#ffebee" stroke="#c62828" stroke-width="7" filter="url(#golge)"/></g>', A.get("once", 9999), 540, 1010)
    g += pop(fatura(270, 1010, .92, "Sözleşmeden ÖNCE", True), A.get("once", 9999), 270, 1010)
    g += pop('<g><text x="475" y="885" font-size="38" font-weight="900" fill="#14281A">Sözleşmeden önce</text>'
             '<text x="475" y="935" font-size="38" font-weight="900" fill="#14281A">yapılan harcama:</text>'
             '<text x="475" y="1005" font-size="46" font-weight="900" fill="#c62828">KARŞILANMAZ</text></g>', A.get("karsi", 9999), 700, 940)
    g += pop('<g><text x="475" y="1105" font-size="38" font-weight="900" fill="#14281A">Fatura tarihi önceyse:</text>'
             '<text x="475" y="1170" font-size="46" font-weight="900" fill="#c62828">SÖZLEŞME FESİH</text></g>', A.get("fesih", 9999), 700, 1130)
    g += U + ss.rozet(1, 4, YESIL) + dv.baslik("1. ÖNCE SÖZLEŞME, SONRA MAKİNE", YESIL, fs=48)
    return g, (540, 860, 1.0, 1.02)


PROJE = [("🐄", "Ahır", "ahır"), ("🌱", "Sera", "sera"), ("🏭", "İşleme", "işleme"), ("🏬", "Depo", "depolama")]


def s_hbproje(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += pop('<g><rect x="90" y="440" width="900" height="300" rx="30" fill="#fff" stroke="#c62828" stroke-width="7" stroke-dasharray="24 14" filter="url(#golge)"/>'
             '<text x="540" y="520" text-anchor="middle" font-size="44" font-weight="900" fill="#14281A">Tek başına makine 🚜</text>'
             f'{tik_daire(540, 630, False, 52)}'
             '<text x="540" y="720" text-anchor="middle" font-size="34" font-weight="900" fill="#c62828">hibe için yetmez</text></g>', A.get("tek", 9999), 540, 590)
    g += pop('<g><rect x="90" y="780" width="900" height="470" rx="30" fill="#fff" stroke="#2F5737" stroke-width="8" filter="url(#golge)"/>'
             '<text x="540" y="850" text-anchor="middle" font-size="42" font-weight="900" fill="#2F5737">📦 Üretim içeren PROJE</text></g>', A.get("proje", 9999), 540, 1010)
    for i, (e, ad, k) in enumerate(PROJE):
        x = 210 + i * 220
        g += pop(ikon_kart(x, 975, e, ad, YESIL, 180, 170, 30), A.get(k, 9999), x, 975)
    g += pop('<g><rect x="190" y="1095" width="700" height="120" rx="60" fill="#e8f5e9" stroke="#2F5737" stroke-width="5"/>'
             '<text x="270" y="1175" font-size="60">🚜</text><text x="370" y="1172" font-size="42" font-weight="900" fill="#14281A">+ makine</text>'
             f'{tik_daire(800, 1155, True, 38)}</g>', A.get("parca", 9999), 540, 1155)
    g += U + ss.rozet(2, 4, MAVI) + dv.baslik("2. HİBE PROJEYE VERİLİR", MAVI)
    return g, (540, 860, 1.0, 1.02)


def s_hbdisi(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += pop(satir2(90, 450, 900, "🌾", "Kendi yürür makine", False, "biçerdöver gibi · hibe dışı", 130), A.get("kendi", 9999), 540, 515)
    g += pop(hap(540, 630, "İstisna: kooperatif gibi tarımsal örgütler", KOYU, "#FFD54F", 32), A.get("istisna", 9999), 540, 630)
    g += pop('<g><rect x="90" y="700" width="900" height="330" rx="30" fill="#fff8e1" stroke="#e65100" stroke-width="7" filter="url(#golge)"/>'
             '<text x="140" y="790" font-size="70">🚜</text>'
             '<text x="250" y="775" font-size="40" font-weight="900" fill="#14281A">Yeni tesiste traktörü</text>'
             '<text x="250" y="830" font-size="40" font-weight="900" fill="#e65100">KENDİN alırsın</text>'
             '<text x="140" y="905" font-size="34" font-weight="900" fill="#14281A">✍️ Taahhüt veriyorsun</text>'
             '<text x="140" y="975" font-size="34" font-weight="900" fill="#14281A">📄 Ruhsat yoksa → ödeme yok</text></g>', A.get("traktör", 9999), 540, 865)
    g += pop(satir2(90, 1070, 900, "♻️", "İkinci el makine", False, "hibe dışı · makine yeni olacak", 130), A.get("ikinci", 9999), 540, 1135)
    g += U + ss.rozet(2, 4, MAVI) + dv.baslik("2. HİBE PROJEYE VERİLİR", MAVI)
    return g, (540, 860, 1.0, 1.02)


def s_hbpara(p):
    A = p.get("_a", {})
    g = zemin_krem()
    # yüzde çubuğu
    g += pop('<g><rect x="90" y="440" width="900" height="250" rx="30" fill="#fff" stroke="#2F5737" stroke-width="7" filter="url(#golge)"/>'
             '<text x="130" y="505" font-size="38" font-weight="900" fill="#14281A">Hibe <tspan fill="#2F5737">%50 – %70</tspan> · KDV dahil</text>'
             '<rect x="130" y="545" width="820" height="90" rx="20" fill="#eceff1"/>'
             '<rect class="hbbar" data-t="' + str(int(A.get("yuzde", 9999))) + '" data-w="574" x="130" y="545" width="0" height="90" rx="20" fill="#2F5737"/>'
             '<text x="180" y="605" font-size="38" font-weight="900" fill="#fff">HİBE</text>'
             '</g>', A.get("yuzde", 9999), 540, 565)
    g += pop('<g><rect x="704" y="545" width="246" height="90" rx="20" fill="#c62828"/><text x="827" y="603" text-anchor="middle" font-size="38" font-weight="900" fill="#fff">SEN 💪</text></g>',
             A.get("kalan", 9999), 827, 590)
    akis = [("🔨", "İş yapılır", "iş"), ("🧾", "Fatura", "fatura"), ("📨", "Ödeme talebi", "talebi")]
    for i, (e, ad, k) in enumerate(akis):
        x = 215 + i * 325
        g += pop(ikon_kart(x, 830, e, ad, MAVI, 250, 190, 30), A.get(k, 9999), x, 830)
        if i < 2:
            g += pop(f'<g>{ok_sag(x + 130, 830, MAVI)}</g>', A.get(k, 9999) + 4, x + 150, 830)
    g += pop(satir2(90, 975, 900, "🏦", "Bankadan havale / EFT", True, None, 120), A.get("banka", 9999), 540, 1035)
    g += pop(satir2(90, 1120, 900, "💵", "Elden ödeme", False, None, 120), A.get("elden", 9999), 540, 1180)
    g += U + ss.rozet(3, 4, TURUNCU) + dv.baslik("3. PARAYI ÖNCE SEN ÇIKARIRSIN", TURUNCU, fs=48)
    return g, (540, 860, 1.0, 1.02)


def s_hbbes(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += pop('<g><rect x="90" y="440" width="900" height="300" rx="30" fill="#fff" stroke="#c62828" stroke-width="7" filter="url(#golge)"/>'
             '<text x="540" y="510" text-anchor="middle" font-size="36" font-weight="900" fill="#14281A">Son ödemeden itibaren</text></g>', A.get("son", 9999), 540, 590)
    for i in range(5):
        x = 190 + i * 175
        g += pop(f'<g><rect x="{x-75}" y="545" width="150" height="160" rx="20" fill="#c62828"/>'
                 f'<rect x="{x-75}" y="545" width="150" height="44" rx="20" fill="#7f1010"/>'
                 f'<text x="{x}" y="660" text-anchor="middle" font-size="72" font-weight="900" fill="#fff">{i+1}</text>'
                 f'<text x="{x}" y="580" text-anchor="middle" font-size="26" font-weight="900" fill="#fff">YIL</text></g>', A.get("bes", 9999) + i * 5, x, 625)
    for i, (e, ad, k) in enumerate([("🏷️", "Satamazsın", "satamazsın"), ("🤝", "Kiralayamazsın", "kiralayamazsın"), ("🔄", "Amacını değiştiremezsin", "amacını")]):
        y = 780 + i * 125
        g += pop(satir2(90, y, 900, e, ad, False, None, 105), A.get(k, 9999), 540, y + 52)
    g += pop('<g><rect x="90" y="1160" width="900" height="110" rx="30" fill="#14281A" filter="url(#golge)"/>'
             '<text x="540" y="1232" text-anchor="middle" font-size="44" font-weight="900" fill="#FFD54F">💸 Hibe FAİZİYLE geri alınır!</text></g>', A.get("geri", 9999), 540, 1215)
    g += U + ss.rozet(4, 4, KIRMIZI) + dv.baslik("4. BEŞ YIL DOKUNMAYACAKSIN", KIRMIZI, fs=52)
    return g, (540, 860, 1.0, 1.02)


def s_hbtakvim(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += pop('<g><rect x="90" y="440" width="430" height="330" rx="30" fill="#fff" stroke="#78909c" stroke-width="7" filter="url(#golge)"/>'
             '<text x="305" y="520" text-anchor="middle" font-size="56" font-weight="900" fill="#14281A">2026</text>'
             '<text x="305" y="590" text-anchor="middle" font-size="32" font-weight="800" fill="#455a64">29 Nisan – 12 Haziran</text>'
             '<rect x="160" y="630" width="290" height="90" rx="45" fill="#78909c"/>'
             '<text x="305" y="690" text-anchor="middle" font-size="40" font-weight="900" fill="#fff">🔒 KAPANDI</text></g>', A.get("kapandi", 9999), 305, 605)
    g += pop('<g><rect x="560" y="440" width="430" height="330" rx="30" fill="#fff" stroke="#e65100" stroke-width="7" filter="url(#golge)"/>'
             '<text x="775" y="520" text-anchor="middle" font-size="56" font-weight="900" fill="#14281A">2027</text>'
             '<text x="775" y="590" text-anchor="middle" font-size="32" font-weight="800" fill="#455a64">Takvim</text>'
             '<rect x="610" y="630" width="330" height="90" rx="45" fill="#e65100"/>'
             '<text x="775" y="690" text-anchor="middle" font-size="36" font-weight="900" fill="#fff">❓ AÇIKLANMADI</text></g>', A.get("yedi", 9999), 775, 605)
    g += pop('<g><rect x="90" y="810" width="900" height="150" rx="30" fill="#fff" stroke="#2F5737" stroke-width="7" filter="url(#golge)"/>'
             '<text x="150" y="905" font-size="64">☝️</text>'
             '<text x="250" y="875" font-size="40" font-weight="900" fill="#14281A">Bir dönemde, ülke genelinde</text>'
             '<text x="250" y="928" font-size="40" font-weight="900" fill="#2F5737">TEK PROJE</text></g>', A.get("tek", 9999), 540, 885)
    g += pop('<g><rect x="90" y="1000" width="900" height="250" rx="30" fill="#14281A" filter="url(#golge)"/>'
             '<text x="540" y="1075" text-anchor="middle" font-size="40" font-weight="900" fill="#FFD54F">📢 İlan çıkınca danış:</text>'
             '<text x="540" y="1145" text-anchor="middle" font-size="44" font-weight="900" fill="#fff">İl / İlçe Tarım Müdürlüğü</text>'
             '<text x="540" y="1210" text-anchor="middle" font-size="30" font-weight="800" fill="#cfd8dc">Şartlar her dönem tebliğle değişebilir</text></g>', A.get("ilan", 9999), 540, 1125)
    g += U + dv.baslik("📅 BAŞVURU NE ZAMAN?", KOYU)
    return g, (540, 860, 1.0, 1.02)


def s_hbkapanis(p):
    A = p.get("_a", {})
    g = '<rect width="1080" height="1920" fill="#2F5737"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#36633f"/>' for x, y, r in [(100, 700, 120), (1000, 1500, 200), (960, 300, 70)])
    g += '<rect x="0" y="1300" width="1080" height="620" fill="#264a2e"/>'
    g += ('<text x="540" y="400" text-anchor="middle" font-size="60" font-weight="900" fill="#fff">Sizin köyde</text>'
          '<text x="540" y="480" text-anchor="middle" font-size="60" font-weight="900" fill="#FFD54F">hibe alan oldu mu? 🤔</text>'
          '<text x="540" y="568" text-anchor="middle" font-size="44" font-weight="800" fill="#fff">Yorumlara yazın 💬</text>')
    g += yarin_karti(p, A, "Traktörünün ömrünü yarıya", "indiren 3 alışkanlık! 🚜")
    g += dv.kisi(300, 1860, .95, "genc_mont", "salla", "mutlu", "kisi-usta")
    g += ('<g class="takip" transform="translate(600 880)"><rect class="btn" width="400" height="110" rx="55" fill="#FE2C55" filter="url(#golge)"/>'
          '<text class="btnyazi" x="200" y="74" text-anchor="middle" font-size="50" font-weight="900" fill="#fff">+ Takip et</text><text class="el" x="230" y="200" font-size="110">👆</text></g>')
    return g, (540, 1100, 1.0, 1.03)


def s_hbtepki(p):
    g = arka.manzara()
    g += dv.kisi(820, 1420, .8, "genc_mont", "basparmak", "mutlu", "kisi-usta")
    g += dv.kisi(300, 1700, 1.1, "kasketli_palto", "basparmak", "mutlu", "kisi-dayi")
    g += U + '<g class="balon" data-x="540" data-y="380">' + dayi.balon(60, 230, 960, 280, p.get("balon", ["?"]), 280, 600, 62) + '</g>'
    return g, (540, 1100, 1.1, 1.0)


def kapak_hibe(p):
    """Konuya özel kapak: koyu turuncu zemin; dev pulluk + 'HİBE %?' etiketi; büyük paltolu Hasan Dayı."""
    g = ('<defs><linearGradient id="kh_z" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a1604"/><stop offset=".6" stop-color="#8a3b0c"/><stop offset="1" stop-color="#c0621a"/></linearGradient></defs>'
         '<rect width="1080" height="1920" fill="url(#kh_z)"/>'
         + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" opacity=".05"/>' for x, y, r in [(150, 820, 160), (960, 760, 120), (880, 1700, 260)])
         + '<rect x="0" y="1330" width="1080" height="590" fill="#5d3a1a" opacity=".55"/>')
    # pulluk: kırmızı şase + 3 kulaklı gövde (cizel_sahneler.pulluk_govde)
    g += ('<g transform="translate(10 1190) scale(.92)">'
          '<path d="M60 -250 L560 -250" stroke="#7f1010" stroke-width="54" stroke-linecap="round"/>'
          '<path d="M60 -250 L560 -250" stroke="#c62828" stroke-width="38" stroke-linecap="round"/>'
          '<path d="M560 -250 L640 -420 L700 -250 Z" fill="none" stroke="#14281A" stroke-width="16" stroke-linejoin="round"/>'
          + "".join(pulluk_govde(x, 40, .95) for x in (20, 200, 380)) + '</g>')
    g += ('<g transform="translate(330 760) rotate(-8)"><path d="M-250 -95 H170 L250 0 L170 95 H-250 Z" fill="#FFD54F" stroke="#fff" stroke-width="10" filter="url(#golge)"/>'
          '<circle cx="180" cy="0" r="18" fill="#3a1604"/>'
          '<text x="-40" y="36" text-anchor="middle" font-size="104" font-weight="900" fill="#c62828">HİBE %?</text></g>')
    g += dv.kisi(850, 2000, .95, "kasketli_palto", "bel", "endise", "kisi-dayi")
    return g


dv.KAPAK_GORSEL["hibe"] = kapak_hibe

dv.SAHNELER.update({"hbdayi": s_hbdayi, "hbsoru": s_hbsoru, "hbsira": s_hbsira, "hbproje": s_hbproje, "hbdisi": s_hbdisi,
                    "hbpara": s_hbpara, "hbbes": s_hbbes, "hbtakvim": s_hbtakvim, "hbkapanis": s_hbkapanis, "hbtepki": s_hbtepki})
dv.ANIM_EK.update({
    "hbdayi": lambda p, kt, n: {"kanca": 6},
    "hbsoru": lambda p, kt, n: {"cek": 4, "dort": _kt(kt, "dört", 60) - 3, "bilen": _kt(kt, "dördüncüsünü", 100) - 3},
    "hbsira": lambda p, kt, n: {"başvuru": _nci(p, "başvuru", 0, 300) - 2, "onay": _kt(kt, "onay", 320) - 2,
                                "sözleşme": _nci(p, "sözleşme", 0, 20) - 2, "makine": _nci(p, "makine", 0, 40) - 2,
                                "son": _nci(p, "son", 1, 380) - 2, "once": _kt(kt, "hibe", 40) - 3, "karsi": _kt(kt, "karşılanmaz", 90) - 4,
                                "fesih": _kt(kt, "feshedilir", 180) - 6},
    "hbproje": lambda p, kt, n: {"tek": _kt(kt, "tek", 30) - 3, "proje": _kt(kt, "projeye", 60) - 3, "ahır": _kt(kt, "ahır", 110) - 2,
                                 "sera": _kt(kt, "sera", 125) - 2, "işleme": _kt(kt, "işleme", 140) - 2, "depolama": _kt(kt, "depolama", 155) - 2,
                                 "parca": _kt(kt, "parçasıysa", 220) - 3},
    "hbdisi": lambda p, kt, n: {"kendi": _kt(kt, "biçerdöver", 20) - 3, "istisna": _kt(kt, "istisna", 90) - 3, "traktör": _kt(kt, "yeni", 160) - 3,
                                "ikinci": _kt(kt, "ikinci", 320) - 3},
    "hbpara": lambda p, kt, n: {"yuzde": _kt(kt, "yüzde", 60) - 3, "kalan": _kt(kt, "kalan", 100) - 3, "iş": _kt(kt, "iş", 150) - 2,
                                "fatura": _kt(kt, "fatura", 165) - 2, "talebi": _kt(kt, "ödeme", 140) - 2, "banka": _kt(kt, "banka", 220) - 3,
                                "elden": _kt(kt, "elden", 280) - 3},
    "hbbes": lambda p, kt, n: {"son": _kt(kt, "son", 60) - 3, "bes": _nci(p, "beş", 1, 80) - 3, "satamazsın": _kt(kt, "satamazsın", 110) - 2,
                               "kiralayamazsın": _kt(kt, "kiralayamazsın", 130) - 2, "amacını": _kt(kt, "amacını", 150) - 2,
                               "geri": _kt(kt, "yaparsan", 190) - 3},
    "hbtakvim": lambda p, kt, n: {"kapandi": _kt(kt, "kapandı", 60) - 6, "yedi": _kt(kt, "takvimi", 110) - 4, "tek": _kt(kt, "tek", 170) - 4,
                                  "ilan": _kt(kt, "çıkınca", 220) - 6},
    "hbkapanis": lambda p, kt, n: {"yarin": _kt(kt, "yarınki", 60) - 3, "tap": _kt(kt, "takip", n - 40)},
})
dv.JS_EK += r"""
Object.assign(SAHNE,{
 hbdayi(el,t){ clouds(el,t); balon(el,t); poplar(el,t); const f=$('.hbfat',el); if(f) f.setAttribute('transform',`translate(790 1000) rotate(${(6+Math.sin(t*0.22)*5).toFixed(2)})`); },
 hbsoru(el,t){ clouds(el,t); poplar(el,t); },
 hbtepki(el,t){ clouds(el,t); balon(el,t); },
 hbsira(el,t){ bslk(el,t); poplar(el,t); },
 hbproje(el,t){ bslk(el,t); poplar(el,t); },
 hbdisi(el,t){ bslk(el,t); poplar(el,t); },
 hbpara(el,t){ bslk(el,t); poplar(el,t); const b=$('.hbbar',el); if(b){ const T=+b.dataset.t; const q=Math.max(0,Math.min(1,(t-T)/18)); b.setAttribute('width',(+b.dataset.w*q).toFixed(0)); } },
 hbbes(el,t){ bslk(el,t); poplar(el,t); },
 hbtakvim(el,t){ bslk(el,t); poplar(el,t); },
 hbkapanis(el,t){ SAHNE.mkapanis(el,t); poplar(el,t); },
});
"""
