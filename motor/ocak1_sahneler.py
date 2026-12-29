"""Dayı Soruyor #33-#37 (04-08.01.2027).
#33 Çıplak / örtülü tarla: otdamla, otdeneme, otortu, otkurak, otyap  kapak: kacan (petrol)
Kaynaklar dayi_ses/<N>/senaryo_taslak.md içinde. Sahne içeriği y <= 1270.
"""
import math, random
import dayi_video as dv
import dayi, arka, cizim
import soguk_sahneler as ss
import hafta53_sahneler as h
from hafta53_sahneler import T, kutu, toprak, yagmur, bulut, fide, _n, _kz, A_, U, YESIL, KIRMIZI, KOYU, ALTIN, MAVI, KAHVE
from toprak_sahneler import pop, hap, zemin_krem, bugday, cuval, tik
from cizim import traktor

SARI = "#d9b45a"


def saman(x, y, w, hh, n, tohum=7, uz=46):
    """Yüzeye serili sap/saman çöpleri."""
    rnd = random.Random(tohum); g = ""
    for _ in range(n):
        a, b = x + rnd.random() * w, y + rnd.random() * hh; q = math.radians(rnd.uniform(-28, 28)); L = uz * rnd.uniform(.7, 1.2)
        g += f'<path d="M{a-math.cos(q)*L/2:.0f} {b-math.sin(q)*L/2:.0f} L{a+math.cos(q)*L/2:.0f} {b+math.sin(q)*L/2:.0f}" stroke="{rnd.choice(["#e6c56e","#d1a94a","#f0d68c","#b98f3a"])}" stroke-width="{rnd.choice([7,9,10])}" stroke-linecap="round"/>'
    return g


def aniz(x1, x2, y, n=16, tohum=3):
    """Ayakta kalmış anız sapları."""
    rnd = random.Random(tohum); d = (x2 - x1) / n
    return "".join(f'<path d="M{x1+k*d+rnd.random()*8:.0f} {y+6} l{rnd.uniform(-7,7):.0f} {-rnd.uniform(38,64):.0f}" stroke="{rnd.choice(["#d9b45a","#c49a3c","#ecd08a"])}" stroke-width="9" stroke-linecap="round"/>' for k in range(n))


# ---------------------------------------------------------------- konu çizimleri (hacilis)
def konu_ciplak():
    # sürülmüş çıplak tarla + arkada traktör ve pulluk
    g = '<path d="M430 1190 L1090 1165 V1500 H430 Z" fill="#7a5233"/>' + "".join(f'<path d="M{430-k*4} {1212+k*40} L1090 {1186+k*44}" stroke="#5a3a21" stroke-width="13"/><path d="M{430-k*4} {1224+k*40} L1090 {1198+k*44}" stroke="#9a6c45" stroke-width="6"/>' for k in range(6))
    return g + f'<g class="hgit" transform="translate(800 1186) scale(.42)">{traktor("mutlu")}<g transform="translate(-235 -120)">{cizim.pulluk(3, 1.0)}</g></g>'


h.KONU.update({"ciplak": konu_ciplak})


# ---------------------------------------------------------------- #33
def damla(x, y, s=1.0, renk="#42a5f5"):
    return f'<path transform="translate({x} {y}) scale({s})" d="M0 -46 C18 -14 28 0 28 16 A28 28 0 0 1 -28 16 C-28 0 -18 -14 0 -46 Z" fill="{renk}" stroke="#1565c0" stroke-width="4"/><path transform="translate({x} {y}) scale({s})" d="M-14 14 a14 14 0 0 0 10 14" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" opacity=".8"/>'


def s_otdamla(p):
    A = p.get("_a", {}); Y = 860
    g = '<rect width="1080" height="1920" fill="#c3d3de"/>' + bulut(230, 520, 1.3) + bulut(620, 505, 1.5, "#607d8b") + bulut(930, 530, 1.1)
    g += toprak(0, Y, 1080, 1060, "#8a5e3a", 0) + f'<path d="M0 {Y} H1080" stroke="#5a3a21" stroke-width="10"/>'
    g += "".join(f'<g class="odam" data-x="{x}" data-y1="600" data-y2="{Y-20}" data-i="{i}">{damla(0, 0, .8)}</g>' for i, x in enumerate((130, 300, 470, 640, 810, 960)))
    g += "".join(f'<circle class="osic" data-x="{x}" data-y="{Y}" data-i="{i}" data-k="{k}" r="{7+k%3*3}" fill="{["#5d3f26","#8a5e3a","#6d4c33"][k%3]}" opacity="0"/>' for i, x in enumerate((130, 300, 470, 640, 810, 960)) for k in range(7))
    # yüzeyden akan çamurlu su
    g += (f'<g class="hgor" data-t="{A.get("akar", 9999)}" opacity="0"><path d="M0 {Y-6} H1080 V{Y+66} H0 Z" fill="#8d6e4a"/><path d="M0 {Y-6} H1080" stroke="#64b5f6" stroke-width="9"/>'
          + "".join(f'<path class="oak" data-i="{k}" d="M0 0 q40 -18 80 0 t80 0" stroke="#d7b98c" stroke-width="8" fill="none" stroke-linecap="round"/>' for k in range(8)) + '</g>')
    g += pop(hap(540, 740, "🌧️ Damla toprağı DAĞITIR", KIRMIZI, "#fff", 44), A.get("dagitir", 9999), 540, 740)
    g += pop(f'<path d="M250 {Y+110} V{Y+250}" stroke="#90a4ae" stroke-width="18" stroke-dasharray="26 16"/><path d="M205 {Y+235} L250 {Y+300} L295 {Y+235} Z" fill="#90a4ae"/>' + tik(250, Y + 180, 46, False) + T(250, Y + 352, "içine girmez", 38, "#fff"), A.get("icine", 9999), 250, Y + 220)
    g += pop(f'<path d="M560 {Y+200} H880" stroke="#64b5f6" stroke-width="30" stroke-linecap="round"/><path d="M870 {Y+145} L960 {Y+200} L870 {Y+255} Z" fill="#64b5f6"/>' + T(740, Y + 352, "üstünden akar gider", 40, "#FFD54F"), A.get("akar", 9999), 740, Y + 230)
    g += U + ss.rozet(1, 4, KIRMIZI) + dv.baslik("1. YAĞMUR DÖVER", KIRMIZI)
    return g, (540, 860, 1.0, 1.02)


def tava(x, saman_mi):
    """Eğimli deneme tavası + üstünde yağdırma borusu. (x: sol kenar, genişlik 430)"""
    g = f'<rect x="{x}" y="468" width="430" height="26" rx="13" fill="#78909c"/>' + "".join(f'<rect x="{x+30+k*74}" y="490" width="22" height="20" fill="#546e7a"/>' for k in range(6))
    g += yagmur(x + 24, x + 420, 512, 650, 12)
    g += f'<path d="M{x} 640 L{x+430} 716 V806 L{x} 730 Z" fill="#8a5e3a" stroke="#4a301c" stroke-width="7" stroke-linejoin="round"/>'
    if saman_mi:
        g += f'<g transform="translate({x+22} 636) rotate(10)">{saman(0, 0, 385, 26, 34, 5, 44)}</g>'
    g += f'<path d="M{x+60} 742 V880 M{x+370} 796 V880" stroke="#546e7a" stroke-width="16"/><path d="M{x+20} 880 H{x+410}" stroke="#37474f" stroke-width="12" stroke-linecap="round"/>'
    return g


def cubuk(x, y, w, oran, renk, ad, sag, t):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="54" rx="16" fill="#e3dccb"/><rect class="odol" data-w="{round(w*oran)}" data-t="{t}" x="{x}" y="{y}" width="0" height="54" rx="16" fill="{renk}"/>'
            + T(x + 14, y - 14, ad, 32, KOYU, "start") + (T(x + w - 14, y + 40, sag, 40, KIRMIZI if sag.startswith("%") else KOYU, "end") if sag else ""))


def s_otdeneme(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += pop(tava(70, False) + hap(285, 590, "ÇIPLAK", KIRMIZI, "#fff", 34), 4, 285, 680)
    g += pop(tava(580, False), 4, 795, 680) + pop(f'<g transform="translate(602 636) rotate(10)">{saman(0, 0, 385, 26, 34, 5, 44)}</g>' + hap(795, 590, "%40 SAMAN", YESIL, "#fff", 34), A.get("kirk", 9999), 795, 650)
    g += pop(hap(540, 928, "🔬 Atatürk Üniversitesi denemesi", MAVI, "#fff", 34), A.get("uni", 9999), 540, 928)
    for y, k, ad, o, yz in ((1010, "alt8", "🟤 Giden toprak", .32, "%68 AZ"), (1150, "kirkuc", "💧 Akıp giden su", .57, "%43 AZ")):
        t = A.get(k, 9999)
        g += pop(kutu(70, y - 50, 940, 126, "#fff", YESIL, 26) + T(100, y + 2, ad, 36, KOYU, "start") + T(100, y + 50, "samanla örtünce", 28, "#6d5c3c", "start")
                 + f'<rect x="440" y="{y-22}" width="300" height="70" rx="18" fill="#ef9a9a"/><rect class="odol" data-w1="300" data-w="{round(300*o)}" data-t="{t+10}" x="440" y="{y-22}" width="300" height="70" rx="18" fill="{YESIL}"/>'
                 + T(880, y + 36, yz, 58, KIRMIZI), t, 540, y)
    g += U + ss.rozet(2, 4, YESIL) + dv.baslik("2. ÖLÇMÜŞLER", YESIL)
    return g, (540, 860, 1.0, 1.02)


def fig(x, y, s=1.0):
    """Fiğ: tırmanan ince sap, karşılıklı yaprakçıklar, mor çiçek; kökte azot yumruları."""
    yap = "".join(f'<ellipse cx="{(-1)**k*20}" cy="{-24-k*17}" rx="15" ry="8" fill="#43a047" transform="rotate({(-1)**k*-24} {(-1)**k*20} {-24-k*17})"/>' for k in range(8))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 Q14 -80 0 -165" stroke="#2e7d32" stroke-width="6" fill="none"/>{yap}'
            '<g fill="#8e44ad"><ellipse cx="-12" cy="-168" rx="13" ry="9"/><ellipse cx="10" cy="-180" rx="13" ry="9"/></g></g>')


def s_otortu(p):
    A = p.get("_a", {})
    g = zemin_krem()
    for cx, no in ((300, "1"), (780, "2")):
        g += pop(f'<rect x="{cx-230}" y="480" width="460" height="560" rx="32" fill="#fff" opacity=".55" stroke="#c9b98f" stroke-width="7" stroke-dasharray="26 18"/>' + T(cx, 840, no, 230, "#d8c79c"), 4, cx, 760)
    sol = '<rect x="90" y="520" width="420" height="250" fill="#d6ecf9"/>' + toprak(90, 770, 420, 150, "#8a5e3a", 0) + aniz(100, 500, 776, 15) + saman(100, 762, 395, 26, 26, 9)
    g += pop(kutu(70, 480, 460, 560, "#fff", "#b8860b") + sol + T(300, 980, "🌾 Sapı üstünde", 42) + T(300, 1024, "bırak", 38, "#8a6100"), A.get("sap", 9999), 300, 760)
    yulaf = "".join(f'<path d="M{620+k*58} 774 q{-8+k*3} -80 {4-k*2} -150" stroke="#7cb342" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M{620+k*58} 730 q22 -26 40 -22" stroke="#7cb342" stroke-width="7" fill="none" stroke-linecap="round"/>' for k in range(7))
    sag = '<rect x="570" y="520" width="420" height="250" fill="#d6ecf9"/>' + toprak(570, 770, 420, 150, "#8a5e3a", 0) + yulaf + "".join(fig(650 + k * 92, 776, .92) for k in range(4))
    g += pop(kutu(550, 480, 460, 560, "#fff", YESIL) + sag + T(780, 980, "🌱 Örtü bitkisi", 42) + T(780, 1024, "fiğ · yulaf", 38, YESIL), A.get("ortu", 9999), 780, 760)
    g += pop(f'<circle cx="540" cy="760" r="48" fill="{ALTIN}" stroke="#fff" stroke-width="6"/>' + T(540, 772, "ya da", 28), A.get("ortu", 9999), 540, 760)
    kok = "".join(f'<path d="M{650+k*92} 776 q-8 50 4 96" stroke="#e8dcc0" stroke-width="6" fill="none"/>' + "".join(f'<circle cx="{650+k*92+(-1)**j*9}" cy="{806+j*22}" r="8" fill="#f48fb1" stroke="#c2185b" stroke-width="2.5"/>' for j in range(4)) for k in range(4))
    g += pop(kok, A.get("azot", 9999), 780, 830)
    g += pop(kutu(90, 1086, 900, 150, YESIL, ALTIN) + T(540, 1150, "Fiğ gibi baklagiller", 44, "#fff") + T(540, 1208, "havanın AZOTUNU toprağa bağlar", 44, "#FFD54F"), A.get("azot", 9999) + 6, 540, 1160)
    g += U + ss.rozet(3, 4, "#b8860b") + dv.baslik("3. İKİ TÜRLÜ ÖRTÜ", "#8a6100")
    return g, (540, 860, 1.0, 1.02)


def bidon_su(x, y, oran, t=None):
    """Toprak suyu göstergesi: kap, içi mavi. oran: son doluluk."""
    H = 250; d = f'data-t="{t}" data-h1="{H}" data-h2="{round(H*oran)}" data-y="{y+H}"'
    return (f'<rect class="osu" {d} x="{x}" y="{y}" width="150" height="{H}" fill="#42a5f5"/><rect x="{x}" y="{y}" width="150" height="{H}" rx="18" fill="none" stroke="#37474f" stroke-width="10"/>'
            + "".join(f'<path d="M{x+110} {y+k*62} h34" stroke="#37474f" stroke-width="6"/>' for k in range(1, 4)))


def s_otkurak(p):
    A = p.get("_a", {}); Y = 900
    g = '<rect width="1080" height="1920" fill="#fde9c4"/><circle cx="880" cy="560" r="80" fill="#ffb300"/><circle cx="880" cy="560" r="112" fill="#ffb300" opacity=".28"/>'
    g += toprak(0, Y, 1080, 1020, "#b98d5f", 0) + "".join(f'<path d="M{30+k*120} {Y+4} l{20-(k%3)*18} 46 l-22 40 l26 44" stroke="#7a5233" stroke-width="8" fill="none"/>' for k in range(9))
    g += "".join(fig(120 + k * 86, Y + 4, .95) for k in range(6))
    g += pop(hap(330, 640, "Her yere ekilmez!", KIRMIZI, "#fff", 48), A.get("heryer", 9999), 330, 640)
    g += pop("".join(f'<g class="oic" data-i="{k}" data-x="{120+k*86}" data-y="{Y+150}">{damla(0, 0, .62)}</g>' for k in range(6)) + hap(330, 1096, "💧 O da su içer", MAVI, "#fff", 42), A.get("icer", 9999), 330, 1040)
    g += pop(kutu(690, 760, 330, 400, "#fff", KOYU) + bidon_su(780, 800, .5, A.get("yari", 9999)) + T(855, 1092, "Sonraki ekine", 32) + T(855, 1136, "kalan su", 38, MAVI), A.get("sonraki", 9999), 855, 950)
    g += pop(hap(855, 742, "yarıya inebilir", KIRMIZI, "#fff", 38), A.get("yari", 9999) + 8, 855, 742)
    g += pop(hap(540, 1218, "Ekmeden önce ilçe tarıma danış 📍", KOYU, "#FFD54F", 42), A.get("ilce", 9999), 540, 1218)
    g += U + ss.rozet(4, 4, "#e65100") + dv.baslik("4. KURAK YERDE DİKKAT", "#e65100", fs=54)
    return g, (540, 860, 1.0, 1.02)


def s_otyap(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += pop('<rect x="70" y="470" width="940" height="700" rx="36" fill="#dcecf6"/>' + toprak(70, 930, 940, 240, "#8a5e3a", 30) + "".join(bugday(110 + k * 36, 940, 190 + (k % 3) * 22) for k in range(25)) + hap(540, 560, "Dert etme Dayı! 👍", YESIL, "#fff", 56) + hap(540, 1060, "Hasattan sonra yapacağın belli", KOYU, "#FFD54F", 42), 4, 540, 820)
    g += f'<g class="hgor" data-t="{A.get("yakma", 9999)-4}" opacity="0">' + zemin_krem() + '</g>'
    alev = '<path class="oalev" d="M0 0 C-60 -40 -44 -110 -6 -160 C0 -110 40 -110 34 -64 C60 -80 58 -30 0 0 Z" fill="#ff7043"/><path class="oalev" d="M0 0 C-28 -24 -22 -58 -2 -88 C4 -58 30 -40 0 0 Z" fill="#ffca28"/>'
    g += pop(kutu(70, 470, 460, 330, "#fff", KIRMIZI) + aniz(110, 490, 690, 13, 4) + f'<g transform="translate(220 700)">{alev}</g><g transform="translate(350 700) scale(.9)">{alev}</g><path d="M100 700 H500" stroke="#5a3a21" stroke-width="14"/>' + tik(470, 530, 40, False) + T(300, 770, "Sapı YAKMA", 48, KIRMIZI), A.get("yakma", 9999), 300, 640)
    g += pop(kutu(550, 470, 460, 330, "#e8f5e9", YESIL) + '<path d="M580 700 H980" stroke="#5a3a21" stroke-width="14"/>' + saman(590, 640, 380, 54, 44, 8, 30) + tik(950, 530, 40, True) + T(780, 770, "Parçala, bırak", 48, YESIL), A.get("parcala", 9999), 780, 640)
    # sürülmüş ama üstünde sap kalan kesit
    kes = toprak(110, 960, 860, 170, "#7a5233", 14) + saman(130, 1040, 820, 70, 26, 12, 40) + saman(120, 944, 840, 24, 44, 13, 46)
    g += pop(kutu(70, 840, 940, 330, "#fff", "#b8860b") + kes + T(540, 906, "Süreceksen de HEPSİNİ gömme", 46), A.get("gomme", 9999), 540, 1000)
    g += pop(hap(540, 1212, "✅ Üstünde biraz sap kalsın", YESIL, "#fff", 46), A.get("ustunde", 9999), 540, 1212)
    g += U + dv.baslik("BU YIL HASATTAN SONRA", YESIL, fs=54)
    return g, (540, 860, 1.0, 1.02)


def kapak_kacan(p):
    g = _kz("ko33", "#04232a", "#0c5561", "#2b8c94")
    g += "".join(f'<circle cx="{(k*137)%1080}" cy="{760+(k*71)%260}" r="{3+k%3}" fill="#fff" opacity=".55"/>' for k in range(26))
    # evin sıcak penceresi: "sen evde otururken"
    g += '<g transform="translate(60 1010) scale(1.5)">' + arka._ev(0, 0, 1.0) + '<rect x="24" y="-68" width="34" height="30" fill="#ffd54f"/></g>'
    g += '<path d="M-10 1080 Q300 1000 640 1050 T1090 1030 V1920 H-10 Z" fill="#6f4728"/>' + "".join(f'<path d="M-10 {1130+k*62} Q300 {1050+k*62} 640 {1100+k*62} T1090 {1080+k*62}" stroke="#4d2f18" stroke-width="16" fill="none"/>' for k in range(9))
    # kaçan "?" çuvalı
    bac = '<path d="M-40 -6 L-96 62 L-150 52" stroke="#3b2413" stroke-width="22" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M36 -6 L74 66 L140 70" stroke="#3b2413" stroke-width="22" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<g transform="translate(330 1230) rotate(10) scale(1.45)">{bac}{cuval(0, 0, 1.0, "").replace("50 kg", "")}<circle cy="-138" r="70" fill="#FFD54F" stroke="#fff" stroke-width="8"/>' + T(0, -98, "?", 112, KIRMIZI) + '</g>'
    g += "".join(f'<path d="M{40-k*6} {1010+k*70} h{90+k*14}" stroke="#fff" stroke-width="12" stroke-linecap="round" opacity=".55"/>' for k in range(4))
    return g + dv.kisi(850, 2000, .97, "kasketli", "bel", "endise", "kisi-dayi")


def s_otepki(p):
    """tepki sahnesinin ifadeli hali: p["ifade"], p["poz"], p["usta"] (usta ifadesi)."""
    g = arka.manzara() + dv.kisi(820, 1420, .8, "genc", p.get("ustapoz", "isaret"), p.get("usta", "mutlu"), "kisi-usta") + dv.kisi(300, 1700, 1.1, "kasketli", p.get("poz", "bel"), p.get("ifade", "endise"), "kisi-dayi")
    return g + U + '<g class="balon" data-x="540" data-y="380">' + dayi.balon(60, 230, 960, 280, p["balon"], 280, 600, 62) + '</g>', (540, 1100, 1.1, 1.0)


dv.KAPAK_GORSEL.update({"kacan": kapak_kacan})
S = {"otdamla": s_otdamla, "otdeneme": s_otdeneme, "otortu": s_otortu, "otkurak": s_otkurak, "otyap": s_otyap}
dv.SAHNELER.update(S); dv.SAHNELER["otepki"] = s_otepki
dv.ANIM_EK.update({
    "otdamla": A_(dagitir="dağıtır", icine="içine", akar="üstünden"),
    "otdeneme": A_(uni="üniversitede", kirk="kırkını", alt8="giden", kirkuc="akıp"),
    "otortu": A_(sap="sapı", ortu="güzden", azot="baklagiller"),
    "otkurak": A_(heryer="her", icer="içer", sonraki="sonraki", yari="yarıya", ilce="ekmeden"),
    "otyap": A_(yakma="sapı", parcala="parçala", gomme="süreceksen", ustunde="üstünde"),
})
dv.JS_EK += r"""
function oHep(el,t){
  $$('.odam',el).forEach(c=>{ const i=+c.dataset.i,q=((t+i*5)%26)/14,y1=+c.dataset.y1,y2=+c.dataset.y2; c.setAttribute('transform',`translate(${c.dataset.x} ${(y1+(y2-y1)*Math.min(1,q*q)).toFixed(1)})`); c.setAttribute('opacity',q<1?1:0); });
  $$('.osic',el).forEach(c=>{ const i=+c.dataset.i,k=+c.dataset.k,q=(((t+i*5)%26)-14)/12; if(q<0){c.setAttribute('opacity',0);return;} const a=(-160+k*23)*Math.PI/180,r=130*q; c.setAttribute('cx',(+c.dataset.x+Math.cos(a)*r).toFixed(1)); c.setAttribute('cy',(+c.dataset.y+Math.sin(a)*r+110*q*q).toFixed(1)); c.setAttribute('opacity',(1-q*.7).toFixed(2)); });
  $$('.oak',el).forEach(c=>{ const i=+c.dataset.i; c.setAttribute('transform',`translate(${((t*8+i*165)%1320)-200} ${884+(i%3)*16})`); });
  $$('.odol',el).forEach(c=>{ const q=ease((t-(+c.dataset.t))/20),a=+(c.dataset.w1||0); c.setAttribute('width',(a+(+c.dataset.w-a)*q).toFixed(1)); });
  $$('.osu',el).forEach(c=>{ const q=ease((t-(+c.dataset.t))/24),h=+c.dataset.h1+(+c.dataset.h2-(+c.dataset.h1))*q; c.setAttribute('height',h.toFixed(1)); c.setAttribute('y',(+c.dataset.y-h).toFixed(1)); });
  $$('.oic',el).forEach(c=>{ const i=+c.dataset.i,q=((t+i*6)%34)/34; c.setAttribute('transform',`translate(${c.dataset.x} ${(+c.dataset.y-q*140).toFixed(1)}) scale(${(1-q*.5).toFixed(2)})`); c.setAttribute('opacity',(1-q*.8).toFixed(2)); });
  $$('.oalev',el).forEach((c,i)=>c.setAttribute('transform',`scale(${(1+.08*Math.sin(t*.7+i)).toFixed(3)} ${(1+.14*Math.sin(t*.9+i*2)).toFixed(3)})`));
  hHep(el,t);
}
SAHNE.otepki=SAHNE.tepki;
['otdamla','otdeneme','otortu','otkurak','otyap'].forEach(k=>{ SAHNE[k]=(el,t)=>{ bslk(el,t); oHep(el,t); }; });
"""
