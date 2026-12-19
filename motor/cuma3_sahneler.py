"""Cuma tebriği 25.12.2026 (kullanıcı 19.12: "2 haftadır aynısını paylaşıyoruz", yeni görünüm onaylandı).
Gün doğumunda köy yolu: turuncu-pembe gök, tepede tek minareli köy camii, bacaları tüten evler. Kartlar tezhipli PARŞÖMEN.
  c3selam  ikisi köy yolunda; üstte "🕌 HAYIRLI CUMALAR"
  c3kart   parşömen kart (satırlar p["kart"]); opsiyonel logo
  c3saat   ışıldayan büyük cep saati ("CUMA'DAKİ O SAAT")
  c3hadis  cuma_mesajlari #17 hadis KELİMESİ KELİMESİNE (Müslim, Cuma, 15)
  c3dua    Hasan Dayı'nın duası (kendi duamız): avuçlarında ışık; kart maddeleri anahtar kelimede belirir
  c3ayet   cuma_mesajlari #8 ayet KELİMESİ KELİMESİNE (Bakara, 212) + buğday başakları ve dolu ambar
Kapak: kapak_cuma3 (gün doğumu, köy camii, BÜYÜK tespihli Hasan Dayı sağ altta). Kıyafet: palto/mont, titreme YOK.
Sahne içeriği y <= 1270.
"""
import dayi_video as dv
from toprak_sahneler import pop, hap, _kt
from kardes_sahneler import _nci

U = "<!--UST-->"
MUREKKEP, BORDO, ALTIN, YESIL = "#4a2f17", "#8b1e1e", "#a67c2e", "#2F5737"
DAYI, USTA = "kasketli_palto", "genc_mont"

DEFS = ('<defs><linearGradient id="c3_gok" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0" stop-color="#2d3b6e"/><stop offset=".28" stop-color="#7a5aa0"/><stop offset=".5" stop-color="#e07a72"/>'
        '<stop offset=".64" stop-color="#f6a96a"/><stop offset=".74" stop-color="#ffd896"/></linearGradient>'
        '<radialGradient id="c3_gunes" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff3c4" stop-opacity="1"/>'
        '<stop offset=".25" stop-color="#ffd27a" stop-opacity=".85"/><stop offset="1" stop-color="#ff9a5a" stop-opacity="0"/></radialGradient>'
        '<linearGradient id="c3_tepe1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a6f8f"/><stop offset="1" stop-color="#6d5878"/></linearGradient>'
        '<linearGradient id="c3_tepe2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6f7a55"/><stop offset="1" stop-color="#4e5c3c"/></linearGradient>'
        '<linearGradient id="c3_zemin" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5f7440"/><stop offset="1" stop-color="#3e5029"/></linearGradient>'
        '<linearGradient id="c3_yol" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9b48a"/><stop offset="1" stop-color="#b48a5e"/></linearGradient>'
        '<linearGradient id="c3_par" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbf1da"/><stop offset=".5" stop-color="#f3e2bd"/>'
        '<stop offset="1" stop-color="#e8d2a2"/></linearGradient>'
        '<radialGradient id="c3_isik" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff6c8" stop-opacity=".95"/>'
        '<stop offset=".45" stop-color="#ffd76a" stop-opacity=".5"/><stop offset="1" stop-color="#ffd76a" stop-opacity="0"/></radialGradient>'
        '<linearGradient id="c3_saat" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fbe39a"/><stop offset=".5" stop-color="#d9a637"/>'
        '<stop offset="1" stop-color="#9c6f1e"/></linearGradient></defs>')


def koy_camii(x, y, s=1.0):
    """Tek minareli küçük köy camii; (x,y) = zemin ortası. Gün doğumu ışığı sol yüzde."""
    g = f'<g transform="translate({x} {y}) scale({s})">'
    g += '<rect x="-150" y="-150" width="300" height="150" fill="#f1d9bd"/><rect x="40" y="-150" width="110" height="150" fill="#cfae8e"/>'
    g += '<path d="M-110 -150 A110 100 0 0 1 110 -150 Z" fill="#e9c9a6"/><path d="M0 -250 A110 100 0 0 1 110 -150 L0 -150 Z" fill="#c49f7f"/>'
    g += '<rect x="-2" y="-292" width="4" height="44" fill="#b8892f"/><circle cx="0" cy="-296" r="7" fill="#d9a637"/>'
    for dx in (-95, -45, 45, 95):
        g += f'<path d="M{dx-14} -40 V-85 A14 16 0 0 1 {dx+14} -85 V-40 Z" fill="#7a5a44"/>'
    g += '<path d="M-26 0 V-70 A26 30 0 0 1 26 -70 V0 Z" fill="#6b4a36"/>'
    # minare
    g += '<rect x="175" y="-440" width="34" height="440" fill="#f1d9bd"/><rect x="194" y="-440" width="15" height="440" fill="#cfae8e"/>'
    g += '<rect x="166" y="-330" width="52" height="12" rx="4" fill="#e2c19c"/><rect x="166" y="-200" width="52" height="12" rx="4" fill="#e2c19c"/>'
    g += '<path d="M175 -440 L192 -560 L209 -440 Z" fill="#b65e4e"/><rect x="190.5" y="-596" width="3" height="38" fill="#b8892f"/>'
    g += '<circle cx="192" cy="-600" r="5" fill="#d9a637"/>'
    return g + '</g>'


def ev(x, y, s=1.0, cati="#9c4a3a", duvar="#e8cfae"):
    g = f'<g transform="translate({x} {y}) scale({s})">'
    g += f'<rect x="-70" y="-90" width="140" height="90" fill="{duvar}"/><rect x="10" y="-90" width="60" height="90" fill="#000" opacity=".12"/>'
    g += f'<path d="M-85 -88 L0 -150 L85 -88 Z" fill="{cati}"/>'
    g += '<rect x="-40" y="-60" width="28" height="28" fill="#ffd77a" opacity=".85"/><rect x="18" y="-55" width="22" height="55" fill="#6b4a36"/>'
    g += '<rect x="34" y="-160" width="20" height="44" fill="#7a5a44"/>'
    g += '<g class="duman" data-x="44" data-y="-175">' + "".join(
        f'<circle cx="{44+k*9}" cy="{-178-k*34}" r="{13+k*6}" fill="#f2e6dc" opacity="{.55-k*.12:.2f}"/>' for k in range(4)) + '</g>'
    return g + '</g>'


def koy(zemin=1150, cami_s=1.0, insan=True):
    """Gün doğumu köy yolu arka planı. zemin: ön zeminin başladığı y."""
    g = DEFS + '<rect width="1080" height="1920" fill="url(#c3_gok)"/>'
    for i, (x, y, r) in enumerate([(120, 160, 2.2), (330, 90, 1.6), (520, 210, 1.8), (760, 120, 2), (950, 230, 1.5), (640, 60, 1.4)]):
        g += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".7"/>'
    gy = zemin - 330
    g += f'<circle cx="300" cy="{gy}" r="330" fill="url(#c3_gunes)"/><circle cx="300" cy="{gy+10}" r="78" fill="#fff1c0"/>'
    # ince bulut şeritleri
    for i, (x, y, w) in enumerate([(160, gy - 260, 380), (620, gy - 380, 460), (840, gy - 160, 300)]):
        g += f'<g class="bulut3" data-x="{x}"><rect x="{x}" y="{y}" width="{w}" height="16" rx="8" fill="#ffc9a6" opacity=".75"/>' \
             f'<rect x="{x+60}" y="{y+22}" width="{w*.6:.0f}" height="12" rx="6" fill="#ffb89a" opacity=".6"/></g>'
    # uzak tepeler
    g += (f'<path d="M0 {gy+120} C180 {gy+40} 320 {gy+70} 480 {gy+110} S820 {gy+20} 1080 {gy+90} V{zemin} H0 Z" fill="url(#c3_tepe1)"/>')
    # cami tepesi
    g += (f'<path d="M0 {gy+250} C220 {gy+210} 420 {gy+170} 640 {gy+140} C800 {gy+120} 960 {gy+150} 1080 {gy+190} V{zemin} H0 Z" fill="url(#c3_tepe2)"/>')
    g += koy_camii(760, gy + 150, .62 * cami_s)
    g += ev(560, gy + 175, .55) + ev(950, gy + 172, .5, "#8d3f33") + ev(420, gy + 205, .6, "#a65a3e", "#efd8b8") + ev(160, gy + 240, .65)
    # kavaklar
    for x, h in ((640, 150), (1020, 130), (300, 160)):
        yy = gy + 175 if x != 300 else gy + 230
        g += f'<path d="M{x} {yy} C{x-22} {yy-h*.5} {x-10} {yy-h} {x} {yy-h-10} C{x+10} {yy-h} {x+22} {yy-h*.5} {x} {yy} Z" fill="#3f4f2e"/>'
    # ön zemin + kıvrılan köy yolu
    g += f'<rect x="0" y="{gy+250}" width="1080" height="{1920-gy-250}" fill="url(#c3_zemin)"/>'
    g += (f'<path d="M700 {gy+255} C640 {gy+330} 760 {gy+420} 620 {zemin+120} C520 {zemin+330} 330 {zemin+520} 260 1920 '
          f'H860 C860 {zemin+520} 760 {zemin+330} 760 {zemin+120} C820 {gy+420} 700 {gy+330} 730 {gy+255} Z" fill="url(#c3_yol)"/>')
    for k in range(9):
        yy = zemin + 40 + k * k * 11
        if yy < 1900:
            g += f'<path d="M{80+k*4} {yy} q14 -26 28 0 M{960-k*5} {yy+20} q12 -24 24 0" stroke="#7d9550" stroke-width="5" fill="none" opacity=".7"/>'
    return g


def iki(poz_d="salla", poz_u="salla", ifade_d="mutlu"):
    return (dv.kisi(300, 1920, .88, DAYI, poz_d, ifade_d, "kisi-dayi")
            + dv.kisi(800, 1930, .9, USTA, poz_u, "mutlu", "kisi-usta"))


def kose(x, y, sx, sy):
    return (f'<g transform="translate({x} {y}) scale({sx} {sy})"><path d="M0 0 h70 M0 0 v70" stroke="{ALTIN}" stroke-width="6" stroke-linecap="round"/>'
            f'<circle cx="26" cy="26" r="11" fill="{BORDO}"/><circle cx="26" cy="26" r="5" fill="#f3d27a"/>'
            f'<path d="M44 14 q14 0 22 10 M14 44 q0 14 10 22" stroke="{ALTIN}" stroke-width="4" fill="none" stroke-linecap="round"/></g>')


def parsomen(x, y, w, h, baslik=None):
    g = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="26" fill="url(#c3_par)" stroke="{ALTIN}" stroke-width="5" filter="url(#golge)"/>'
         f'<rect x="{x+16}" y="{y+16}" width="{w-32}" height="{h-32}" rx="18" fill="none" stroke="{ALTIN}" stroke-width="2" opacity=".7"/>'
         f'<rect x="{x+24}" y="{y+24}" width="{w-48}" height="{h-48}" rx="14" fill="none" stroke="{BORDO}" stroke-width="1.5" opacity=".35" stroke-dasharray="2 8"/>')
    g += kose(x + 10, y + 10, 1, 1) + kose(x + w - 10, y + 10, -1, 1) + kose(x + 10, y + h - 10, 1, -1) + kose(x + w - 10, y + h - 10, -1, -1)
    if baslik:
        if len(baslik) < 20:
            g += f'<path d="M{x+w/2-250} {y+62} h90 M{x+w/2+160} {y+62} h90" stroke="{ALTIN}" stroke-width="3"/>'
        g += (
              f'<text x="{x+w/2}" y="{y+75}" text-anchor="middle" font-size="36" font-weight="900" fill="{BORDO}" letter-spacing="3">{baslik}</text>')
    return g


def _vurgu(s):
    return s.replace('[', f'<tspan fill="{BORDO}" font-weight="900">').replace(']', '</tspan>')


def satirlar(y, L, fs, renk=MUREKKEP, ara=1.28):
    return "".join(f'<text x="540" y="{y+i*fs*ara:.0f}" text-anchor="middle" font-size="{fs}" font-weight="800" fill="{renk}">{_vurgu(s)}</text>'
                   for i, s in enumerate(L))


def p_kart(y, L, fs=64):
    h = len(L) * fs * 1.28 + 90
    return parsomen(70, y, 940, h) + satirlar(y + 50 + fs * .95, L, fs)


def logo_hap(y):
    return ('<g><rect x="290" y="' + str(y) + '" width="500" height="96" rx="48" fill="#fbf1da" stroke="#a67c2e" stroke-width="3" filter="url(#golge)"/>'
            f'<image href="LOGO" x="308" y="{y+8}" width="80" height="80"/>'
            f'<text x="590" y="{y+62}" text-anchor="middle" font-size="38" font-weight="900" fill="{YESIL}">Yüksel Tarım ailesi</text></g>')


def s_c3selam(p):
    A = p.get("_a", {})
    g = koy() + iki()
    g += U + pop(hap(540, 235, p.get("ust", "🕌 HAYIRLI CUMALAR"), BORDO, "#fff3d6", 50), A.get("uc", 6), 540, 235)
    return g, (540, 960, 1.0, 1.0)


def s_c3kart(p):
    A = p.get("_a", {})
    g = koy(1250) + iki(p.get("poz_d", "salla"), p.get("poz_u", "bel"))
    g += U + pop(p_kart(200, p.get("kart", ["Hayırlı [Cumalar]"]), p.get("fs", 64)), A.get("kart", 8), 540, 330)
    if p.get("logo"):
        g += pop(logo_hap(p["logo"]), A.get("logo", 40), 540, p["logo"] + 48)
    return g, (540, 960, 1.0, 1.0)


def cep_saati(cx, cy, r):
    g = f'<circle class="c3nabiz" data-cx="{cx}" data-cy="{cy}" cx="{cx}" cy="{cy}" r="{r*1.9:.0f}" fill="url(#c3_isik)"/>'
    g += f'<path d="M{cx-r*.55:.0f} {cy-r*1.18:.0f} Q{cx} {cy-r*1.75:.0f} {cx+r*.55:.0f} {cy-r*1.18:.0f}" stroke="url(#c3_saat)" stroke-width="{r*.08:.0f}" fill="none"/>'
    g += f'<rect x="{cx-r*.14:.0f}" y="{cy-r*1.2:.0f}" width="{r*.28:.0f}" height="{r*.24:.0f}" rx="{r*.05:.0f}" fill="url(#c3_saat)"/>'
    g += f'<circle cx="{cx}" cy="{cy-r*1.27:.0f}" r="{r*.1:.0f}" fill="url(#c3_saat)"/>'
    g += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#c3_saat)" filter="url(#golge)"/>'
    g += f'<circle cx="{cx}" cy="{cy}" r="{r*.86:.0f}" fill="#fff8e6" stroke="#9c6f1e" stroke-width="5"/>'
    import math
    for k in range(12):
        a = math.radians(k * 30)
        x1, y1 = cx + math.sin(a) * r * .74, cy - math.cos(a) * r * .74
        x2, y2 = cx + math.sin(a) * r * (.62 if k % 3 == 0 else .68), cy - math.cos(a) * r * (.62 if k % 3 == 0 else .68)
        g += f'<path d="M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}" stroke="{MUREKKEP}" stroke-width="{9 if k % 3 == 0 else 5}" stroke-linecap="round"/>'
    g += (f'<g class="c3akrep" data-cx="{cx}" data-cy="{cy}"><path d="M{cx} {cy} L{cx} {cy-r*.45:.0f}" stroke="{MUREKKEP}" stroke-width="14" stroke-linecap="round"/></g>'
          f'<g class="c3yelkovan" data-cx="{cx}" data-cy="{cy}"><path d="M{cx} {cy+r*.1:.0f} L{cx} {cy-r*.66:.0f}" stroke="{BORDO}" stroke-width="9" stroke-linecap="round"/></g>'
          f'<circle cx="{cx}" cy="{cy}" r="14" fill="{ALTIN}"/>')
    # parıltılar
    for k, (dx, dy, s) in enumerate([(-1.25, -.6, 1), (1.3, -.2, .8), (-1.05, .95, .7), (1.1, 1.0, .9)]):
        x, y = cx + dx * r, cy + dy * r
        g += (f'<path class="c3pirilti" data-k="{k}" d="M{x:.0f} {y-30*s:.0f} L{x+8*s:.0f} {y-8*s:.0f} L{x+30*s:.0f} {y:.0f} L{x+8*s:.0f} {y+8*s:.0f} '
              f'L{x:.0f} {y+30*s:.0f} L{x-8*s:.0f} {y+8*s:.0f} L{x-30*s:.0f} {y:.0f} L{x-8*s:.0f} {y-8*s:.0f} Z" fill="#fff3b0"/>')
    return g


def s_c3saat(p):
    A = p.get("_a", {})
    g = koy(1250) + iki("bel", "isaret")
    g += U + pop(cep_saati(540, 590, 220), A.get("saat", 6), 540, 590)
    g += pop(hap(540, 990, "⏳ CUMA'DAKİ O MÜBAREK SAAT", BORDO, "#fff3d6", 46), A.get("hap", 30), 540, 990)
    return g, (540, 960, 1.0, 1.0)


HADIS = [("“Cuma gününde öyle bir saat", "s1"), ("vardır ki, Müslüman bir kul", "s1"), ("o saate denk getirerek", "s1"),
         ("Allah’tan [hayırlı] bir şey isterse,", "s2"), ("Allah ona istediğini", "s2"), ("[mutlaka verir.]”", "s2")]


def s_c3hadis(p):
    A = p.get("_a", {})
    g = koy(1250) + iki("bel", "bel")
    g += U + parsomen(60, 160, 960, 820, "HADİS-İ ŞERİF")
    for i, (s, k) in enumerate(HADIS):
        y = 300 + i * 84
        g += pop(f'<text x="540" y="{y}" text-anchor="middle" font-size="54" font-weight="800" fill="{MUREKKEP}">{_vurgu(s)}</text>', A.get(k, 9999), 540, y - 18)
    g += pop(f'<text x="540" y="878" text-anchor="middle" font-size="40" font-weight="800" fill="{ALTIN}">(Müslim, Cuma, 15)</text>', A.get("s1", 9999), 540, 866)
    return g, (540, 960, 1.0, 1.0)


DUA = [("🤲", "ellerimizi [boş çevirmesin]", "ell"), ("🌧️", "tarlamıza [rahmet]", "tar"), ("🌾", "ambarımıza [bereket]", "amb"),
       ("🏡", "evimize [huzur] versin", "evi")]


def s_c3dua(p):
    A = p.get("_a", {})
    g = koy(1250)
    g += '<circle class="c3nabiz" data-cx="300" data-cy="1395" cx="300" cy="1395" r="150" fill="url(#c3_isik)"/>'
    g += '<circle class="c3nabiz" data-cx="800" data-cy="1405" cx="800" cy="1405" r="130" fill="url(#c3_isik)" opacity=".7"/>'
    g += iki("dua", "dua")
    g += U + parsomen(60, 170, 960, 760, "RABBİM BU MÜBAREK CUMA HÜRMETİNE")
    for i, (e, t, k) in enumerate(DUA):
        y = 330 + i * 104
        g += pop(f'<text x="120" y="{y}" font-size="54">{e}</text><text x="205" y="{y}" font-size="52" font-weight="800" fill="{MUREKKEP}">{_vurgu(t)}</text>',
                 A.get(k, 9999), 140, y - 20)
    g += pop(f'<text x="540" y="{330+4*104+6}" text-anchor="middle" font-size="46" font-weight="800" fill="{BORDO}">✨ Hayırlı ne istediysek</text>'
             f'<text x="540" y="{330+4*104+64}" text-anchor="middle" font-size="46" font-weight="800" fill="{BORDO}">nasip etsin</text>', A.get("nasip", 9999), 540, 780)
    return g, (540, 960, 1.0, 1.0)


def basak(x, y, s=1.0, a=0):
    g = f'<g transform="translate({x} {y}) rotate({a}) scale({s})"><path d="M0 0 Q4 -120 0 -230" stroke="#c8962e" stroke-width="7" fill="none"/>'
    for k in range(7):
        yy = -150 - k * 13
        g += (f'<ellipse cx="-11" cy="{yy}" rx="9" ry="17" transform="rotate(-25 -11 {yy})" fill="#e7b649"/>'
              f'<ellipse cx="11" cy="{yy-6}" rx="9" ry="17" transform="rotate(25 11 {yy-6})" fill="#d9a637"/>')
    g += '<ellipse cx="0" cy="-245" rx="8" ry="16" fill="#e7b649"/>'
    g += "".join(f'<path d="M{d*6} {-160-k*14} l{d*22} -40" stroke="#e7c06a" stroke-width="2"/>' for k in range(6) for d in (-1, 1))
    return g + '</g>'


def ambar(cx, cy):
    """Ahşap ambar: açık kapılar, içi dolu çuvallar."""
    g = f'<g transform="translate({cx} {cy})">'
    g += '<path d="M-240 0 V-230 L0 -360 L240 -230 V0 Z" fill="#9c4a3a"/><path d="M-260 -222 L0 -372 L260 -222" stroke="#6e2f24" stroke-width="22" fill="none" stroke-linecap="round"/>'
    g += "".join(f'<path d="M{x} -10 V-230" stroke="#7e3a2d" stroke-width="4" opacity=".6"/>' for x in range(-210, 240, 42))
    g += '<rect x="-130" y="-220" width="260" height="220" fill="#3b2417"/>'
    # çuvallar
    for i, (x, y) in enumerate([(-80, -40), (0, -40), (80, -40), (-40, -115), (40, -115), (0, -185)]):
        g += (f'<path d="M{x-42} {y+38} Q{x-50} {y-30} {x-24} {y-40} L{x+24} {y-40} Q{x+50} {y-30} {x+42} {y+38} Z" fill="#e8d2a2" stroke="#a6844c" stroke-width="4"/>'
              f'<path d="M{x-14} {y-40} l14 -16 l14 16" fill="#e8d2a2" stroke="#a6844c" stroke-width="4"/>')
    g += '<path d="M-130 -220 L-215 -190 V-10 L-130 0 Z" fill="#b65e4e"/><path d="M130 -220 L215 -190 V-10 L130 0 Z" fill="#a3503f"/>'
    g += '<path d="M-205 -185 L-140 -20 M-140 -205 L-205 -20 M205 -185 L140 -20 M140 -205 L205 -20" stroke="#f3e2bd" stroke-width="8"/>'
    g += '<path d="M-60 -300 h120 v40 h-120 Z" fill="#f3e2bd" stroke="#6e2f24" stroke-width="4"/>'
    g += '<text x="0" y="-270" text-anchor="middle" font-size="30" font-weight="900" fill="#6e2f24">AMBAR</text>'
    return g + '</g>'


def s_c3ayet(p):
    A = p.get("_a", {})
    g = koy(1250) + iki("bel", "isaret")
    g += U + parsomen(70, 170, 940, 480, "AYET-İ KERİME")
    g += pop(f'<text x="540" y="340" text-anchor="middle" font-size="66" font-weight="800" fill="{MUREKKEP}">“Allah dilediğine</text>'
             f'<text x="540" y="430" text-anchor="middle" font-size="66" font-weight="800" fill="{MUREKKEP}">{_vurgu("[hesapsız rızık] verir.”")}</text>'
             f'<text x="540" y="560" text-anchor="middle" font-size="42" font-weight="800" fill="{ALTIN}">(Bakara, 212)</text>', A.get("ayet", 9999), 540, 400)
    g += pop(f'<circle cx="540" cy="850" r="280" fill="url(#c3_isik)" opacity=".7"/><g transform="translate(540 985) scale(.82) translate(-540 -985)">' + ambar(540, 985) + '</g>', A.get("ambar", 6), 540, 900)
    for k, (x, a) in enumerate([(250, -14), (290, -4), (330, 8), (750, -8), (790, 4), (830, 14)]):
        g += pop(basak(x, 1000, .85, a), A.get("ambar", 6) + 4 + k * 3, x, 980)
    return g, (540, 960, 1.0, 1.0)


def kapak_cuma3(p):
    g = koy(1180)
    g += '<rect width="1080" height="1920" fill="#2d1a3a" opacity=".12"/>'
    g += dv.kisi(790, 2010, .97, DAYI, "duz", "mutlu", "kisi-dayi")
    # tespih: sağ elden sarkan
    hx, hy = 790 + 146 * .97, 2010 - 436 * .97
    import math
    tes = ""
    for k in range(26):
        a = math.radians(k / 26 * 360)
        x, y = hx + math.sin(a) * 38, hy + 95 - math.cos(a) * 85
        tes += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="9" fill="#2f6b4f" stroke="#183a2a" stroke-width="2"/>'
    tes += f'<path d="M{hx:.0f} {hy+182:.0f} l-10 50 l20 0 Z" fill="#d9a637"/><circle cx="{hx:.0f}" cy="{hy+182:.0f}" r="11" fill="#d9a637"/>'
    return g + tes


dv.KAPAK_GORSEL["cuma3"] = kapak_cuma3
dv.SAHNELER.update({"c3selam": s_c3selam, "c3kart": s_c3kart, "c3saat": s_c3saat, "c3hadis": s_c3hadis, "c3dua": s_c3dua, "c3ayet": s_c3ayet})


def _k(kt, kok, d):
    return _kt(kt, kok, d) - 3


dv.ANIM_EK.update({
    "c3selam": lambda p, kt, n: {"uc": 6},
    "c3kart": lambda p, kt, n: {"kart": 6, "logo": 30},
    "c3saat": lambda p, kt, n: {"saat": 4, "hap": _k(kt, "saati", 30)},
    "c3hadis": lambda p, kt, n: {"s1": 4, "s2": _nci(p, "allah", 0, 120) - 3},
    "c3dua": lambda p, kt, n: {"ell": _k(kt, "ellerimizi", 30), "tar": _k(kt, "tarlamıza", 70), "amb": _k(kt, "ambarımıza", 100),
                               "evi": _k(kt, "evimize", 130), "nasip": _k(kt, "hayırlı", 170)},
    "c3ayet": lambda p, kt, n: {"ambar": 6, "ayet": _k(kt, "allah", 60)},
})
dv.JS_EK += r"""
function c3Hep(el,t){
  $$('.duman',el).forEach((d,i)=>{ const q=((t+i*17)%90)/90; d.setAttribute('transform','translate('+(q*14).toFixed(1)+' '+(-q*40).toFixed(1)+')'); d.setAttribute('opacity',(1-q*0.7).toFixed(2)); });
  $$('.bulut3',el).forEach((b,i)=>{ b.setAttribute('transform','translate('+((t*0.25*(i%2?1:-1))%40).toFixed(1)+' 0)'); });
  $$('.c3nabiz',el).forEach((c,i)=>{ const s=1+0.06*Math.sin(t/9+i); const cx=+c.dataset.cx, cy=+c.dataset.cy;
      c.setAttribute('transform','translate('+cx+' '+cy+') scale('+s.toFixed(3)+') translate('+(-cx)+' '+(-cy)+')'); });
  $$('.c3yelkovan',el).forEach(c=>{ c.setAttribute('transform','rotate('+((t*2)%360).toFixed(1)+' '+c.dataset.cx+' '+c.dataset.cy+')'); });
  $$('.c3akrep',el).forEach(c=>{ c.setAttribute('transform','rotate('+(300+(t*0.17)%360).toFixed(1)+' '+c.dataset.cx+' '+c.dataset.cy+')'); });
  $$('.c3pirilti',el).forEach(c=>{ const k=+c.dataset.k; c.setAttribute('opacity',(0.35+0.65*Math.abs(Math.sin(t/11+k*1.3))).toFixed(2)); });
  sallan(el,t); poplar(el,t);
}
Object.assign(SAHNE,{ c3selam:c3Hep, c3kart:c3Hep, c3saat:c3Hep, c3hadis:c3Hep, c3dua:c3Hep, c3ayet:c3Hep });
"""
