"""Özel: Üç ayların ilk Cuması tebriği (11.12.2026, kullanıcı isteği "dayı hazırlayalım").
Kandil videosunun (kandil_sahneler) GÜNDÜZ hâli: açık gökyüzü, güneş, taş renkli cami, avlu.
  cselam   ikisi selamlaşır; üstte "🕌 ÜÇ AYLARIN İLK CUMASI"
  cmubarek altın kart "Hayırlı [Cumalar]"
  cdua     ikisi dua pozunda; kart: Rabbim bu mübarek Cuma hürmetine → toprağımıza rahmet · emeğimize bereket · gönüllerimize huzur
  cson     "Tüm İslam âleminin Cuması mübarek olsun" + Yüksel Tarım ailesi
Kapak: kapak_cuma (gündüz, cami, BÜYÜK Hasan Dayı sağ altta). Sahne içeriği y <= 1270.
"""
import random
import dayi_video as dv
import cami
from toprak_sahneler import pop, hap, _kt
from kandil_sahneler import altin_kart

U = "<!--UST-->"
ALTIN, ALTIN2, YESIL = "#E2B654", "#ffe9a8", "#2F5737"

DEFS = ('<defs><linearGradient id="cm_gok" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5fa8dc"/>'
        '<stop offset=".6" stop-color="#a9d6f2"/><stop offset="1" stop-color="#f6e8c6"/></linearGradient>'
        '<linearGradient id="cm_avlu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9cdb3"/><stop offset="1" stop-color="#b9a988"/></linearGradient>'
        '<radialGradient id="cm_gunes" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff6c8" stop-opacity=".95"/><stop offset=".35" stop-color="#ffe58a" stop-opacity=".6"/><stop offset="1" stop-color="#ffe58a" stop-opacity="0"/></radialGradient>'
        '<linearGradient id="kn_kart" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2F5737"/><stop offset="1" stop-color="#1d3a24"/></linearGradient></defs>')


def bulut(x, y, s=1.0, sinif="bulut"):
    return (f'<g class="{sinif}" data-x="{x}" transform="translate({x} {y}) scale({s})" opacity=".9">'
            '<ellipse cx="0" cy="0" rx="90" ry="34" fill="#fff"/><ellipse cx="-50" cy="8" rx="60" ry="26" fill="#fff"/>'
            '<ellipse cx="55" cy="6" rx="64" ry="28" fill="#fff"/><ellipse cx="10" cy="-26" rx="56" ry="34" fill="#fff"/></g>')


def camii(oy=400, s=1.0):
    w, h = 1080, 620
    g = f'<g transform="translate({540-540*s:.0f} {oy}) scale({s})">'
    g += f'<rect x="250" y="{h-110}" width="580" height="100" fill="#5b4a36"/>'
    g += cami.cami_svg(w, h, renk="#ece4d2", renk2="#8fa3b8").replace('<svg ', '<svg x="0" y="0" ', 1)
    return g + '</g>'


def gun(cami_y=400, cami_s=1.0):
    g = DEFS + '<rect width="1080" height="1920" fill="url(#cm_gok)"/>'
    g += '<circle cx="880" cy="330" r="220" fill="url(#cm_gunes)"/><circle cx="880" cy="330" r="62" fill="#fff4c4"/>'
    g += bulut(180, 300, .9) + bulut(640, 210, .7) + bulut(960, 520, .6)
    g += camii(cami_y, cami_s)
    zemin = cami_y + 610 * cami_s
    g += f'<rect x="0" y="{zemin:.0f}" width="1080" height="{1920-zemin:.0f}" fill="url(#cm_avlu)"/>'
    g += "".join(f'<path d="M{540+(i-6)*40} {zemin:.0f} L{540+(i-6)*230} 1920" stroke="#a8977a" stroke-width="2" opacity=".5"/>' for i in range(13))
    g += "".join(f'<path d="M0 {zemin+k*k*12+30:.0f} H1080" stroke="#a8977a" stroke-width="2" opacity=".45"/>' for k in range(1, 9))
    # avlu kenarında iki selvi
    for x in (70, 1010):
        g += (f'<path d="M{x} {zemin+20:.0f} C{x-40} {zemin-120:.0f} {x-20} {zemin-300:.0f} {x} {zemin-360:.0f} C{x+20} {zemin-300:.0f} {x+40} {zemin-120:.0f} {x} {zemin+20:.0f} Z" fill="#3f6b3a"/>')
    return g


def iki(poz_d="salla", poz_u="salla", ust=False):
    return (dv.kisi(290, 1920, .88, "kasketli", poz_d, "mutlu", "kisi-dayi")
            + dv.kisi(800, 1930, .9, "genc", poz_u, "mutlu", "kisi-usta"))


def s_cselam(p):
    A = p.get("_a", {})
    g = gun() + iki()
    g += U + pop(hap(540, 235, "🕌 ÜÇ AYLARIN İLK CUMASI", YESIL, "#fff", 46), A.get("uc", 6), 540, 235)
    return g, (540, 960, 1.0, 1.0)


def s_cmubarek(p):
    A = p.get("_a", {})
    g = gun(470, .92) + iki("salla", "bel")
    g += U + pop(altin_kart(200, ["Hayırlı [Cumalar]", "Cumanız mübarek olsun"], 68), A.get("kart", 8), 540, 320)
    return g, (540, 960, 1.0, 1.0)


DUA = [("🌧️", "toprağımıza [rahmet]", "toprağımıza"), ("🌾", "emeğimize [bereket]", "emeğimize"), ("🤲", "gönüllerimize [huzur]", "gönüllerimize")]


def s_cdua(p):
    A = p.get("_a", {})
    g = gun(560, .85) + iki("dua", "dua")
    g += U + (f'<rect x="70" y="200" width="940" height="500" rx="40" fill="url(#kn_kart)" stroke="{ALTIN}" stroke-width="6" filter="url(#golge)" opacity=".96"/>'
              f'<text x="540" y="272" text-anchor="middle" font-size="36" font-weight="800" fill="{ALTIN}" letter-spacing="1">RABBİM BU MÜBAREK CUMA HÜRMETİNE</text>')
    for i, (e, t, k) in enumerate(DUA):
        y = 372 + i * 100
        g += pop(f'<text x="180" y="{y}" font-size="58">{e}</text><text x="270" y="{y}" font-size="58" font-weight="800" fill="#fff8e1">'
                 + t.replace('[', f'<tspan fill="{ALTIN2}">').replace(']', '</tspan>') + '</text>', A.get(f"d{i}", 10 + i * 40), 180, y - 20)
    g += pop(f'<text x="540" y="{372+3*100-14}" text-anchor="middle" font-size="46" font-weight="700" fill="#e8f3df">versin 🤲</text>', A.get("versin", 140), 540, 640)
    return g, (540, 960, 1.0, 1.0)


def s_cson(p):
    A = p.get("_a", {})
    g = gun(560, .85) + iki()
    g += U + pop(altin_kart(170, ["Tüm İslam âleminin", "[Cuması] mübarek olsun"], 66), A.get("kart", 6), 540, 290)
    g += pop('<g><rect x="290" y="450" width="500" height="96" rx="48" fill="#F7F1E3" filter="url(#golge)"/>'
             '<image href="LOGO" x="308" y="458" width="80" height="80"/>'
             f'<text x="590" y="512" text-anchor="middle" font-size="38" font-weight="900" fill="{YESIL}">Yüksel Tarım ailesi</text></g>', A.get("logo", 40), 540, 498)
    return g, (540, 960, 1.0, 1.0)


def kapak_cuma(p):
    g = DEFS + '<rect width="1080" height="1920" fill="url(#cm_gok)"/>'
    g += '<circle cx="930" cy="790" r="170" fill="url(#cm_gunes)"/><circle cx="930" cy="790" r="48" fill="#fff4c4"/>'
    g += bulut(150, 760, .7) + bulut(600, 820, .45)
    g += camii(700, .95)
    g += '<rect x="0" y="1280" width="1080" height="640" fill="url(#cm_avlu)"/>'
    g += dv.kisi(780, 2010, .95, "kasketli", "salla", "mutlu", "kisi-dayi")
    return g


dv.KAPAK_GORSEL["cuma"] = kapak_cuma
dv.SAHNELER.update({"cselam": s_cselam, "cmubarek": s_cmubarek, "cdua": s_cdua, "cson": s_cson})
dv.ANIM_EK.update({
    "cselam": lambda p, kt, n: {"uc": 6},
    "cmubarek": lambda p, kt, n: ({"kart": max(4, _kt(kt, "Cumalar", 30) - 20)} if p.get("konusan") == "usta" else {"kart": -40}),
    "cdua": lambda p, kt, n: ({"d0": _kt(kt, "toprağımıza", 30) - 3, "d1": _kt(kt, "emeğimize", 70) - 3, "d2": _kt(kt, "gönüllerimize", 110) - 3,
                               "versin": _kt(kt, "versin", 150) - 3} if "Rabbim" in p.get("metin", "") else {"d0": -40, "d1": -40, "d2": -40, "versin": -40}),
    "cson": lambda p, kt, n: {"kart": 6, "logo": 40},
})
dv.JS_EK += r"""
function cmBulut(el,t){ $$('.bulut',el).forEach((b,i)=>{ const x=+b.dataset.x+((t*0.4*(i%2?1:-1))%60); const tr=b.getAttribute('transform').replace(/translate\([^ ]+/,'translate('+x.toFixed(1)); b.setAttribute('transform',tr); }); }
function cmHep(el,t){ cmBulut(el,t); sallan(el,t); poplar(el,t); }
Object.assign(SAHNE,{ cselam:cmHep, cmubarek:cmHep, cdua:cmHep, cson:cmHep });
"""
