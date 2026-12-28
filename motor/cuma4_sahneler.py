"""Cuma tebriği 01.01.2027 (yılın ilk günü). Yeni mekân: sabah serinliğinde CAMİ AVLUSU — revaklar, şadırvan, güvercinler. Kartlar turkuaz ÇİNİ çerçeveli.
  c4selam, c4kart (p["kart"], p["logo"]), c4soru (iş/telaş/gönül), c4ayet (cuma_mesajlari #4 KELİMESİ KELİMESİNE, Ra'd 28), c4dua (kendi duamız)
Kapak: kapak_cuma4. Kıyafet palto/mont, titreme YOK, müzik YOK. İçerik y <= 1270."""
import math
import dayi_video as dv
from toprak_sahneler import pop, hap, _kt

U = "<!--UST-->"
LACI, TURK, KIR, MUR = "#12405f", "#1597a5", "#c0392b", "#17324a"
DAYI, USTA = "kasketli_palto", "genc_mont"
DEFS = ('<defs><linearGradient id="c4_gok" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3f8fc9"/><stop offset=".45" stop-color="#a9d8ee"/><stop offset=".65" stop-color="#fdf0d8"/></linearGradient>'
        '<linearGradient id="c4_tas" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#f4ead6"/><stop offset="1" stop-color="#d8c7a8"/></linearGradient>'
        '<linearGradient id="c4_kub" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8fa9b8"/><stop offset="1" stop-color="#5b7788"/></linearGradient>'
        '<linearGradient id="c4_zem" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9cbb0"/><stop offset="1" stop-color="#a9987a"/></linearGradient>'
        '<radialGradient id="c4_isik" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff8d6" stop-opacity=".95"/><stop offset=".5" stop-color="#ffe49a" stop-opacity=".45"/><stop offset="1" stop-color="#ffe49a" stop-opacity="0"/></radialGradient></defs>')


def kubbe(x, y, r):
    return f'<path d="M{x-r} {y} A{r} {r*.86:.0f} 0 0 1 {x+r} {y} Z" fill="url(#c4_kub)"/><path d="M{x} {y-r*.86:.0f} v-{r*.3:.0f}" stroke="#d9a637" stroke-width="5"/><circle cx="{x}" cy="{y-r*1.18:.0f}" r="{max(4,r*.06):.0f}" fill="#d9a637"/>'


def minare(x, y, h):
    return (f'<rect x="{x-17}" y="{y-h}" width="34" height="{h}" fill="url(#c4_tas)"/>' + "".join(f'<rect x="{x-27}" y="{y-h*k:.0f}" width="54" height="14" rx="4" fill="#cbb892"/>' for k in (.62, .86))
            + f'<path d="M{x-19} {y-h} L{x} {y-h-105} L{x+19} {y-h} Z" fill="#5b7788"/><path d="M{x} {y-h-105} v-32" stroke="#d9a637" stroke-width="4"/>')


def guvercin(x, y, s=1.0, renk="#eef2f5", ayna=False):
    return (f'<g transform="translate({x} {y}) scale({-s if ayna else s} {s})"><path d="M-44 -8 Q-30 -44 10 -40 Q26 -62 44 -50 Q50 -38 38 -28 Q34 0 2 4 Q-24 4 -44 -8 Z" fill="{renk}" stroke="#90a4ae" stroke-width="3"/>'
            '<path d="M-60 -2 L-22 -26 L8 -20 Q-4 2 -60 -2 Z" fill="#b0bec5"/><circle cx="37" cy="-46" r="3" fill="#263238"/><path d="M47 -46 l12 4 l-12 4 Z" fill="#ff8a65"/><path d="M-4 4 v14 M8 3 v14" stroke="#ff8a65" stroke-width="4"/></g>')


def ucan_g(i):
    return (f'<g class="c4uc" data-i="{i}"><path class="kan" d="M0 0 Q-24 -40 -58 -34 Q-34 -12 0 6 Q34 -12 58 -34 Q24 -40 0 0 Z" fill="#fff" stroke="#b0bec5" stroke-width="3"/><ellipse cy="4" rx="11" ry="21" fill="#eef2f5"/></g>')


def sadirvan(x, y, s=1.0):
    g = f'<g transform="translate({x} {y}) scale({s})"><path d="M-190 -230 L0 -330 L190 -230 Z" fill="url(#c4_kub)"/><path d="M0 -330 v-34" stroke="#d9a637" stroke-width="5"/><rect x="-190" y="-234" width="380" height="20" fill="#cbb892"/>'
    g += "".join(f'<rect x="{k}" y="-214" width="16" height="150" fill="url(#c4_tas)"/>' for k in (-172, -92, 76, 156))
    g += '<rect x="-150" y="-92" width="300" height="92" rx="12" fill="#efe3ca" stroke="#b9a57e" stroke-width="5"/>' + "".join(f'<path d="M{k} -70 h-0 q14 0 14 14" stroke="#b8892f" stroke-width="7" fill="none"/><path class="c4su" d="M{k+14} -54 v46" stroke="#4fc3f7" stroke-width="5" stroke-dasharray="9 7"/>' for k in (-110, -45, 20, 85))
    return g + '</g>'


def avlu():
    g = DEFS + '<rect width="1080" height="1920" fill="url(#c4_gok)"/><circle class="c4nab" cx="540" cy="640" r="430" fill="url(#c4_isik)" opacity=".8"/>'
    g += minare(120, 930, 560) + minare(960, 930, 560) + kubbe(540, 800, 235) + '<rect x="290" y="796" width="500" height="150" fill="url(#c4_tas)"/>' + kubbe(270, 860, 105) + kubbe(810, 860, 105)
    g += "".join(f'<path d="M{330+k*90} 900 v-40 a22 24 0 0 1 44 0 v40 Z" fill="#6f8fa0"/>' for k in range(5))
    # revaklar
    g += '<rect x="0" y="905" width="1080" height="245" fill="url(#c4_tas)"/><rect x="0" y="897" width="1080" height="16" fill="#cbb892"/>'
    for k in range(6):
        x = k * 180 + 90
        g += f'<path d="M{x-62} 1150 V1010 A62 66 0 0 1 {x+62} 1010 V1150 Z" fill="#7d8f8c"/><path d="M{x-62} 1010 A62 66 0 0 1 {x+62} 1010" stroke="{KIR}" stroke-width="13" stroke-dasharray="17 17" fill="none"/>'
    g += "".join(f'<rect x="{k*180-13}" y="1000" width="26" height="150" fill="#efe3ca" stroke="#b9a57e" stroke-width="3"/>' for k in range(7))
    g += '<rect x="0" y="1148" width="1080" height="772" fill="url(#c4_zem)"/>'
    g += "".join(f'<path d="M{540+(k-6)*70} 1150 L{540+(k-6)*330} 1920" stroke="#8f7f62" stroke-width="4" opacity=".55"/>' for k in range(13)) + "".join(f'<path d="M0 {1150+k*k*16+k*24} H1080" stroke="#8f7f62" stroke-width="4" opacity=".55"/>' for k in range(1, 7))
    g += sadirvan(540, 1235, .8)
    return g + "".join(ucan_g(i) for i in range(3)) + guvercin(395, 1330, .75) + guvercin(690, 1345, .7, "#cfd8dc", True) + guvercin(560, 1400, .85)


def iki(poz_d="salla", poz_u="salla"):
    return dv.kisi(270, 1920, .88, DAYI, poz_d, "mutlu", "kisi-dayi") + dv.kisi(820, 1930, .9, USTA, poz_u, "mutlu", "kisi-usta")


def cini(x, y, w, h, baslik=None):
    def lale(cx, cy, a): return f'<g transform="translate({cx} {cy}) rotate({a}) scale(.8)"><path d="M0 22 Q-22 6 -13 -22 Q-5 -8 0 -26 Q5 -8 13 -22 Q22 6 0 22 Z" fill="{KIR}"/><path d="M-14 24 Q-28 12 -26 -4 M14 24 Q28 12 26 -4" stroke="{TURK}" stroke-width="5" fill="none"/></g>'
    g = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="34" fill="{LACI}" filter="url(#golge)"/><rect x="{x+9}" y="{y+9}" width="{w-18}" height="{h-18}" rx="27" fill="none" stroke="#e2b654" stroke-width="4"/>'
    n = int((w - 90) / 62); m = int((h - 90) / 62)
    g += "".join(f'<circle cx="{x+45+(w-90)*(k+.5)/n:.0f}" cy="{yy}" r="9" fill="{TURK if k%2 else "#fff"}"/>' for k in range(n) for yy in (y + 29, y + h - 29))
    g += "".join(f'<circle cx="{xx}" cy="{y+45+(h-90)*(k+.5)/m:.0f}" r="9" fill="{TURK if k%2 else "#fff"}"/>' for k in range(m) for xx in (x + 29, x + w - 29))
    g += f'<rect x="{x+48}" y="{y+48}" width="{w-96}" height="{h-96}" rx="20" fill="#fdfaf1"/>'
    g += "".join(f'<circle cx="{cx}" cy="{cy}" r="38" fill="#fff" stroke="{TURK}" stroke-width="5"/>' + lale(cx, cy, a) for cx, cy, a in ((x + 34, y + 34, -45), (x + w - 34, y + 34, 45), (x + 34, y + h - 34, -135), (x + w - 34, y + h - 34, 135)))
    if baslik:
        g += f'<rect x="{x+w/2-len(baslik)*13-40:.0f}" y="{y+18}" width="{len(baslik)*26+80}" height="66" rx="33" fill="{TURK}" stroke="#e2b654" stroke-width="4"/><text x="{x+w/2}" y="{y+64}" text-anchor="middle" font-size="36" font-weight="900" fill="#fff">{baslik}</text>'
    return g


def yaz(y, L, fs, ara=1.3, renk=MUR):
    v = lambda s: s.replace('[', f'<tspan fill="{KIR}">').replace(']', '</tspan>')
    return "".join(f'<text x="540" y="{y+i*fs*ara:.0f}" text-anchor="middle" font-size="{fs}" font-weight="900" fill="{renk}">{v(s)}</text>' for i, s in enumerate(L))


def kalp(x, y, s=1.0, renk="#e53950"):
    return f'<g class="c4kalp" data-x="{x}" data-y="{y}" data-s="{s}" transform="translate({x} {y}) scale({s})"><path d="M0 60 C-90 -4 -62 -78 -20 -62 Q-4 -56 0 -36 Q4 -56 20 -62 C62 -78 90 -4 0 60 Z" fill="{renk}" stroke="#fff" stroke-width="7"/><path d="M-36 -34 q8 -16 22 -12" stroke="#ffb3bd" stroke-width="7" fill="none" stroke-linecap="round"/></g>'


def s_c4selam(p):
    A = p.get("_a", {})
    g = avlu() + iki() + U + pop(hap(540, 240, "🕌 HAYIRLI CUMALAR", LACI, "#fff", 52), 6, 540, 240)
    return g + pop(hap(540, 350, "Yeni yılın ilk günü, ilk Cuması", TURK, "#fff", 40), A.get("yil", 60), 540, 350), (540, 960, 1.0, 1.0)


def s_c4kart(p):
    A = p.get("_a", {}); L, fs = p["kart"], p.get("fs", 62); h = int(len(L) * fs * 1.3 + 180)
    g = avlu() + iki(p.get("poz_d", "salla"), p.get("poz_u", "bel")) + U + pop(cini(60, 180, 960, h) + yaz(180 + 88 + fs * .8, L, fs), 5, 540, 180 + h / 2)
    if p.get("logo"):
        y = 180 + h + 40
        g += pop(f'<rect x="270" y="{y}" width="540" height="100" rx="50" fill="#fdfaf1" stroke="{TURK}" stroke-width="5" filter="url(#golge)"/><image href="LOGO" x="286" y="{y+9}" width="82" height="82"/><text x="590" y="{y+64}" text-anchor="middle" font-size="40" font-weight="900" fill="#2F5737">Yüksel Tarım ailesi</text>', 24, 540, y + 50)
    return g, (540, 960, 1.0, 1.0)


def s_c4soru(p):
    A = p.get("_a", {})
    g = avlu() + iki("bel", "bel") + U + cini(60, 180, 960, 640)
    for k, (e, t, a, y) in enumerate((("🚜", "İş bitmez", "is", 350), ("⏰", "Telaş bitmez", "telas", 470))):
        g += pop(f'<text x="250" y="{y}" font-size="70">{e}</text><text x="370" y="{y-4}" font-size="62" font-weight="900" fill="{MUR}">{t}</text>', A.get(a, 9999), 540, y - 20)
    g += pop(kalp(540, 590, .85) + yaz(735, ["Peki [gönül] nerede dinlenir?"], 54), A.get("gonul", 9999), 540, 650)
    return g, (540, 960, 1.0, 1.0)


def s_c4ayet(p):
    A = p.get("_a", {})
    g = avlu() + iki("bel", "isaret") + U + cini(60, 180, 960, 720, "AYET-İ KERİME") + '<circle class="c4nab" cx="540" cy="370" r="150" fill="url(#c4_isik)"/>' + kalp(540, 370, 1.05)
    g += pop(yaz(560, ["“Kalpler ancak", "Allah'ı anmakla", "[huzur bulur.]”"], 72, 1.2), A.get("ayet", 9999), 540, 640)
    return g + pop(yaz(830, ["(Ra'd, 28)"], 40, 1, TURK), A.get("ayet", 9999) + 10, 540, 816), (540, 960, 1.0, 1.0)


def s_c4dua(p):
    A = p.get("_a", {})
    g = avlu() + '<circle class="c4nab" cx="270" cy="1395" r="150" fill="url(#c4_isik)"/>' + iki("dua", "dua") + U + cini(60, 170, 960, 740, "RABBİM YENİ YILDA")
    for k, (e, t, a) in enumerate((("🌾", "Tarlamıza [bereket]", "tar"), ("🏡", "Evimize [huzur]", "evi"), ("🤲", "Hastalarımıza [şifa]", "has"), ("💙", "Gönlümüze [ferahlık]", "gon"))):
        y = 365 + k * 132; t = t.replace('[', f'<tspan fill="{KIR}">').replace(']', '</tspan>')
        g += pop(f'<text x="160" y="{y}" font-size="70">{e}</text><text x="275" y="{y-4}" font-size="60" font-weight="900" fill="{MUR}">{t}</text>', A.get(a, 9999), 540, y - 20)
    return g, (540, 960, 1.0, 1.0)


def kapak_cuma4(p):
    return avlu() + '<rect width="1080" height="1920" fill="#0b2f45" opacity=".12"/>' + kalp(300, 1160, 1.5) + dv.kisi(790, 2010, .97, DAYI, "dua", "mutlu", "kisi-dayi")


dv.KAPAK_GORSEL["cuma4"] = kapak_cuma4
dv.SAHNELER.update({"c4selam": s_c4selam, "c4kart": s_c4kart, "c4son": s_c4kart, "c4soru": s_c4soru, "c4ayet": s_c4ayet, "c4dua": s_c4dua})
_k = lambda kt, a, d=9999: _kt(kt, a, d) - 3
dv.ANIM_EK.update({"c4selam": lambda p, kt, n: {"yil": _k(kt, "yeni", 60)}, "c4soru": lambda p, kt, n: {"is": 4, "telas": _k(kt, "telaş"), "gonul": _k(kt, "gönül")},
                   "c4ayet": lambda p, kt, n: {"ayet": _k(kt, "kalpler")},
                   "c4dua": lambda p, kt, n: {"tar": _k(kt, "tarlamıza"), "evi": _k(kt, "evimize"), "has": _k(kt, "hastalarımıza"), "gon": _k(kt, "gönlümüzü")}})
dv.JS_EK += r"""
function c4Hep(el,t){
  $$('.c4uc',el).forEach(g=>{ const i=+g.dataset.i,q=((t*3.1+i*420)%1500)-200; g.setAttribute('transform',`translate(${(i%2?1080-q:q).toFixed(1)} ${(985+i*70+Math.sin(t*0.06+i*2)*46).toFixed(1)}) scale(${(.72-i*.08).toFixed(2)})`);
    $('.kan',g).setAttribute('transform',`scale(1 ${(Math.sin(t*0.75+i*2)).toFixed(2)})`); });
  $$('.c4su',el).forEach(c=>c.setAttribute('stroke-dashoffset',(-t*2.4).toFixed(1)));
  $$('.c4nab',el).forEach((c,i)=>c.setAttribute('opacity',(0.75+0.2*Math.sin(t/10+i)).toFixed(2)));
  $$('.c4kalp',el).forEach(c=>{ const s=(+c.dataset.s)*(1+0.06*Math.sin(t*0.22)); c.setAttribute('transform',`translate(${c.dataset.x} ${c.dataset.y}) scale(${s.toFixed(3)})`); });
  sallan(el,t); poplar(el,t);
}
['c4selam','c4kart','c4son','c4soru','c4ayet','c4dua'].forEach(k=>{ SAHNE[k]=c4Hep; });
"""
