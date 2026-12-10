"""Özel: Üç aylar + Regaip Kandili tebriği (10.12.2026, kullanıcı isteği: Hasan Dayı ve Ahmet Usta birbirinin ve
tüm İslam âleminin kandilini kutlar; WhatsApp durumu için ≤ 90 sn).
  kselam   gece cami avlusu, mahya "HOŞ GELDİN ÜÇ AYLAR", ikisi selamlaşır; üstte "🌙 ÜÇ AYLAR BAŞLADI"
  kmubarek ikisi yan yana, büyük altın kart "Regaip Kandiliniz mübarek olsun"
  kdua     ikisi dua pozunda; dua kartı satır satır (Recep rahmet · Şaban bereket · Ramazan mağfiret → toprak, sofra, gönül)
  kson     "Tüm İslam âleminin üç ayları ve Regaip Kandili mübarek olsun" + Yüksel Tarım logosu (satış yok)
Kapak: kapak_kandil (gece moru zemin, mahyalı cami, hilal, BÜYÜK Hasan Dayı sağ altta).
Sahne içeriği y <= 1270.
"""
import random
import dayi_video as dv
import cami
from toprak_sahneler import pop, hap, _kt

U = "<!--UST-->"
ALTIN, ALTIN2, GECE = "#E2B654", "#ffe9a8", "#0d1433"

DEFS = ('<defs><linearGradient id="kn_gok" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#070b24"/>'
        '<stop offset=".55" stop-color="#1c1846"/><stop offset="1" stop-color="#4a2f5e"/></linearGradient>'
        '<linearGradient id="kn_avlu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a3050"/><stop offset="1" stop-color="#161226"/></linearGradient>'
        '<radialGradient id="kn_isik" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffd98a" stop-opacity=".75"/><stop offset="1" stop-color="#ffd98a" stop-opacity="0"/></radialGradient>'
        '<filter id="kn_parla" x="-20%" y="-60%" width="140%" height="220%"><feGaussianBlur stdDeviation="5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
        '<linearGradient id="kn_kart" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b2154"/><stop offset="1" stop-color="#16123a"/></linearGradient></defs>')


def yildizlar(n=70, tohum=7, ymax=900):
    r = random.Random(tohum)
    return "".join(f'<circle class="yildiz" cx="{r.uniform(10,1070):.0f}" cy="{r.uniform(20,ymax):.0f}" r="{r.choice([1.6,2.2,2.8,3.4]):.1f}" '
                   f'fill="#fff" data-f="{r.uniform(0,6.28):.2f}"/>' for _ in range(n))


def hilal(x, y, r=70):
    return (f'<g transform="translate({x} {y})"><circle r="{r*2.2:.0f}" fill="url(#kn_isik)" opacity=".5"/>'
            f'<mask id="kn_hm{x}"><rect x="-200" y="-200" width="400" height="400" fill="#fff"/><circle cx="{r*.42:.0f}" cy="{-r*.18:.0f}" r="{r*.86:.0f}" fill="#000"/></mask>'
            f'<circle r="{r}" fill="#ffeeb5" mask="url(#kn_hm{x})" filter="url(#kn_parla)"/></g>')


def camii(oy=520, s=1.0, mahya="HOŞ GELDİN ÜÇ AYLAR", ad="k"):
    """Mahyalı cami: koyu mor gövde, kapı/pencereler içeriden aydınlık, minareler arası ışıklı yazı."""
    w, h = 1080, 620
    g = f'<g transform="translate({540-540*s:.0f} {oy}) scale({s})">'
    g += f'<rect x="250" y="{h-110}" width="580" height="100" fill="#ffcf73" opacity=".9"/>'  # iç ışık (kemerlerden görünür)
    g += f'<ellipse cx="540" cy="{h-60}" rx="420" ry="90" fill="url(#kn_isik)" opacity=".55"/>'
    g += cami.cami_svg(w, h, renk="#241c40", renk2="#3d3266").replace('<svg ', '<svg x="0" y="0" ', 1)
    # minare şerefe ışıkları
    for x in (150, 930):
        for yy in (h-470+94, h-470+194):
            g += f'<rect x="{x-18}" y="{yy}" width="36" height="5" rx="2" fill="#ffd98a" filter="url(#kn_parla)"/>'
    # mahya: minare uçları arasında ip + ışıklı yazı
    yi = h-470-40
    g += f'<path d="M150 {yi} Q540 {yi+46} 930 {yi}" stroke="#ffd98a" stroke-width="2" fill="none" opacity=".55"/>'
    if mahya:
        g += (f'<text class="mahya" x="540" y="{yi+58}" text-anchor="middle" font-size="40" font-weight="800" letter-spacing="5" '
              f'fill="#fff3c4" stroke="#ffcf73" stroke-width="1" filter="url(#kn_parla)">{mahya}</text>')
    return g + '</g>'


def kandiller(y=1140):
    """Avluda iki yer kandili (fener)."""
    g = ""
    for x in (95, 985):
        g += (f'<g class="fener" transform="translate({x} {y})"><circle cx="0" cy="-60" r="110" fill="url(#kn_isik)" opacity=".7"/>'
              f'<rect x="-6" y="-10" width="12" height="80" fill="#2b2140"/>'
              f'<path d="M-34 -20 L34 -20 L26 -100 L-26 -100 Z" fill="#ffd27a" stroke="#6b4e1e" stroke-width="5"/>'
              f'<path d="M-40 -100 L40 -100 L0 -140 Z" fill="#3a2d16" stroke="#6b4e1e" stroke-width="4"/><circle cx="0" cy="-60" r="12" fill="#fff6d8"/></g>')
    return g


def gece(mahya=True, ay=True, cami_y=400, cami_s=1.0):
    g = DEFS + '<rect width="1080" height="1920" fill="url(#kn_gok)"/>' + yildizlar()
    if ay:
        g += hilal(880, 330, 64)
    g += camii(cami_y, cami_s, "HOŞ GELDİN ÜÇ AYLAR" if mahya else "")
    zemin = cami_y + 610 * cami_s
    g += f'<rect x="0" y="{zemin:.0f}" width="1080" height="{1920-zemin:.0f}" fill="url(#kn_avlu)"/>'
    g += "".join(f'<path d="M{540+(i-6)*40} {zemin:.0f} L{540+(i-6)*230} 1920" stroke="#4b3f66" stroke-width="2" opacity=".5"/>' for i in range(13))
    g += "".join(f'<path d="M0 {zemin+k*k*12+30:.0f} H1080" stroke="#4b3f66" stroke-width="2" opacity=".45"/>' for k in range(1, 9))
    g += kandiller(zemin + 10)
    return g


def altin_kart(y, satirlar, fs=66, h=None, w=940):
    h = h or len(satirlar) * fs * 1.28 + 70
    x = 540 - w / 2
    g = (f'<rect x="{x}" y="{y}" width="{w}" height="{h:.0f}" rx="40" fill="url(#kn_kart)" stroke="{ALTIN}" stroke-width="6" filter="url(#golge)"/>'
         f'<rect x="{x+14}" y="{y+14}" width="{w-28}" height="{h-28:.0f}" rx="30" fill="none" stroke="{ALTIN}" stroke-width="2" opacity=".6"/>')
    for i, s in enumerate(satirlar):
        g += (f'<text x="540" y="{y+58+fs*0.9+i*fs*1.28:.0f}" text-anchor="middle" font-size="{fs}" font-weight="800" fill="#fff8e1">'
              + s.replace('[', f'<tspan fill="{ALTIN2}" font-weight="900">').replace(']', '</tspan>') + '</text>')
    return g


def s_kselam(p):
    A = p.get("_a", {})
    g = gece()
    g += dv.kisi(300, 1900, .84, "kasketli", "salla", "mutlu", "kisi-dayi")
    g += dv.kisi(790, 1910, .86, "genc", "salla", "mutlu", "kisi-usta")
    g += U + pop(hap(540, 235, "🌙 ÜÇ AYLAR BAŞLADI", ALTIN, GECE, 50), A.get("uc", 6), 540, 235)
    return g, (540, 960, 1.0, 1.0)


def s_kmubarek(p):
    A = p.get("_a", {})
    g = gece(cami_y=470, cami_s=.92)
    g += dv.kisi(290, 1920, .88, "kasketli", "salla", "mutlu", "kisi-dayi")
    g += dv.kisi(800, 1930, .9, "genc", "bel", "mutlu", "kisi-usta")
    g += U + pop(altin_kart(200, ["Regaip Kandiliniz", "[mübarek] olsun"], 74), A.get("kart", 8), 540, 320)
    return g, (540, 960, 1.0, 1.0)


DUA = [("🌙", "Recep'in [rahmetini]", "Recep"), ("🌾", "Şaban'ın [bereketini]", "Şaban"), ("🤲", "Ramazan'ın [mağfiretini]", "Ramazan")]


def s_kdua(p):
    A = p.get("_a", {})
    g = gece(mahya=False, cami_y=560, cami_s=.85)
    g += dv.kisi(290, 1920, .9, "kasketli", "dua", "mutlu", "kisi-dayi")
    g += dv.kisi(800, 1930, .92, "genc", "dua", "mutlu", "kisi-usta")
    g += U + (f'<rect x="70" y="200" width="940" height="540" rx="40" fill="url(#kn_kart)" stroke="{ALTIN}" stroke-width="6" filter="url(#golge)" opacity=".96"/>'
              f'<text x="540" y="272" text-anchor="middle" font-size="44" font-weight="800" fill="{ALTIN}" letter-spacing="3">RABBİM</text>')
    for i, (e, t, k) in enumerate(DUA):
        y = 362 + i * 100
        g += pop(f'<text x="150" y="{y}" font-size="58">{e}</text><text x="236" y="{y}" font-size="56" font-weight="800" fill="#fff8e1">'
                 + t.replace('[', f'<tspan fill="{ALTIN2}">').replace(']', '</tspan>') + '</text>', A.get(f"d{i}", 10 + i * 40), 160, y - 20)
    g += pop(f'<text x="540" y="{362+3*100-8}" text-anchor="middle" font-size="44" font-weight="700" fill="#e8dcff">toprağımıza, sofralarımıza ve</text>'
             f'<text x="540" y="{362+3*100+48}" text-anchor="middle" font-size="44" font-weight="700" fill="#e8dcff">gönüllerimize nasip eylesin 🤲</text>',
             A.get("nasip", 140), 540, 670)
    return g, (540, 960, 1.0, 1.0)


def s_kson(p):
    A = p.get("_a", {})
    g = gece(mahya=False, cami_y=560, cami_s=.85)
    g += dv.kisi(290, 1920, .88, "kasketli", "salla", "mutlu", "kisi-dayi")
    g += dv.kisi(800, 1930, .9, "genc", "salla", "mutlu", "kisi-usta")
    g += U + pop(altin_kart(170, ["Tüm İslam âleminin", "üç ayları ve", "Regaip Kandili", "[mübarek] olsun"], 64), A.get("kart", 6), 540, 330)
    g += pop('<g><rect x="290" y="600" width="500" height="96" rx="48" fill="#F7F1E3" filter="url(#golge)"/>'
             '<image href="LOGO" x="308" y="608" width="80" height="80"/>'
             f'<text x="590" y="662" text-anchor="middle" font-size="38" font-weight="900" fill="#2F5737">Yüksel Tarım ailesi</text></g>', A.get("logo", 40), 540, 648)
    return g, (540, 960, 1.0, 1.0)


def kapak_kandil(p):
    """Kapak: gece moru zemin, mahyalı cami ortada büyük, hilal, BÜYÜK Hasan Dayı sağ altta (selam veriyor)."""
    g = DEFS + '<rect width="1080" height="1920" fill="url(#kn_gok)"/>' + yildizlar(90, 11, 1100)
    g += hilal(885, 585, 58)
    g += camii(700, .95)
    g += '<rect x="0" y="1280" width="1080" height="640" fill="url(#kn_avlu)"/>' + kandiller(1290)
    g += dv.kisi(780, 2010, .95, "kasketli", "salla", "mutlu", "kisi-dayi")
    return g


dv.KAPAK_GORSEL["kandil"] = kapak_kandil
dv.SAHNELER.update({"kselam": s_kselam, "kmubarek": s_kmubarek, "kdua": s_kdua, "kson": s_kson})
dv.ANIM_EK.update({
    "kselam": lambda p, kt, n: {"uc": 6},
    "kmubarek": lambda p, kt, n: ({"kart": max(4, _kt(kt, "mübarek", 30) - 20)} if p.get("konusan") == "usta" else {"kart": -40}),
    "kdua": lambda p, kt, n: ({"d0": _kt(kt, "Recep", 20) - 3, "d1": _kt(kt, "Şaban", 60) - 3, "d2": _kt(kt, "Ramazan", 100) - 3,
                               "nasip": _kt(kt, "toprağımıza", 150) - 3} if "Recep" in p.get("metin", "") else {"d0": -40, "d1": -40, "d2": -40, "nasip": -40}),
    "kson": lambda p, kt, n: {"kart": 6, "logo": 40},
})
dv.JS_EK += r"""
function knYildiz(el,t){ $$('.yildiz',el).forEach(s=>{ s.setAttribute('opacity',(0.45+0.55*Math.abs(Math.sin(t*0.06+(+s.dataset.f)))).toFixed(2)); }); }
function knMahya(el,t){ $$('.mahya',el).forEach(m=>m.setAttribute('opacity',(0.82+0.18*Math.sin(t*0.15)).toFixed(2))); }
function knFener(el,t){ $$('.fener',el).forEach((f,i)=>{ const c=f.firstElementChild; if(c) c.setAttribute('opacity',(0.55+0.2*Math.sin(t*0.3+i*2)).toFixed(2)); }); }
function knHep(el,t){ knYildiz(el,t); knMahya(el,t); knFener(el,t); sallan(el,t); poplar(el,t); }
Object.assign(SAHNE,{ kselam:knHep, kmubarek:knHep, kdua:knHep, kson:knHep });
"""
