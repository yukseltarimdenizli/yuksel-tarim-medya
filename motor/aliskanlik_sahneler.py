"""Dayı Soruyor #26 — Traktörünün ömrünü yarıya indiren 3 alışkanlık (kullanıcı onayı 19.12.2026, storyboard).
Kaynaklar: IH 2404 / NorTrac / Solis kılavuzları (debriyaja ayak dayama, yarım debriyaj → balata + rulman erken aşınır; tam bas / tam bırak);
Kubota B2410/B2630 + Kubota Avustralya günlük kontrol (düz yer, motor kapalı, el freni; motor yağı, şanzıman yağı, soğutma suyu, ızgara/radyatör,
tozlu yerde hava filtresi tahliye valfi, sızıntı); Kubota L3240 / Mahindra 4010 / Deere 5M (silindir sonuna dayanınca kolu tutma → yağ emniyet
valfinden geçer, ısınır; ısınan hidrolik yağı arıza). Videoda "yüzde elli" gibi oran VERİLMEZ (kaynakta yok).
Titreme/nefes/soğuk zemin YOK (kullanıcı 18.12.2026); kıyafet: dayı palto, usta mont. Sonda LS MT3.40 köprüsü (kullanıcı isteği 19.12.2026).
  tkdayi    tarla + traktör; dayı soruyor (balon), kanca
  tksoru    usta: 3 numaralı ikon, 3. "Ustalar bile!"
  tkdeb     1. debriyaj: pedal + bot, yarım tutar → kayar → ısınır → aşınır (balata + rulman)
  tkdeb2    1. (devam) doğrusu: yavaş bırak, ayağı çek; ya tam bas ya tam bırak
  tkkontrol 2. günlük kontrol listesi (6 madde) + düz yer / motor kapalı / el freni
  tkhid     3. hidrolik kol: silindir dayandı, kol tutuluyor → emniyet valfi → yağ ısınır → arıza; kolu bırak
  tkozet    üç kart özet
  tkkapanis "Sizin traktör kaç yaşında?" + takip (yarınki bölüm kartı YOK: Cuma'dan sonra hafta sonu)
  tktepki   titremesiz tepki (hibe_sahneler.s_hbtepki)
Kapak: kapak_aliskanlik (koyu petrol yeşili zemin, büyük traktör, yarısı boşalmış "ÖMÜR" pili, endişeli Hasan Dayı).
"""
import dayi_video as dv
import dayi
import arka
import cizim
import soguk_sahneler as ss
from toprak_sahneler import pop, hap, zemin_krem, _kt
from kardes_sahneler import _nci
from ayaz_sahneler import tik_daire
from hibe_sahneler import s_hbtepki, ikon_kart, satir2

U = "<!--UST-->"
YESIL, KIRMIZI, KOYU, ALTIN, MAVI, TURUNCU, PETROL = "#2F5737", "#c62828", "#14281A", "#E2B654", "#1565c0", "#bf5a12", "#0f5257"


def traktor_g(x, y, s, cls="tktrk"):
    return f'<g class="{cls}" transform="translate({x} {y}) scale({s})">{cizim.traktor("normal")}</g>'


def pil(x, y, w, h, oran, etiket="ÖMÜR", cls=""):
    """Pil: sol üst (x,y); oran 0-1 dolu (kırmızı)."""
    return (f'<g class="{cls}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="#fff" stroke="#fff" stroke-width="10" filter="url(#golge)"/>'
            f'<rect x="{x+w}" y="{y+h*0.3}" width="26" height="{h*0.4}" rx="8" fill="#fff"/>'
            f'<rect x="{x+12}" y="{y+12}" width="{w-24}" height="{h-24}" rx="14" fill="#cfd8dc"/>'
            f'<rect class="pildolu" x="{x+12}" y="{y+12}" width="{(w-24)*oran:.0f}" height="{h-24}" rx="14" fill="#e53935"/>'
            + "".join(f'<path d="M{x+12+(w-24)*k/4:.0f} {y+12} V{y+h-12}" stroke="#fff" stroke-width="6"/>' for k in (1, 2, 3))
            + f'<text x="{x+w/2}" y="{y+h/2+22}" text-anchor="middle" font-size="64" font-weight="900" fill="#14281A" stroke="#fff" stroke-width="8" paint-order="stroke">{etiket}</text></g>')


def pedal_sahne(x, y, ayak=True):
    """Yandan debriyaj pedalı (sol) + çizme; (x,y) pedal mafsalı."""
    g = (f'<g transform="translate({x} {y})">'
         '<rect x="-30" y="-30" width="60" height="60" rx="14" fill="#455a64"/>'
         '<path d="M0 0 L170 250" stroke="#37474f" stroke-width="34" stroke-linecap="round"/>'
         '<rect x="120" y="240" width="150" height="40" rx="12" fill="#263238" transform="rotate(-20 195 260)"/>'
         '<circle r="16" fill="#90a4ae"/>')
    if ayak:
        g += ('<g class="cizme" transform="translate(190 236) rotate(-20) scale(.62)">'
              '<path d="M-40 -260 L40 -260 L50 -40 L170 -30 Q210 -20 205 30 L-60 30 Q-70 0 -55 -40 Z" fill="#4e342e" stroke="#2e1d19" stroke-width="8"/>'
              '<path d="M-60 30 L205 30" stroke="#1b1b1b" stroke-width="18"/></g>')
    return g + '</g>'


def disk(cx, cy, r, sicak=False, cls="tkdisk"):
    renk = "url(#tk_sicak)" if sicak else "#8d6e63"
    return (f'<g class="{cls}" transform="translate({cx} {cy})">'
            f'<circle r="{r}" fill="#78909c" stroke="#37474f" stroke-width="10"/>'
            f'<circle r="{r*0.82}" fill="{renk}"/>'
            f'<circle r="{r*0.42}" fill="#b0bec5" stroke="#37474f" stroke-width="8"/>'
            f'<circle r="{r*0.14}" fill="#37474f"/>'
            + "".join(f'<rect x="{-r*0.05:.0f}" y="{-r*0.8:.0f}" width="{r*0.1:.0f}" height="{r*0.36:.0f}" fill="#5d4037" transform="rotate({a})"/>' for a in range(0, 360, 45))
            + '</g>')


SICAK_DEFS = ('<defs><radialGradient id="tk_sicak"><stop offset=".45" stop-color="#ffeb3b"/><stop offset=".75" stop-color="#ff7043"/>'
              '<stop offset="1" stop-color="#b71c1c"/></radialGradient></defs>')


def silindir(x, y, uzama, kol_tut=True):
    """Hidrolik şema (tek sıra): yağ tankı, valf + kol, silindir (uzama 0-1). Yerel y: -150..110."""
    g = f'<g transform="translate({x} {y})">'
    g += ('<rect x="0" y="10" width="150" height="90" rx="16" fill="#ffe082" stroke="#14281A" stroke-width="6"/>'
          '<text x="75" y="68" text-anchor="middle" font-size="30" font-weight="900" fill="#14281A">YAĞ</text>'
          '<path d="M150 55 H190" stroke="#ffb300" stroke-width="16"/>'
          '<rect x="190" y="0" width="190" height="110" rx="16" fill="#90a4ae" stroke="#14281A" stroke-width="6"/>'
          '<text x="285" y="68" text-anchor="middle" font-size="28" font-weight="900" fill="#14281A">VALF</text>')
    g += ('<g class="tkkol" transform="translate(285 0)"><path d="M0 0 L-60 -130" stroke="#263238" stroke-width="18" stroke-linecap="round"/>'
          '<circle cx="-60" cy="-130" r="26" fill="#e53935"/></g>')
    if kol_tut:
        g += '<text class="tkel" x="150" y="-110" font-size="70">✊</text>'
    L = 300
    g += (f'<path d="M380 55 H420" stroke="#ffb300" stroke-width="16"/>'
          f'<rect x="420" y="10" width="{L}" height="90" rx="14" fill="#b0bec5" stroke="#14281A" stroke-width="6"/>'
          f'<rect class="tkpis" x="{430 + uzama*(L-60):.0f}" y="18" width="40" height="74" rx="8" fill="#455a64"/>'
          f'<rect class="tkmil" x="{470 + uzama*(L-60):.0f}" y="44" width="130" height="22" rx="8" fill="#cfd8dc" stroke="#607d8b" stroke-width="4"/>')
    return g + '</g>'


def sicak_term(x, y, s=1.0):
    """Sayısız sıcaklık göstergesi (kırmızı, tepeye kadar dolu); (x,y) hazne merkezi."""
    return (f'<g transform="translate({x} {y}) scale({s})">'
            '<rect x="-40" y="-330" width="80" height="350" rx="40" fill="#fff" stroke="#14281A" stroke-width="8" filter="url(#golge)"/>'
            '<rect class="tkciva" x="-18" y="-300" width="36" height="310" rx="18" fill="#e53935"/>'
            '<circle cx="0" cy="30" r="66" fill="#e53935" stroke="#14281A" stroke-width="8"/>'
            '<text x="0" y="52" text-anchor="middle" font-size="60">🔥</text></g>')


# ------------------------------------------------------------------ sahneler
def s_tkdayi(p):
    A = p.get("_a", {})
    g = arka.manzara()
    g += traktor_g(640, 1170, .62)
    g += dv.kisi(260, 2050, 1.42, "kasketli_palto", "isaret", "mutlu", "kisi-dayi")
    g += U
    if p.get("kanca"):
        g += pop(hap(540, 196, p["kanca"], KIRMIZI, "#fff", 34), A.get("kanca", 6), 540, 196)
    g += '<g class="balon" data-x="540" data-y="420">' + dayi.balon(70, 250, 940, 300, p.get("balon", ["?"]), 300, 640, 52) + '</g>'
    return g, (400, 900, 1.0, 1.08)


UC = [("🦶", "1"), ("📋", "2"), ("🕹️", "3")]


def s_tksoru(p):
    A = p.get("_a", {})
    g = arka.manzara()
    g += dv.kisi(150, 1960, .92, "kasketli_palto", "bel", "endise", "kisi-dayi")
    g += dv.kisi(915, 1980, .98, "genc_mont", "isaret", "mutlu", "kisi-usta")
    g += U + pop(hap(540, 470, "🔋 Kötü alışkanlık ömür yer", KOYU, "#FFD54F", 44), A.get("omur", 9999), 540, 470)
    for i, (e, n) in enumerate(UC):
        x = 250 + i * 290
        son = i == 2
        g += pop(f'<g><circle cx="{x}" cy="660" r="96" fill="{KIRMIZI if son else PETROL}" stroke="{ALTIN}" stroke-width="7" filter="url(#golge)"/>'
                 f'<text x="{x}" y="690" text-anchor="middle" font-size="80">{e}</text>'
                 f'<circle cx="{x+70}" cy="586" r="34" fill="#fff" stroke="{KOYU}" stroke-width="5"/>'
                 f'<text x="{x+70}" y="600" text-anchor="middle" font-size="38" font-weight="900" fill="{KOYU}">{n}</text></g>', A.get("uc", 9999) + i * 6, x, 660)
    g += pop(hap(830, 805, "⭐ Ustalar bile yapıyor!", KIRMIZI, "#fff", 34), A.get("usta", 9999), 830, 805)
    return g, (540, 900, 1.0, 1.05)


def s_tkdeb(p):
    A = p.get("_a", {})
    g = zemin_krem() + SICAK_DEFS
    g += pop('<g><rect x="90" y="430" width="900" height="470" rx="30" fill="#fff" stroke="#c62828" stroke-width="7" filter="url(#golge)"/></g>', A.get("dayama", 9999), 540, 665)
    g += pop(f'<g>{pedal_sahne(200, 500, True)}</g>', A.get("dayama", 9999) + 3, 330, 700)
    g += pop(f'<g>{tik_daire(180, 840, False, 38)}<text x="235" y="855" font-size="34" font-weight="900" fill="#c62828">Ayak pedalda</text></g>', A.get("dayama", 9999) + 8, 300, 840)
    g += pop(f'<g>{disk(760, 650, 150, False, "tkdisk")}</g>', A.get("yarim", 9999), 760, 650)
    g += pop(f'<g class="tksicak">{disk(760, 650, 150, True, "tkdisk2")}</g>', A.get("isinir", 9999), 760, 650)
    for i, (t, k) in enumerate([("Yarım tutar", "yarim"), ("Kayar", "kayar"), ("Isınır 🔥", "isinir")]):
        x = 215 + i * 325
        g += pop(f'<g><rect x="{x-140}" y="940" width="280" height="90" rx="45" fill="{TURUNCU if i < 2 else KIRMIZI}"/>'
                 f'<text x="{x}" y="1000" text-anchor="middle" font-size="38" font-weight="900" fill="#fff">{t}</text></g>', A.get(k, 9999), x, 985)
        if i < 2:
            g += pop(f'<path d="M{x+145} 985 h30 m-12 -14 l14 14 l-14 14" stroke="#14281A" stroke-width="7" fill="none" stroke-linecap="round"/>', A.get(k, 9999) + 3, x + 160, 985)
    g += pop('<g><rect x="90" y="1080" width="900" height="170" rx="30" fill="#14281A" filter="url(#golge)"/>'
             '<text x="540" y="1150" text-anchor="middle" font-size="40" font-weight="900" fill="#FFD54F">⏳ Erken biter:</text>'
             '<text x="540" y="1215" text-anchor="middle" font-size="44" font-weight="900" fill="#fff">Balata + Debriyaj rulmanı</text></g>', A.get("biter", 9999), 540, 1165)
    g += U + ss.rozet(1, 3, KIRMIZI) + dv.baslik("1. AYAĞI DEBRİYAJDA DİNLENDİRMEK", KIRMIZI, fs=46)
    return g, (540, 860, 1.0, 1.02)


def s_tkdeb2(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += pop('<g><rect x="90" y="430" width="900" height="380" rx="30" fill="#fff" stroke="#2F5737" stroke-width="7" filter="url(#golge)"/></g>', A.get("kalkis", 9999), 540, 620)
    g += pop(f'<g>{pedal_sahne(200, 470, False)}</g>', A.get("kalkis", 9999) + 3, 330, 640)
    g += pop('<g><text x="560" y="560" font-size="40" font-weight="900" fill="#14281A">🐢 Yavaş bırak</text>'
             '<text x="560" y="640" font-size="40" font-weight="900" fill="#14281A">🚜 Yürüyünce</text>'
             '<text x="560" y="700" font-size="40" font-weight="900" fill="#2F5737">ayağını ÇEK</text></g>', A.get("yavas", 9999), 700, 620)
    g += pop(f'<g>{tik_daire(880, 760, True, 34)}</g>', A.get("cek", 9999), 880, 760)
    g += pop(satir2(90, 860, 900, "🎚️", "Hızı debriyajla ayarlama", False, None, 120), A.get("hiz", 9999), 540, 920)
    g += pop('<g><rect x="90" y="1020" width="900" height="200" rx="30" fill="#2F5737" filter="url(#golge)"/>'
             '<text x="540" y="1105" text-anchor="middle" font-size="52" font-weight="900" fill="#fff">Ya TAM bas,</text>'
             '<text x="540" y="1180" text-anchor="middle" font-size="52" font-weight="900" fill="#FFD54F">ya TAM bırak ✅</text></g>', A.get("tam", 9999), 540, 1120)
    g += U + ss.rozet(1, 3, KIRMIZI) + dv.baslik("1. AYAĞI DEBRİYAJDA DİNLENDİRMEK", KIRMIZI, fs=46)
    return g, (540, 860, 1.0, 1.02)


KONTROL = [("🛢️", "Motor yağı seviyesi", "motor"), ("⚙️", "Şanzıman yağı seviyesi", "şanzıman"), ("💧", "Soğutma suyu", "soğutma"),
           ("🧹", "Radyatör ızgarası", "radyatör"), ("🌪️", "Hava filtresi (tozlu yerde)", "hava"), ("🔍", "Altta yağ / su sızıntısı", "altına")]


def s_tkkontrol(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += pop(hap(540, 450, "🚫 Bozulunca bakarım", KIRMIZI, "#fff", 38), A.get("bozul", 9999), 540, 450)
    g += pop('<g><rect x="90" y="510" width="900" height="100" rx="26" fill="#14281A"/>'
             '<text x="540" y="575" text-anchor="middle" font-size="36" font-weight="900" fill="#fff">📍 Düz yer · 🔑 Motor kapalı · 🅿️ El freni</text></g>', A.get("duz", 9999), 540, 560)
    for i, (e, t, k) in enumerate(KONTROL):
        y = 640 + i * 105
        g += pop(f'<g><rect x="90" y="{y}" width="900" height="90" rx="24" fill="#fff" stroke="#2F5737" stroke-width="5" filter="url(#golge)"/>'
                 f'<text x="120" y="{y+62}" font-size="48">{e}</text>'
                 f'<text x="200" y="{y+60}" font-size="38" font-weight="900" fill="#14281A">{t}</text>'
                 f'{tik_daire(935, y+45, True, 30)}</g>', A.get(k, 9999), 540, y + 45)
    g += U + ss.rozet(2, 3, MAVI) + dv.baslik("2. GÜNLÜK KONTROLÜ ATLAMAK", MAVI, fs=52)
    return g, (540, 860, 1.0, 1.02)


def s_tkhid(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += pop('<g><rect x="90" y="430" width="900" height="420" rx="30" fill="#fff" stroke="#c62828" stroke-width="7" filter="url(#golge)"/>'
             '<text x="960" y="485" text-anchor="end" font-size="30" font-weight="900" fill="#455a64">Damper / kepçe silindiri</text></g>', A.get("damper", 9999), 540, 640)
    g += f'<g class="tkhid" data-t0="{int(A.get("damper", 9999))}" data-t1="{int(A.get("dayandi", 9999))}">' + pop(f'<g>{silindir(130, 640, 0.0)}</g>', A.get("damper", 9999) + 3, 540, 690) + '</g>'
    g += pop(hap(800, 570, "⛔ DAYANDI", KIRMIZI, "#fff", 34), A.get("dayandi", 9999), 800, 570)
    g += pop(hap(540, 800, "✊ Kol hâlâ tutuluyor", KOYU, "#FFD54F", 34), A.get("hala", 9999), 540, 800)
    # emniyet valfi + ısınma
    g += pop('<g><rect x="90" y="880" width="560" height="150" rx="28" fill="#fff3e0" stroke="#e65100" stroke-width="6" filter="url(#golge)"/>'
             '<text x="130" y="945" font-size="36" font-weight="900" fill="#14281A">🔁 Yağ emniyet valfinden</text>'
             '<text x="130" y="1000" font-size="36" font-weight="900" fill="#e65100">ZORLA geçer</text></g>', A.get("emniyet", 9999), 370, 955)
    g += pop(f'<g>{sicak_term(830, 1080, .85)}</g>', A.get("isinir", 9999), 830, 960)
    g += pop('<g><rect x="90" y="1060" width="560" height="100" rx="26" fill="#c62828"/>'
             '<text x="370" y="1124" text-anchor="middle" font-size="38" font-weight="900" fill="#fff">🔥 Yağ ısınır → arıza</text></g>', A.get("ariza", 9999), 370, 1110)
    g += pop('<g><rect x="90" y="1180" width="900" height="90" rx="26" fill="#2F5737"/>'
             '<text x="540" y="1240" text-anchor="middle" font-size="40" font-weight="900" fill="#fff">✅ Sona gelince kolu BIRAK, ortaya al</text></g>', A.get("birak", 9999), 540, 1225)
    g += U + ss.rozet(3, 3, PETROL) + dv.baslik("3. HİDROLİK KOLU DAYALI TUTMAK", PETROL, fs=50)
    return g, (540, 860, 1.0, 1.02)


OZET = [("🦶", "Debriyajda", "ayak yok", "debriyajda"), ("📋", "Her sabah", "kontrol", "sabah"), ("🕹️", "Hidrolik kolu", "dayalı tutulmaz", "hidrolik")]


def s_tkozet(p):
    A = p.get("_a", {})
    g = zemin_krem()
    for i, (e, t1, t2, k) in enumerate(OZET):
        y = 470 + i * 260
        g += pop(f'<g><rect x="90" y="{y}" width="900" height="220" rx="32" fill="#fff" stroke="{PETROL}" stroke-width="7" filter="url(#golge)"/>'
                 f'<circle cx="210" cy="{y+110}" r="80" fill="{PETROL}"/><text x="210" y="{y+138}" text-anchor="middle" font-size="80">{e}</text>'
                 f'<text x="330" y="{y+98}" font-size="50" font-weight="900" fill="#14281A">{t1}</text>'
                 f'<text x="330" y="{y+160}" font-size="50" font-weight="900" fill="{PETROL}">{t2}</text>'
                 f'{tik_daire(920, y+110, True, 40)}</g>', A.get(k, 9999), 540, y + 110)
    g += U + dv.baslik("✅ TOPARLAYALIM", PETROL)
    return g, (540, 860, 1.0, 1.02)


def s_tkkapanis(p):
    A = p.get("_a", {})
    g = '<rect width="1080" height="1920" fill="#2F5737"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#36633f"/>' for x, y, r in [(100, 700, 120), (1000, 1500, 200), (960, 300, 70)])
    g += '<rect x="0" y="1300" width="1080" height="620" fill="#264a2e"/>'
    g += ('<text x="540" y="430" text-anchor="middle" font-size="64" font-weight="900" fill="#fff">Sizin traktör</text>'
          '<text x="540" y="515" text-anchor="middle" font-size="64" font-weight="900" fill="#FFD54F">kaç yaşında? 🚜</text>'
          '<text x="540" y="605" text-anchor="middle" font-size="46" font-weight="800" fill="#fff">Yorumlara yazın 💬</text>')
    g += dv.kisi(300, 1860, .95, "genc_mont", "salla", "mutlu", "kisi-usta")
    g += ('<g class="takip" transform="translate(600 880)"><rect class="btn" width="400" height="110" rx="55" fill="#FE2C55" filter="url(#golge)"/>'
          '<text class="btnyazi" x="200" y="74" text-anchor="middle" font-size="50" font-weight="900" fill="#fff">+ Takip et</text><text class="el" x="230" y="200" font-size="110">👆</text></g>')
    return g, (540, 1100, 1.0, 1.03)


def kapak_aliskanlik(p):
    """Konuya özel kapak: koyu petrol yeşili zemin; büyük traktör; yarısı boşalmış 'ÖMÜR' pili; endişeli Hasan Dayı."""
    g = ('<defs><linearGradient id="kt_z" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#03211f"/><stop offset=".6" stop-color="#0f5257"/><stop offset="1" stop-color="#2a8a85"/></linearGradient></defs>'
         '<rect width="1080" height="1920" fill="url(#kt_z)"/>'
         + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" opacity=".05"/>' for x, y, r in [(150, 820, 160), (960, 760, 120), (880, 1700, 260)])
         + '<rect x="0" y="1260" width="1080" height="660" fill="#3e2f1c" opacity=".55"/>')
    g += traktor_g(230, 1330, .78)
    g += pil(280, 560, 480, 150, 0.5, "ÖMÜR")
    g += dv.kisi(850, 2000, .95, "kasketli_palto", "bel", "endise", "kisi-dayi")
    return g


dv.KAPAK_GORSEL["aliskanlik"] = kapak_aliskanlik

dv.SAHNELER.update({"tkdayi": s_tkdayi, "tksoru": s_tksoru, "tkdeb": s_tkdeb, "tkdeb2": s_tkdeb2, "tkkontrol": s_tkkontrol,
                    "tkhid": s_tkhid, "tkozet": s_tkozet, "tkkapanis": s_tkkapanis, "tktepki": s_hbtepki})
dv.ANIM_EK.update({
    "tkdayi": lambda p, kt, n: {"kanca": 6},
    "tksoru": lambda p, kt, n: {"omur": _kt(kt, "kötü", 20) - 3, "uc": _kt(kt, "üç", 60) - 3, "usta": _kt(kt, "üçüncüsünü", 90) - 3},
    "tkdeb": lambda p, kt, n: {"dayama": _kt(kt, "giderken", 30) - 3, "yarim": _kt(kt, "yarım", 90) - 3, "kayar": _kt(kt, "kayar", 110) - 3,
                               "isinir": _kt(kt, "ısınır", 130) - 3, "biter": _kt(kt, "balata", 170) - 3},
    "tkdeb2": lambda p, kt, n: {"kalkis": _kt(kt, "kalkışta", 10) - 3, "yavas": _kt(kt, "yavaş", 30) - 3, "cek": _kt(kt, "çek", 80) - 3,
                                "hiz": _kt(kt, "hızı", 110) - 3, "tam": _nci(p, "tam", 1, 150) - 3},
    "tkkontrol": lambda p, kt, n: {"bozul": _kt(kt, "bozulunca", 30) - 3, "duz": _kt(kt, "düz", 120) - 3, "motor": _nci(p, "motor", 1, 200) - 2,
                                   "şanzıman": _kt(kt, "şanzıman", 230) - 2, "soğutma": _kt(kt, "soğutma", 260) - 2, "radyatör": _kt(kt, "radyatör", 300) - 2,
                                   "hava": _kt(kt, "hava", 360) - 2, "altına": _kt(kt, "altına", 420) - 2},
    "tkhid": lambda p, kt, n: {"damper": _kt(kt, "römorkun", 60) - 3, "dayandi": _kt(kt, "dayandı", 120) - 3, "hala": _kt(kt, "hâlâ", 140) - 3,
                               "emniyet": _kt(kt, "emniyet", 180) - 3, "isinir": _kt(kt, "ısınır", 220) - 3, "ariza": _kt(kt, "arızalandırır", 260) - 6,
                               "birak": _kt(kt, "bırak", 300) - 4},
    "tkozet": lambda p, kt, n: {"debriyajda": _kt(kt, "debriyajda", 20) - 3, "sabah": _kt(kt, "sabah", 50) - 3, "hidrolik": _kt(kt, "hidrolik", 80) - 3},
    "tkkapanis": lambda p, kt, n: {"tap": _kt(kt, "takip", n - 40)},
    "tktepki": lambda p, kt, n: {},
})
dv.JS_EK += r"""
Object.assign(SAHNE,{
 tkdayi(el,t){ clouds(el,t); balon(el,t); poplar(el,t); },
 tksoru(el,t){ clouds(el,t); poplar(el,t); },
 tkdeb(el,t){ bslk(el,t); poplar(el,t); $$('.tkdisk,.tkdisk2',el).forEach(d=>{ const tr=d.getAttribute('transform').split(' rotate')[0]; d.setAttribute('transform',`${tr} rotate(${(t*4)%360})`); }); const c=$('.cizme',el); if(c) c.setAttribute('transform',`translate(190 ${(236+Math.sin(t*0.25)*3).toFixed(1)}) rotate(-20) scale(.62)`); },
 tkdeb2(el,t){ bslk(el,t); poplar(el,t); },
 tkkontrol(el,t){ bslk(el,t); poplar(el,t); },
 tkhid(el,t){ bslk(el,t); poplar(el,t); const h=$('.tkhid',el); if(h){ const t0=+h.dataset.t0, t1=+h.dataset.t1; const q=Math.max(0,Math.min(1,(t-t0)/Math.max(1,t1-t0))); const L=300;
   const p=$('.tkpis',el), m=$('.tkmil',el); if(p) p.setAttribute('x',(430+q*(L-60)).toFixed(0)); if(m) m.setAttribute('x',(470+q*(L-60)).toFixed(0)); } },
 tkozet(el,t){ bslk(el,t); poplar(el,t); },
 tkkapanis(el,t){ SAHNE.mkapanis(el,t); poplar(el,t); },
 tktepki(el,t){ clouds(el,t); balon(el,t); },
});
"""
