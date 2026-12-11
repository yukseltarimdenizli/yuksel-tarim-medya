"""Cuma tebriği 18.12.2026 (kullanıcı isteği: "dayı ile cumalama", duası dini bilgilerle donatılsın).
Gündüz cami sahnesi (cuma_sahneler.gun / iki) üzerine:
  c2selam  ikisi selamlaşır; üstte "🕌 HAYIRLI CUMALAR"
  c2kart   altın kart (satırlar p["kart"]); usta/dayı konuşurken
  c2hazir  Cuma'ya hazırlık kartı (Diyanet Cuma hutbesi "Âdâb ve Erkânıyla Cuma Namazı": abdest, temiz kıyafet, güzel koku, erkenden camiye;
           Diyanet yayını: cuma günü gusül) — maddeler anahtar kelimede belirir
  c2ayet   cuma_mesajlari #2 (Cuma, 10) KELİMESİ KELİMESİNE; dayının yorumu hapı
  c2dua    dua kartı (kendi duamız): rahmet · bereket · helal rızık · huzur + hasat
Sahne içeriği y <= 1270.
"""
import dayi_video as dv
from toprak_sahneler import pop, hap, _kt
from kardes_sahneler import _nci
from kandil_sahneler import altin_kart
from cuma_sahneler import gun, iki, ALTIN, ALTIN2, YESIL

U = "<!--UST-->"


def _k(kt, kok, d):
    return _kt(kt, kok, d) - 3


def s_c2selam(p):
    A = p.get("_a", {})
    g = gun() + iki()
    g += U + pop(hap(540, 235, p.get("ust", "🕌 HAYIRLI CUMALAR"), YESIL, "#fff", 50), A.get("uc", 6), 540, 235)
    return g, (540, 960, 1.0, 1.0)


def s_c2kart(p):
    A = p.get("_a", {})
    g = gun(470, .92) + iki(p.get("poz_d", "salla"), p.get("poz_u", "bel"))
    g += U + pop(altin_kart(200, p.get("kart", ["Hayırlı [Cumalar]"]), p.get("fs", 64)), A.get("kart", 8), 540, 330)
    if p.get("logo"):
        g += pop('<g><rect x="290" y="' + str(p["logo"]) + '" width="500" height="96" rx="48" fill="#F7F1E3" filter="url(#golge)"/>'
                 f'<image href="LOGO" x="308" y="{p["logo"]+8}" width="80" height="80"/>'
                 f'<text x="590" y="{p["logo"]+62}" text-anchor="middle" font-size="38" font-weight="900" fill="{YESIL}">Yüksel Tarım ailesi</text></g>',
                 A.get("logo", 40), 540, p["logo"] + 48)
    return g, (540, 960, 1.0, 1.0)


HAZIR = [("💧", "Abdest / gusül", "abd"), ("👔", "Temiz kıyafet", "tem"), ("🌸", "Güzel koku", "kok"), ("🕌", "Erkenden camiye", "erk")]


def s_c2hazir(p):
    A = p.get("_a", {})
    g = gun(560, .85) + iki("bel", "isaret")
    g += U + (f'<rect x="70" y="190" width="940" height="560" rx="40" fill="url(#kn_kart)" stroke="{ALTIN}" stroke-width="6" filter="url(#golge)" opacity=".96"/>'
              f'<text x="540" y="262" text-anchor="middle" font-size="40" font-weight="900" fill="{ALTIN}" letter-spacing="1">CUMA\'YA HAZIRLIK</text>')
    for i, (e, t, k) in enumerate(HAZIR):
        y = 360 + i * 92
        g += pop(f'<text x="200" y="{y}" font-size="56">{e}</text><text x="290" y="{y}" font-size="54" font-weight="800" fill="#fff8e1">{t}</text>',
                 A.get(k, 9999), 200, y - 20)
    g += pop(f'<text x="540" y="722" text-anchor="middle" font-size="30" font-weight="700" fill="#cfe3c6">📚 Diyanet · Cuma hutbesi</text>', A.get("diyanet", 9999), 540, 712)
    g += pop(hap(540, 820, "💧 Cuma günü gusül abdesti", "#1565c0", "#fff", 42), A.get("gusul", 9999), 540, 820)
    return g, (540, 960, 1.0, 1.0)


AYET = ["“Namaz kılınınca artık", "yeryüzüne dağılın ve", "Allah’ın lütfundan", "nasibinizi arayın.", "Allah’ı çok zikredin ki", "kurtuluşa eresiniz.”"]


def s_c2ayet(p):
    A = p.get("_a", {})
    g = gun(600, .8) + iki("bel", "bel")
    g += U + (f'<rect x="60" y="170" width="960" height="720" rx="40" fill="url(#kn_kart)" stroke="{ALTIN}" stroke-width="6" filter="url(#golge)" opacity=".97"/>'
              f'<rect x="74" y="184" width="932" height="692" rx="30" fill="none" stroke="{ALTIN}" stroke-width="2" opacity=".6"/>'
              f'<text x="540" y="250" text-anchor="middle" font-size="38" font-weight="900" fill="{ALTIN}" letter-spacing="2">AYET-İ KERİME</text>')
    for i, s in enumerate(AYET):
        y = 340 + i * 78
        g += pop(f'<text x="540" y="{y}" text-anchor="middle" font-size="52" font-weight="800" fill="#fff8e1">{s}</text>',
                 A.get("s1" if i < 4 else "s2", 9999), 540, y - 18)
    g += pop(f'<text x="540" y="842" text-anchor="middle" font-size="40" font-weight="800" fill="{ALTIN2}">(Cuma, 10)</text>', A.get("s1", 9999), 540, 830)
    g += pop(hap(540, 965, "🚜 Namazdan sonra tarlaya, helal rızka", YESIL, "#fff", 38), A.get("yorum", 9999), 540, 965)
    return g, (540, 960, 1.0, 1.0)


DUA = [("🌧️", "tarlalarımıza [rahmet]", "tar"), ("🌾", "ambarlarımıza [bereket]", "amb"), ("🍞", "sofralarımıza [helal rızık]", "sof"), ("🤲", "gönüllerimize [huzur]", "gön")]


def s_c2dua(p):
    A = p.get("_a", {})
    g = gun(600, .8) + iki("dua", "dua")
    g += U + (f'<rect x="60" y="180" width="960" height="700" rx="40" fill="url(#kn_kart)" stroke="{ALTIN}" stroke-width="6" filter="url(#golge)" opacity=".96"/>'
              f'<text x="540" y="250" text-anchor="middle" font-size="34" font-weight="800" fill="{ALTIN}" letter-spacing="1">RABBİM BU MÜBAREK CUMA HÜRMETİNE</text>')
    for i, (e, t, k) in enumerate(DUA):
        y = 345 + i * 92
        g += pop(f'<text x="150" y="{y}" font-size="54">{e}</text><text x="235" y="{y}" font-size="52" font-weight="800" fill="#fff8e1">'
                 + t.replace('[', f'<tspan fill="{ALTIN2}">').replace(']', '</tspan>') + '</text>', A.get(k, 9999), 150, y - 20)
    g += pop(f'<text x="540" y="{345+4*92-10}" text-anchor="middle" font-size="44" font-weight="700" fill="#e8f3df">versin 🤲</text>', A.get("versin", 9999), 540, 690)
    g += pop(f'<text x="540" y="800" text-anchor="middle" font-size="40" font-weight="800" fill="{ALTIN2}">🌱 Her tohumu hayırlı hasada</text>'
             f'<text x="540" y="850" text-anchor="middle" font-size="40" font-weight="800" fill="{ALTIN2}">eriştirsin</text>', A.get("hasat", 9999), 540, 820)
    return g, (540, 960, 1.0, 1.0)


def _hazir_anim(p, kt, n):
    if p.get("konusan") == "dayi":
        return {"abd": -40, "tem": -40, "kok": -40, "erk": -40, "diyanet": -40, "gusul": _k(kt, "gusül", 40)}
    return {"diyanet": _k(kt, "diyanet", 60), "abd": _k(kt, "abdesti", 100), "tem": _k(kt, "temiz", 140),
            "kok": _k(kt, "koku", 170), "erk": _k(kt, "erkenden", 200), "gusul": 99999}


def _ayet_anim(p, kt, n):
    if p.get("konusan") == "dayi":
        return {"s1": -40, "s2": -40, "yorum": _k(kt, "namazdan", 60)}
    return {"s1": _k(kt, "namaz", 60), "s2": _nci(p, "allah", 1, 200) - 3, "yorum": 99999}


dv.SAHNELER.update({"c2selam": s_c2selam, "c2kart": s_c2kart, "c2hazir": s_c2hazir, "c2ayet": s_c2ayet, "c2dua": s_c2dua})
dv.ANIM_EK.update({
    "c2selam": lambda p, kt, n: {"uc": 6},
    "c2kart": lambda p, kt, n: {"kart": 6, "logo": 30},
    "c2hazir": _hazir_anim,
    "c2ayet": _ayet_anim,
    "c2dua": lambda p, kt, n: {"tar": _k(kt, "tarlalarımıza", 60), "amb": _k(kt, "ambarlarımıza", 100), "sof": _k(kt, "sofralarımıza", 140),
                               "gön": _k(kt, "gönüllerimize", 180), "versin": _k(kt, "versin", 220), "hasat": _k(kt, "tohumu", 260)},
})
dv.JS_EK += r"""
Object.assign(SAHNE,{ c2selam:cmHep, c2kart:cmHep, c2hazir:cmHep, c2ayet:cmHep, c2dua:cmHep });
"""
