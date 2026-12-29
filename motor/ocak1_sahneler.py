"""Dayı Soruyor #33-#37 (04-08.01.2027).
#33 Çıplak / örtülü tarla: otdamla, otdeneme, otortu, otkurak, otyap  kapak: kacan (petrol)
#34 İlaçlama saati: ilserin, ildamla, ilruzgar, ilyagmur, ilari, ilozet, ilaksam  kapak: gulenot (bordo)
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


# ================================================================ #34 İlaçlama saati
def misir(x, y, hh=300, s=1.0):
    yap = "".join(f'<path d="M0 {-hh*o:.0f} q{yon*70} {-60} {yon*124} {14}" stroke="#558b2f" stroke-width="15" fill="none" stroke-linecap="round"/>' for o, yon in ((.22, -1), (.34, 1), (.5, -1), (.62, 1), (.76, -1)))
    koc = f'<g transform="translate(20 {-hh*.52:.0f}) rotate(18)"><ellipse rx="19" ry="46" fill="#fbc02d" stroke="#c79100" stroke-width="3"/><path d="M-19 14 Q0 60 19 14 L14 54 H-14 Z" fill="#7cb342"/></g>'
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V{-hh}" stroke="#689f38" stroke-width="16" stroke-linecap="round"/>{yap}{koc}<path d="M0 {-hh} l-22 -44 M0 {-hh} l0 -56 M0 {-hh} l22 -44" stroke="#d4a94a" stroke-width="7" stroke-linecap="round"/></g>'


def ot(x, y, s=1.0, olu=False, yuz=None):
    """Sirken benzeri geniş yapraklı ot. olu: kurumuş, eğik. yuz: 'gulen' | None"""
    c, c2, sp = ("#a1887f", "#8d6e63", "#795548") if olu else ("#66a03f", "#4c7f2b", "#4c7f2b")
    yp = lambda a, L, b=1.0: f'<g transform="rotate({a})"><path d="M0 0 C{-40*b} {-L*.35:.0f} {-34*b} {-L*.72:.0f} 0 {-L} C{34*b} {-L*.72:.0f} {40*b} {-L*.35:.0f} 0 0 Z" fill="{c}" stroke="{c2}" stroke-width="4"/><path d="M0 -8 V{-L+16}" stroke="{c2}" stroke-width="4"/></g>'
    if olu:
        gov = f'<path d="M0 0 Q6 -70 60 -104" stroke="{sp}" stroke-width="13" fill="none" stroke-linecap="round"/><g transform="translate(14 -58)">{yp(150, 74)}{yp(-128, 66)}</g><g transform="translate(60 -104)">{yp(118, 78)}{yp(162, 70)}{yp(78, 58)}</g>'
        return f'<g transform="translate({x} {y}) scale({s})">{gov}</g>'
    gov = f'<path d="M0 0 V-170" stroke="{sp}" stroke-width="15" stroke-linecap="round"/><g transform="translate(0 -46)">{yp(-72, 96)}{yp(72, 96)}</g><g transform="translate(0 -104)">{yp(-54, 104)}{yp(54, 104)}</g><g transform="translate(0 -160)">{yp(-26, 100)}{yp(26, 100)}{yp(0, 116)}</g>'
    if yuz:
        gov += '<g transform="translate(0 -196)"><circle cx="-19" r="13" fill="#fff"/><circle cx="19" r="13" fill="#fff"/><circle cx="-16" cy="2" r="6" fill="#1b1b1b"/><circle cx="22" cy="2" r="6" fill="#1b1b1b"/><path d="M-26 20 Q0 56 26 20 Z" fill="#7f1414" stroke="#fff" stroke-width="4"/></g>'
    return f'<g transform="translate({x} {y}) scale({s})">{gov}</g>'


def ari(x, y, s=1.0, i=0):
    return (f'<g class="ilari" data-x="{x}" data-y="{y}" data-s="{s}" data-i="{i}" transform="translate({x} {y}) scale({s})"><ellipse class="ilkan" cx="-6" cy="-26" rx="15" ry="26" fill="#e3f2fd" opacity=".9" stroke="#90a4ae" stroke-width="2" transform="rotate(-24 -6 -10)"/>'
            '<ellipse cx="0" cy="0" rx="34" ry="22" fill="#ffca28" stroke="#5d4037" stroke-width="3"/><path d="M-12 -20 V20 M4 -22 V22" stroke="#3e2723" stroke-width="9"/><circle cx="32" cy="-4" r="15" fill="#3e2723"/><circle cx="37" cy="-8" r="4" fill="#fff"/></g>')


def kovan(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-84" y="-20" width="20" height="26" fill="#5d4037"/><rect x="64" y="-20" width="20" height="26" fill="#5d4037"/><rect x="-96" y="-120" width="192" height="104" rx="8" fill="#ffe082" stroke="#b28704" stroke-width="6"/>'
            '<rect x="-96" y="-206" width="192" height="84" rx="8" fill="#fff3c4" stroke="#b28704" stroke-width="6"/><rect x="-110" y="-230" width="220" height="28" rx="8" fill="#90a4ae" stroke="#546e7a" stroke-width="5"/><rect x="-46" y="-42" width="92" height="16" rx="8" fill="#3e2723"/><path d="M-60 -14 H60" stroke="#b28704" stroke-width="10"/></g>')


def saatkadran(x, y, r, saat, renk="#fff", cls=""):
    """saat: ondalık (12 = öğle). cls verilirse akrep/yelkovan döner."""
    a, b = saat % 12 * 30, (saat % 1) * 360
    return (f'<g transform="translate({x} {y})"><circle r="{r}" fill="{renk}" stroke="{KOYU}" stroke-width="{r*.09:.0f}" filter="url(#golge)"/>' + "".join(f'<rect x="{-r*.03:.1f}" y="{-r*.86:.0f}" width="{r*.06:.1f}" height="{r*(.2 if k%3==0 else .11):.0f}" fill="{KOYU}" transform="rotate({k*30})"/>' for k in range(12))
            + f'<g class="{cls}" data-hz=".5"><rect x="{-r*.05:.1f}" y="{-r*.52:.0f}" width="{r*.1:.1f}" height="{r*.56:.0f}" rx="6" fill="{KOYU}" transform="rotate({a:.0f})"/></g><g class="{cls}" data-hz="6"><rect x="{-r*.035:.1f}" y="{-r*.76:.0f}" width="{r*.07:.1f}" height="{r*.8:.0f}" rx="5" fill="{KIRMIZI}" transform="rotate({b:.0f})"/></g><circle r="{r*.09:.0f}" fill="{ALTIN}"/></g>')


def konu_misir():
    g = '<path d="M430 1190 L1090 1165 V1500 H430 Z" fill="#7a5233"/>'
    return g + "".join(misir(x, 1196, 400, .86) for x in (560, 790, 1010)) + "".join(f'<g class="sallan2x">{ot(x, 1216, sc, False, yz)}</g>' for x, sc, yz in ((672, 1.12, "gulen"), (902, .92, None)))


def konu_ogle():
    # tepede güneş, masada çay
    g = '<circle cx="800" cy="690" r="150" fill="#ffb300" opacity=".25"/><circle cx="800" cy="690" r="104" fill="#ffb300"/>' + "".join(f'<path d="M800 556 V516" stroke="#ffb300" stroke-width="16" stroke-linecap="round" transform="rotate({k*30} 800 690)"/>' for k in range(12))
    g += '<ellipse cx="790" cy="1100" rx="215" ry="42" fill="#a1662f" stroke="#6d4322" stroke-width="7"/><path d="M790 1136 V1290 M700 1296 H880" stroke="#6d4322" stroke-width="24" stroke-linecap="round"/>'
    cay = '<ellipse cx="0" cy="4" rx="58" ry="15" fill="#fff" stroke="#b71c1c" stroke-width="5"/><path d="M-34 -104 C-30 -66 -20 -60 -24 -36 C-28 -14 -30 -6 -22 0 H22 C30 -6 28 -14 24 -36 C20 -60 30 -66 34 -104 Z" fill="#c0392b" opacity=".92" stroke="#fff" stroke-width="5"/><ellipse cy="-104" rx="34" ry="9" fill="#e57373" stroke="#fff" stroke-width="4"/>'
    return g + f'<g transform="translate(730 1090) scale(1.15)">{cay}</g><g transform="translate(880 1096)"><ellipse rx="66" ry="17" fill="#fff" stroke="#90a4ae" stroke-width="5"/><path d="M-40 -6 q40 -44 80 0 Z" fill="#e6b84a"/></g>' + '<g class="buharx">' + "".join(f'<path d="M{716+k*16} 950 q12 -22 0 -44 t0 -40" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round" opacity=".75"/>' for k in range(3)) + '</g>'


h.KONU.update({"misir": konu_misir, "ogle": konu_ogle})


def s_ilsaat(p):
    A = p.get("_a", {})
    g = arka.manzara() + dv.kisi(170, 1960, .92, "kasketli", "bel", "endise", "kisi-dayi") + dv.kisi(905, 1980, .98, "genc", "isaret", "mutlu", "kisi-usta") + U
    g += pop(kutu(90, 380, 900, 130, "#fff", YESIL, 65) + T(540, 466, "İlacı saat kaçta attın?", 58, YESIL), 5, 540, 445) + saatkadran(540, 760, 190, 0, "#fff", "hdonx")
    return g, (540, 900, 1.0, 1.05)


def s_ilserin(p):
    A = p.get("_a", {})
    g = zemin_krem()
    for cx, c1, c2, ad, c in ((285, "#cfe3f5", "#e8f3fb", "🌙 SERİN", MAVI), (795, "#ffd49a", "#fff0cf", "🔥 SICAK", KIRMIZI)):
        gun = f'<circle cx="{cx-120}" cy="640" r="42" fill="#fff59d"/><circle cx="{cx-102}" cy="628" r="38" fill="{c1}"/>' if c == MAVI else f'<circle cx="{cx-120}" cy="640" r="48" fill="#ff8f00"/><circle cx="{cx-120}" cy="640" r="70" fill="#ff8f00" opacity=".25"/>'
        g += pop(kutu(cx - 215, 470, 430, 560, "#fff", c) + f'<rect x="{cx-195}" y="570" width="390" height="270" fill="{c1}"/>' + gun + toprak(cx - 195, 840, 390, 60, "#8a5e3a", 0) + T(cx, 546, ad, 50, c), 4, cx, 750)
        # canlı ot, sonuç gelince sağda canlı kalır / solda kurur
        t = A.get("serinde" if c == MAVI else "sicakta", 9999)
        g += f'<g class="ilsol" data-t="{t}">' + "".join(ot(cx + dx, 846, .82) for dx in (-20, 110)) + '</g>'
        g += f'<g class="hgor" data-t="{t}" opacity="0">' + ("".join(ot(cx + dx, 846, .82, True) for dx in (-40, 90)) if c == MAVI else "".join(ot(cx + dx, 846, .82, False, "gulen") for dx in (-20, 110))) + '</g>'
        g += pop(T(cx, 988, "%98 etki" if c == MAVI else "%33 etki", 74, YESIL if c == MAVI else KIRMIZI), A.get("yuz98" if c == MAVI else "yuz33", 9999), cx, 965)
    g += pop(hap(540, 1092, "🔬 Aydın · Adnan Menderes Üni. · Haziran", MAVI, "#fff", 34), A.get("aydin", 9999), 540, 1092)
    g += pop(hap(540, 1186, "Aynı ilaç · aynı doz · sirken otu", KOYU, "#FFD54F", 42), A.get("ayni", 9999), 540, 1186)
    g += U + ss.rozet(1, 4, MAVI) + dv.baslik("1. SERİNLİK", MAVI)
    return g, (540, 860, 1.0, 1.02)


def s_ildamla(p):
    A = p.get("_a", {})
    g = '<rect width="1080" height="1920" fill="#ffe3b0"/><circle cx="880" cy="560" r="86" fill="#ff8f00"/><circle cx="880" cy="560" r="124" fill="#ff8f00" opacity=".25"/>' + toprak(0, 1150, 1080, 770, "#a9794c", 0)
    g += '<rect x="60" y="600" width="640" height="26" rx="13" fill="#37474f"/>' + "".join(f'<rect x="{150+k*220-12}" y="626" width="24" height="26" fill="#546e7a"/><path d="M{150+k*220-22} 652 h44 l-10 30 h-24 Z" fill="#ef6c00"/>' for k in range(3))
    g += "".join(ot(150 + k * 220, 1158, 1.05, False, "gulen" if k == 1 else None) for k in range(3))
    g += "".join(f'<g class="ilkuc" data-x="{150+k*220+(j-1)*46}" data-i="{k*3+j}">{damla(0, 0, .8, "#66bb6a")}</g>' for k in range(3) for j in range(3))
    g += pop(kutu(735, 700, 300, 330, "#fff", KIRMIZI) + damla(810, 830, 1.35, "#66bb6a") + '<path d="M860 830 h44" stroke="#c62828" stroke-width="10"/><path d="M898 810 l28 20 l-28 20 Z" fill="#c62828"/>' + damla(968, 840, .6, "#66bb6a") + T(885, 948, "Damla", 44) + T(885, 1000, "küçülür", 48, KIRMIZI), A.get("kuculur", 9999), 885, 860)
    g += pop(hap(540, 1220, "💨 Ota varmadan uçar gider", KIRMIZI, "#fff", 50), A.get("ucar", 9999), 540, 1220)
    g += U + ss.rozet(1, 4, KIRMIZI) + dv.baslik("SICAK VE KURU HAVADA", KIRMIZI, fs=52)
    return g, (540, 860, 1.0, 1.02)


def dal(x, y, s=1.0, cls=""):
    yp = "".join(f'<ellipse cx="{60+k*44}" cy="{-22 if k%2 else 24}" rx="28" ry="13" fill="#558b2f" transform="rotate({-30 if k%2 else 30} {60+k*44} {-22 if k%2 else 24})"/>' for k in range(6))
    return f'<g transform="translate({x} {y}) scale({s})"><g class="{cls}"><path d="M0 0 Q150 -16 320 10" stroke="#6d4c33" stroke-width="15" fill="none" stroke-linecap="round"/>{yp}</g></g>'


def s_ilruzgar(p):
    A = p.get("_a", {})
    g = '<rect width="1080" height="1920" fill="#dbeaf3"/>' + arka._bulut(230, 560, .6) + '<path d="M0 1080 Q300 1050 1080 1090 V1920 H0 Z" fill="#7cb342"/>'
    # sol: sakin, sağ: rüzgârlı
    g += pop(kutu(65, 480, 450, 560, "#eef7fc", YESIL) + f'<rect x="100" y="610" width="22" height="400" fill="#6d4c33"/>' + dal(112, 650, .98) + dal(112, 780, .82) + tik(465, 540, 40, True) + T(290, 556, "SAKİN", 52, YESIL) + T(290, 976, "ilaç at", 50, YESIL), A.get("sakin", 9999), 290, 760)
    ruz = "".join(f'<path class="ilruz" data-i="{k}" d="M0 0 q40 -20 90 0 t90 0" stroke="#78909c" stroke-width="8" fill="none" stroke-linecap="round"/>' for k in range(5))
    g += ('<defs><clipPath id="ilrz"><rect x="575" y="590" width="430" height="350"/></clipPath></defs>' + pop(kutu(565, 480, 450, 560, "#fff3e9", KIRMIZI) + f'<g clip-path="url(#ilrz)">{ruz}</g><rect x="600" y="610" width="22" height="400" fill="#6d4c33"/>' + dal(612, 650, .98, "ilsal") + dal(612, 780, .82, "ilsal") + tik(965, 540, 40, False) + T(790, 556, "RÜZGÂRLI", 48, KIRMIZI) + T(790, 976, "hiç çalıştırma", 46, KIRMIZI), A.get("dallar", 9999), 790, 760))
    g += pop(hap(540, 1130, "🌿 İnce dallar durmadan sallanıyorsa...", KOYU, "#FFD54F", 40), A.get("dallar", 9999) + 6, 540, 1130)
    g += pop(hap(540, 1222, "🛑 Makineyi hiç çalıştırma!", KIRMIZI, "#fff", 48), A.get("calistir", 9999), 540, 1222)
    g += U + ss.rozet(2, 4, YESIL) + dv.baslik("2. RÜZGÂR", YESIL)
    return g, (540, 860, 1.0, 1.02)


def s_ilyagmur(p):
    A = p.get("_a", {})
    g = '<rect width="1080" height="1920" fill="#cddbe5"/>' + bulut(210, 530, 1.1) + bulut(560, 515, 1.35, "#607d8b") + bulut(890, 535, 1.15) + yagmur(80, 1010, 590, 1130, 24) + toprak(0, 1140, 1080, 780, "#7a5233", 0) + "".join(ot(120 + k * 210, 1148, .8) for k in range(5))
    g += pop(kutu(90, 660, 900, 220, "#fff", MAVI) + saatkadran(215, 770, 84, 6, "#e3f2fd") + T(620, 748, "İlaçtan sonraki", 46) + T(620, 838, "6 SAAT", 88, MAVI), A.get("alti", 9999), 540, 770)
    g += pop(hap(540, 936, "🌧️ Yağarsa etkisi düşebilir", KIRMIZI, "#fff", 46), A.get("dusebilir", 9999), 540, 936)
    g += pop(kutu(80, 996, 450, 130, "#e1f5fe", "#0288d1") + T(305, 1078, "❄️ Donda atma", 48, "#01579b"), A.get("don", 9999), 305, 1060)
    g += pop(kutu(550, 996, 450, 130, "#fffde7", "#b8860b") + T(775, 1078, "🏷️ Etikete uy", 48, "#8a6100"), A.get("etiket", 9999), 775, 1060)
    g += U + ss.rozet(3, 4, "#0277bd") + dv.baslik("3. YAĞMUR VE SOĞUK", "#0277bd")
    return g, (540, 860, 1.0, 1.02)


def s_ilari(p):
    A = p.get("_a", {})
    g = '<defs><linearGradient id="ilgk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5c6bc0"/><stop offset=".6" stop-color="#ffab91"/><stop offset="1" stop-color="#ffe0b2"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#ilgk)"/><circle cx="800" cy="820" r="92" fill="#ff7043"/>'
    g += '<path d="M0 850 Q300 790 620 840 T1080 830 V1920 H0 Z" fill="#6b8e3a"/>' + "".join(f'<g transform="translate({40+k*78} {900+(k%3)*34})"><path d="M0 0 V44" stroke="#33691e" stroke-width="6"/>' + "".join(f'<circle cx="{round(14*math.cos(a*1.047))}" cy="{round(14*math.sin(a*1.047))}" r="10" fill="{["#fff","#f8bbd0","#fff176"][k%3]}"/>' for a in range(6)) + '<circle r="8" fill="#f9a825"/></g>' for k in range(14))
    g += kovan(240, 880, 1.05) + "".join(ari(x, y, .95, i) for i, (x, y) in enumerate(((430, 660), (560, 740), (700, 640), (390, 780))))
    g += pop(hap(540, 520, "📜 Arıcılık Yönetmeliği, madde 30", KOYU, "#FFD54F", 40), A.get("yonetmelik", 9999), 540, 520)
    g += pop(kutu(80, 990, 450, 236, "#fff", "#e65100") + T(305, 1062, "🌅 Akşamüzeri", 50, "#e65100") + T(305, 1130, "arı uçmazken", 48) + T(305, 1194, "ilaçla", 46, YESIL), A.get("aksam", 9999), 305, 1108)
    g += pop(kutu(550, 990, 450, 236, "#fff", MAVI) + T(775, 1062, "📢 10 gün önce", 50, MAVI) + T(775, 1130, "muhtara +", 46) + T(775, 1194, "ilçe tarıma haber", 44), A.get("on", 9999), 775, 1108)
    g += U + ss.rozet(4, 4, "#e65100") + dv.baslik("4. ARI", "#e65100")
    return g, (540, 860, 1.0, 1.02)


def s_ilozet(p):
    """Dayı cevabı toparlıyor."""
    A = p.get("_a", {})
    g = '<defs><linearGradient id="ilgo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3949ab"/><stop offset=".55" stop-color="#ff8a65"/><stop offset=".8" stop-color="#ffe0b2"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#ilgo)"/><circle cx="820" cy="1080" r="104" fill="#ff7043"/><path d="M0 1130 Q400 1080 1080 1130 V1920 H0 Z" fill="#6d4c33"/>'
    g += "".join(f'<path d="M{540+(k-6)*30} 1120 L{540+(k-6)*260} 1920" stroke="#55381f" stroke-width="12"/>' for k in range(13))
    g += dv.kisi(235, 1960, 1.22, "kasketli", "isaret", "mutlu", "kisi-dayi") + U
    for i, (e, ad, k) in enumerate((("🌅", "Güneş inecek", "gunes"), ("🍃", "Hava serinleyecek", "hava"), ("🐝", "Arı kovana dönecek", "ari"))):
        y = 420 + i * 160
        g += pop(kutu(370, y, 640, 132, "#fff", YESIL, 40) + T(450, y + 90, e, 70) + T(520, y + 84, ad, 43, KOYU, "start"), A.get(k, 9999), 690, y + 66)
    g += pop(hap(690, 930, "Ben o zaman çıkacağım! ✅", YESIL, "#fff", 44), A.get("zaman", 9999), 690, 930)
    return g, (540, 900, 1.0, 1.03)


def s_ilaksam(p):
    """Gün batımında arkadan traktör + asılır pülverizatör, bom açık."""
    from ilac_sahneler import pulv
    A = p.get("_a", {})
    g = '<defs><linearGradient id="ilga" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#303f9f"/><stop offset=".6" stop-color="#ff8a65"/><stop offset="1" stop-color="#ffe0b2"/></linearGradient></defs><rect width="1080" height="1000" fill="url(#ilga)"/><circle cx="540" cy="800" r="150" fill="#ff7043"/><circle cx="540" cy="800" r="210" fill="#ff7043" opacity=".25"/>'
    g += '<path d="M0 880 Q400 840 1080 880 V1920 H0 Z" fill="#5d7d33"/>' + "".join(f'<path d="M{540+(k-7)*34} 872 L{540+(k-7)*300} 1920" stroke="#46611f" stroke-width="14"/>' for k in range(15))
    g += f'<g transform="translate(540 1130) scale(.98)">{h.trk_arka()}</g><g transform="translate(540 1110) scale(.72)">{pulv(.7, 9, 620)}</g>'
    g += "".join(f'<path class="ilsp" data-i="{k}" d="M{540+(k-4)*104} 1088 l-34 96 h68 Z" fill="#e3f2fd" opacity=".5"/>' for k in range(9))
    g += pop(hap(290, 420, "❌ İkindi sıcağı", KIRMIZI, "#fff", 38), A.get("ikindi", 9999), 300, 420) + pop(hap(775, 420, "✅ Güneş batarken", YESIL, "#fff", 38), A.get("gunes", 9999), 760, 420)
    g += U + dv.baslik("YAZIN DOĞRU VAKİT", "#e65100", fs=56)
    return g, (540, 860, 1.0, 1.02)


def kapak_gulenot(p):
    g = _kz("ko34", "#2b0410", "#7d1230", "#b8405a") + '<circle cx="250" cy="850" r="120" fill="#ffb300" opacity=".22"/>'
    g += toprak(-10, 1330, 1100, 600, "#4a2a18", 0) + '<path d="M0 1330 H1080" stroke="#7a4a2a" stroke-width="14"/>'
    g += ot(400, 1345, 2.35, False, "gulen") + ot(655, 1345, .95)
    # ilaç şişesi (devrilmiş, boş)
    g += f'<g transform="translate(40 1286) rotate(84) scale(1.05)"><rect x="-52" y="-190" width="104" height="190" rx="18" fill="#fff" stroke="#90a4ae" stroke-width="7"/><rect x="-26" y="-226" width="52" height="40" rx="8" fill="#ef6c00"/><rect x="-52" y="-140" width="104" height="92" fill="#ffca28"/>' + T(0, -78, "İLAÇ", 38) + '</g>'
    return g + dv.kisi(850, 2000, .97, "kasketli", "bel", "endise", "kisi-dayi")


dv.KAPAK_GORSEL["gulenot"] = kapak_gulenot
S34 = {"ilsaat": s_ilsaat, "ilserin": s_ilserin, "ildamla": s_ildamla, "ilruzgar": s_ilruzgar, "ilyagmur": s_ilyagmur, "ilari": s_ilari, "ilozet": s_ilozet, "ilaksam": s_ilaksam}
dv.SAHNELER.update(S34)
dv.ANIM_EK.update({
    "ilserin": A_(aydin="aydında", ayni="aynı", serinde="serinde", yuz98="yüzde", sicakta="sıcakta", yuz33=("yüzde", 1)),
    "ildamla": A_(kuculur="küçülür", ucar="ota"),
    "ilruzgar": lambda p, kt, n: {"sakin": 6, "dallar": _n(p, "ince"), "calistir": _n(p, "makineyi")},
    "ilyagmur": A_(alti="altı", dusebilir="etkisi", don="don", etiket="etiketi"),
    "ilari": A_(yonetmelik="yönetmelik", aksam="akşamüzeri", on="on"),
    "ilozet": A_(gunes="güneş", hava="hava", ari="arı", zaman="ben"),
    "ilaksam": A_(ikindi="ikindi", gunes="güneş"),
})
dv.JS_EK += r"""
function iHep(el,t){
  $$('.ilari',el).forEach(c=>{ const i=+c.dataset.i,a=t*0.09+i*1.7; c.setAttribute('transform',`translate(${(+c.dataset.x+Math.sin(a)*46).toFixed(1)} ${(+c.dataset.y+Math.sin(a*2.1)*24).toFixed(1)}) scale(${(Math.cos(a)>=0?1:-1)*(+c.dataset.s)} ${c.dataset.s})`); });
  $$('.ilkan',el).forEach((c,i)=>c.setAttribute('transform',`rotate(${-24+(t%2?16:-12)} -6 -10)`));
  $$('.ilsol',el).forEach(c=>c.setAttribute('opacity',Math.max(0,Math.min(1,1-(t-(+c.dataset.t))/8)).toFixed(2)));
  $$('.ilkuc',el).forEach(c=>{ const i=+c.dataset.i,q=((t+i*7)%40)/40; c.setAttribute('transform',`translate(${(+c.dataset.x+q*q*60).toFixed(1)} ${(720+q*230).toFixed(1)}) scale(${Math.max(.05,1-q*1.05).toFixed(2)})`); c.setAttribute('opacity',(q>.85?(1-q)/.15:1).toFixed(2)); });
  $$('.ilsal',el).forEach((c,i)=>c.setAttribute('transform',`rotate(${(Math.sin(t*0.55+i)*11).toFixed(2)})`));
  $$('.ilruz',el).forEach(c=>{ const i=+c.dataset.i; c.setAttribute('transform',`translate(${((t*13+i*150)%680)+470} ${640+i*62})`); });
  $$('.ilsp',el).forEach(c=>c.setAttribute('opacity',(.35+.2*Math.abs(Math.sin(t*.8+(+c.dataset.i)))).toFixed(2)));
  $$('.hdonx',el).forEach(c=>c.setAttribute('transform',`rotate(${((+c.dataset.hz)*t)%360})`));
  $$('.sallan2x',el).forEach((c,i)=>c.setAttribute('transform',`translate(0 ${(Math.sin(t*.25+i*2)*4).toFixed(1)})`));
  $$('.buharx',el).forEach(c=>c.setAttribute('transform',`translate(0 ${(-((t*1.2)%26)).toFixed(1)})`));
  oHep(el,t);
}
SAHNE.ilsaat=(el,t)=>{ iHep(el,t); }; SAHNE.ilozet=(el,t)=>{ iHep(el,t); };
{ const _h=SAHNE.hacilis; SAHNE.hacilis=(el,t)=>{ _h(el,t); $$('.sallan2x',el).forEach((c,i)=>c.setAttribute('transform',`translate(0 ${(Math.sin(t*.25+i*2)*4).toFixed(1)})`)); $$('.buharx',el).forEach(c=>c.setAttribute('transform',`translate(0 ${(-((t*1.2)%26)).toFixed(1)})`)); }; }
['ilserin','ildamla','ilruzgar','ilyagmur','ilari','ilaksam'].forEach(k=>{ SAHNE[k]=(el,t)=>{ bslk(el,t); iHep(el,t); }; });
"""


# ================================================================ #35 Nadas mı, nohut mu?
def nohut(x, y, s=1.0, bakla=True):
    """Nohut bitkisi: çalımsı dallar, karşılıklı küçük yaprakçıklar, şişkin baklalar."""
    def dalc(a, L):
        yap = "".join(f'<ellipse cx="{sg*17}" cy="{-30-k*(L-40)/5:.0f}" rx="13" ry="7.5" fill="{"#5fa33a" if k%2 else "#4f9130"}" transform="rotate({sg*-32} {sg*17} {-30-k*(L-40)/5:.0f})"/>' for k in range(6) for sg in (-1, 1))
        bk = "".join(f'<g transform="translate({sg*24} {-L*o:.0f}) rotate({sg*28})"><path d="M0 -8 C22 -10 26 30 0 40 C-26 30 -22 -10 0 -8 Z" fill="#c5d86d" stroke="#7c9a2d" stroke-width="3"/><path d="M0 40 l{sg*4} 9" stroke="#7c9a2d" stroke-width="3"/></g>' for sg, o in ((1, .42), (-1, .68))) if bakla else ""
        return f'<g transform="rotate({a})"><path d="M0 0 V{-L}" stroke="#4c7f2b" stroke-width="7" stroke-linecap="round"/>{yap}<ellipse cy="{-L-8}" rx="8" ry="13" fill="#5fa33a"/>{bk}</g>'
    return f'<g transform="translate({x} {y}) scale({s})">{dalc(-34, 135)}{dalc(34, 135)}{dalc(-10, 165)}{dalc(14, 160)}</g>'


def tane(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-18 -10 C-14 -26 14 -28 20 -10 C26 8 12 22 -2 22 C-20 22 -24 6 -18 -10 Z" fill="#e8c98a" stroke="#a87f3a" stroke-width="3.5"/><path d="M-2 -20 Q4 0 -2 21" stroke="#a87f3a" stroke-width="3" fill="none"/><path d="M-12 -20 L-20 -29 L-6 -23 Z" fill="#a87f3a"/></g>'


def yatak(x, y, s=1.0):
    """Yatağa yatmış tarla: uyuyan toprak yüz + yorgan. (0,0) yatağın alt ortası, genişlik ~640."""
    baslik = '<path d="M-330 0 V-300 Q-330 -330 -300 -330 Q-270 -330 -270 -300 V0 Z" fill="#8d5a2b" stroke="#5d3816" stroke-width="7"/><path d="M322 0 V-190 Q322 -212 300 -212 Q278 -212 278 -190 V0 Z" fill="#8d5a2b" stroke="#5d3816" stroke-width="7"/>'
    g = baslik + '<rect x="-272" y="-92" width="552" height="50" rx="8" fill="#a1662f" stroke="#5d3816" stroke-width="7"/><rect x="-268" y="-140" width="546" height="58" rx="24" fill="#fff" stroke="#b0bec5" stroke-width="5"/>'
    g += '<ellipse cx="-180" cy="-168" rx="92" ry="44" fill="#fff" stroke="#b0bec5" stroke-width="5"/>'
    # toprak gövde
    g += '<path d="M-262 -140 Q-256 -262 -160 -268 Q-86 -270 -60 -222 Q80 -262 268 -190 V-138 Z" fill="#7a5233" stroke="#4f3520" stroke-width="7" stroke-linejoin="round"/>'
    g += "".join(f'<circle cx="{-236+k*31%190}" cy="{-160-(k*37)%74}" r="{4+k%3*2}" fill="#4f3520"/>' for k in range(9))
    g += "".join(f'<path d="M{-206+k*26} {-262+abs(k-2)*4} q-4 -20 {-8+k*4} -34" stroke="#d9b45a" stroke-width="8" fill="none" stroke-linecap="round"/>' for k in range(5))
    g += '<path d="M-206 -206 q15 13 30 0 M-146 -206 q15 13 30 0" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/><ellipse class="ndag" cx="-160" cy="-172" rx="13" ry="10" fill="#3b2413" stroke="#fff" stroke-width="4"/>'
    # yorgan (kırkyama)
    g += '<g class="ndyor"><path d="M-84 -250 Q100 -300 282 -214 V-96 H-64 Q-96 -170 -84 -250 Z" fill="#c62828" stroke="#7f1414" stroke-width="7" stroke-linejoin="round"/><path d="M-84 -250 Q-96 -170 -64 -96 H-30 Q-58 -172 -46 -258 Z" fill="#ffe0b2"/>'
    g += "".join(f'<path d="M{a} {b} l26 -26 l26 26 l-26 26 Z" fill="{c}"/>' for a, b, c in ((0, -196, ALTIN), (84, -196, "#fff3e0"), (168, -186, ALTIN), (42, -134, "#fff3e0"), (126, -134, ALTIN), (208, -134, "#fff3e0"))) + '</g>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def zzz(x, y, s=1.0, renk="#fff"):
    return "".join(f'<g class="ndz" data-x="{x+k*52*s:.0f}" data-y="{y-k*58*s:.0f}" data-i="{k}">{T(0, 0, "Z", round((52+k*22)*s), renk)}</g>' for k in range(3))


h.KONU["yatak"] = lambda: '<path d="M430 1190 L1090 1165 V1500 H430 Z" fill="#7a5233"/>' + yatak(775, 1200, .94) + zzz(700, 850, 1.0, KOYU)


def s_ndsu(p):
    A = p.get("_a", {})
    g = zemin_krem() + bulut(170, 510, .9) + bulut(910, 510, .9) + yagmur(90, 250, 570, 700, 7) + yagmur(830, 990, 570, 700, 7)
    g += pop(kutu(250, 455, 580, 130, "#fff", MAVI) + T(540, 512, "Nadas yılında 100 damla", 40) + T(540, 562, "yağmur düştü diyelim", 38, MAVI), A.get("yagan", 9999), 540, 520)
    g += pop(kutu(80, 620, 920, 440, "#dcecf6", MAVI) + bulut(330, 720, 1.0) + bulut(700, 716, 1.15) + yagmur(200, 880, 770, 890, 16) + toprak(84, 900, 912, 156, "#8a5e3a", 26) + "".join(f'<path d="M{96+k*89} 902 q44 -26 89 0" stroke="#5d3f26" stroke-width="11" fill="none"/>' for k in range(10)) + hap(540, 990, "Boş tarlaya yağan yağmur", KOYU, "#FFD54F", 44), 4, 540, 840)
    g += pop(kutu(70, 610, 940, 460, "#fff", "#90a4ae"), A.get("yagan", 9999) + 4, 540, 840)
    for i in range(100):
        r, c = i // 20, i % 20; x, y = 122 + c * 44, 682 + r * 81
        # sütun sütun doldur: ilk 11 dolu, 12-23 açık mavi
        n = c * 5 + r
        kal = "a" if n < 11 else ("b" if n < 23 else "g")
        g += f'<g class="nddam" data-n="{n}" data-t="{A.get("yagan",9999)+6}" data-t2="{A.get("ancak",9999)}" data-k="{kal}" opacity="0"><path transform="translate({x} {y}) scale(.7)" d="M0 -46 C18 -14 28 0 28 16 A28 28 0 0 1 -28 16 C-28 0 -18 -14 0 -46 Z" fill="#42a5f5" stroke="#1565c0" stroke-width="4"/></g>'
    g += pop(kutu(130, 1085, 820, 150, MAVI, ALTIN) + T(540, 1146, "Toprakta kalan:", 40, "#fff") + T(540, 1214, "yalnız 11 – 23 damla", 62, "#FFD54F"), A.get("yuzde", 9999), 540, 1160)
    g += U + ss.rozet(1, 3, MAVI) + dv.baslik("1. SU HESABI", MAVI)
    return g, (540, 860, 1.0, 1.02)


def s_ndbugday(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += pop(hap(540, 486, "🔬 Ankara'da kıraç tarla denemesi", MAVI, "#fff", 38), A.get("ankara", 9999), 540, 486)
    for cx, k, ad, kg, c in ((290, "n1", "NADAS", "167", KAHVE), (790, "n2", "NOHUT", "160", YESIL)):
        t = A.get(k, 9999)
        ust = toprak(cx - 195, 710, 390, 70, "#8a5e3a", 0) + ("".join(f'<path d="M{cx-190+j*64} 712 q32 -20 64 0" stroke="#5d3f26" stroke-width="9" fill="none"/>' for j in range(6)) if ad == "NADAS" else "".join(nohut(cx - 130 + j * 87, 714, .62) for j in range(4)))
        g += pop(kutu(cx - 220, 540, 440, 520, "#fff", c) + f'<text x="{cx}" y="596" text-anchor="middle" font-size="44" font-weight="900" fill="{c}">{ad}</text>' + ust
                 + f'<path d="M{cx} 792 V822" stroke="{KOYU}" stroke-width="16"/><path d="M{cx-26} 814 L{cx} 846 L{cx+26} 814 Z" fill="{KOYU}"/>' + T(cx, 890, "ardından buğday", 36, "#6d5c3c") + T(cx, 1000, "?", 110, "#d8c79c"), 4, cx, 800)
        g += pop(f'<rect x="{cx-190}" y="905" width="380" height="140" fill="#fff"/>' + T(cx, 978, kg + " kg", 84, KOYU) + T(cx, 1030, "dekara", 34, "#6d5c3c"), t, cx, 970)
    g += f'<circle cx="540" cy="800" r="46" fill="{ALTIN}" stroke="#fff" stroke-width="6"/>' + T(540, 811, "mi?", 30)
    g += pop(kutu(80, 1086, 920, 150, YESIL, ALTIN) + "".join(tane(150 + (k % 2) * 44, 1140 + (k // 2) * 46, .9) for k in range(4)) + T(600, 1146, "Üstüne nohut da cebe!", 46, "#fff"), A.get("ustune", 9999), 540, 1160)
    g += pop(T(600, 1210, "İki yılın kazancı nohutta yüksek", 38, "#FFD54F"), A.get("kazanc", 9999), 600, 1200)
    g += U + ss.rozet(2, 3, YESIL) + dv.baslik("2. BUĞDAY HESABI", YESIL)
    return g, (540, 860, 1.0, 1.02)


def s_nddestek(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += pop(hap(540, 492, "📜 2027 desteği · dekar başına", KOYU, "#FFD54F", 40), 4, 540, 492)
    tb = 1010
    g += f'<path d="M110 {tb} H970" stroke="{KOYU}" stroke-width="8" stroke-linecap="round"/>'
    for cx, k, ad, tl, hh, c in ((300, "nadas", "NADAS", "133 ₺", 36, KAHVE), (770, "nohut", "NOHUT", "1.326 ₺", 360, YESIL)):
        t = A.get(k, 9999)
        g += f'<rect class="ndbar" data-t="{t}" data-h="{hh}" data-y="{tb-4}" x="{cx-120}" y="{tb-4}" width="240" height="0" rx="14" fill="{c}"/>'
        g += pop(T(cx, tb + 58, ad, 48, c), 4, cx, tb + 40) + f'<g class="ilsol" data-t="{t}">{T(cx, tb - 60, "?", 150, "#d8c79c")}</g>'
        g += pop(T(cx, tb - hh - 34, tl, 76, c), t + 4, cx, tb - hh)
    g += pop(f'<g transform="rotate(-7 330 740)">{kutu(130, 640, 400, 150, KIRMIZI, "#fff", 40)}{T(330, 742, "10 KATI!", 78, "#fff")}</g>', A.get("on", 9999), 330, 740)
    g += pop(hap(540, 1150, "⚠️ İlçen destek listesinde olacak", KIRMIZI, "#fff", 44), A.get("ilcen", 9999), 540, 1150)
    g += U + ss.rozet(3, 3, "#b8860b") + dv.baslik("3. DESTEK HESABI", "#8a6100")
    return g, (540, 860, 1.0, 1.02)


ILCE15 = ["Acıpayam", "Baklan", "Bekilli", "Bozkurt", "Buldan", "Çal", "Çameli", "Çardak", "Çivril", "Güney", "Honaz", "Kale", "Pamukkale", "Serinhisar", "Tavas"]


def s_ndilce(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += pop(kutu(80, 455, 920, 120, YESIL, ALTIN) + T(540, 534, "19 ilçenin 15'i listede", 60, "#fff"), 4, 540, 515)
    t0 = A.get("onbesi", 9999)
    for i, ad in enumerate(ILCE15):
        cx, y = 220 + (i % 3) * 320, 650 + (i // 3) * 96
        g += pop(f'<rect x="{cx-148}" y="{y-38}" width="296" height="78" rx="22" fill="#fff" stroke="{YESIL}" stroke-width="5"/>' + f'<circle cx="{cx-116}" cy="{y+1}" r="20" fill="#e3dccb"/>' + T(cx + 24, y + 13, ad, 36), 10 + i * 3, cx, y) + pop(tik(cx - 116, y + 1, 20, True), t0 + i * 2, cx - 116, y)
    g += pop(hap(540, 1186, "📍 Seninkini ilçe tarıma sor", KOYU, "#FFD54F", 48), A.get("seninkini", 9999), 540, 1186)
    g += U + dv.baslik("DENİZLİ'DE NOHUT", "#8a6100", fs=56)
    return g, (540, 860, 1.0, 1.02)


def s_nddur(p):
    A = p.get("_a", {})
    g = zemin_krem()
    # sol: yağışı az, sığ toprak
    kaya = "".join(f'<ellipse cx="{120+k*58}" cy="{952+(k%2)*22}" rx="42" ry="24" fill="#9e9e9e" stroke="#616161" stroke-width="4"/>' for k in range(7))
    sol = '<rect x="85" y="560" width="410" height="300" fill="#fde9c4"/><circle cx="410" cy="640" r="46" fill="#ffb300"/>' + bulut(200, 650, .55, "#b0bec5") + "".join(damla(170 + k * 44, 730, .34) for k in range(2)) + toprak(85, 860, 410, 70, "#b98d5f", 0) + '<rect x="85" y="925" width="410" height="70" fill="#8d8d8d"/>' + kaya + "".join(f'<path d="M{110+k*64} 862 q30 -16 60 0" stroke="#7a5233" stroke-width="8" fill="none"/>' for k in range(6))
    g += pop('<defs><clipPath id="ndk1"><rect x="85" y="560" width="410" height="435"/></clipPath></defs>' + kutu(65, 460, 450, 700, "#fff", KAHVE) + T(290, 530, "Yağış az, toprak sığ", 40, KAHVE) + f'<g clip-path="url(#ndk1)">{sol}</g>', 4, 290, 790)
    g += pop(hap(290, 1062, "NADAS", KAHVE, "#fff", 50) + T(290, 1142, "🛡️ hâlâ sigortan", 38, KAHVE), A.get("nadas", 9999), 290, 1060)
    sag = '<rect x="585" y="560" width="410" height="300" fill="#d6ecf9"/>' + bulut(700, 640, .72, "#78909c") + bulut(890, 650, .6, "#90a4ae") + yagmur(630, 950, 680, 800, 10) + toprak(585, 860, 410, 135, "#7a5233", 0) + "".join(nohut(640 + j * 100, 866, .74) for j in range(4))
    g += pop('<defs><clipPath id="ndk2"><rect x="585" y="560" width="410" height="435"/></clipPath></defs>' + kutu(565, 460, 450, 700, "#fff", YESIL) + T(790, 530, "Yağışın yetiyor", 44, YESIL) + f'<g clip-path="url(#ndk2)">{sag}</g>', 8, 790, 790)
    g += "".join(f'<g class="ilsol" data-t="{A.get(k, 9999)}">{T(cx, 1130, "?", 120, "#d8c79c")}</g>' for cx, k in ((290, "nadas"), (790, "ek")))
    g += pop(hap(790, 1062, "NOHUT", YESIL, "#fff", 50) + T(790, 1142, "✅ ekebilirsin", 38, YESIL), A.get("ek", 9999), 790, 1060)
    g += pop(hap(540, 1222, "☀️ Kurak yılda buğdayı nadas kurtarır", KOYU, "#FFD54F", 40), A.get("kurak", 9999), 540, 1222)
    g += U + dv.baslik("KİME NADAS, KİME NOHUT?", YESIL, fs=50)
    return g, (540, 860, 1.0, 1.02)


def s_ndek(p):
    A = p.get("_a", {})
    g = zemin_krem()
    c = '<g transform="translate(170 720) scale(.86)">' + cuval(0, 0, 1.0, "NOHUT").replace("50 kg", "").replace('font-size="30"', 'font-size="28"') + '</g>'
    g += pop(kutu(60, 455, 960, 300, "#fff", YESIL) + c + "".join(tane(270 + k * 34, 716 - (k % 2) * 14, .8) for k in range(3)) + T(660, 560, "Antraknoza", 58, YESIL) + T(660, 632, "dayanıklı çeşit", 58, YESIL) + T(660, 700, "yanıklık hastalığı", 36, "#6d5c3c"), 4, 540, 600)
    g += pop(hap(540, 820, "🌱 Toprak tavda → geciktirme", KOYU, "#FFD54F", 46), A.get("tav", 9999), 540, 820)
    t = A.get("deneme", 9999); tb = 1160
    g += pop(kutu(60, 885, 960, 350, "#dcecf6", YESIL) + '<circle cx="890" cy="975" r="52" fill="#ffb300"/>' + toprak(64, 1130, 952, 101, "#7a5233", 26) + "".join(nohut(150 + k * 130, 1138, .92) for k in range(7)), 8, 540, 1060)
    g += pop(kutu(60, 885, 960, 350, "#fff", "#b8860b") + T(800, 960, "Denemede", 44, "#8a6100") + T(800, 1016, "erken ekilen", 44) + T(800, 1072, "ÇOK vermiş", 48, YESIL), t, 540, 1060)
    for cx, k, ad, hh, cc in ((210, "mart", "Mart başı", 190, YESIL), (460, "nisan", "Nisan", 105, "#b0a48a")):
        g += f'<rect class="ndbar" data-t="{A.get(k,9999)}" data-h="{hh}" data-y="{tb}" x="{cx-80}" y="{tb}" width="160" height="0" rx="12" fill="{cc}"/>' + pop(T(cx, tb + 48, ad, 40), A.get(k, 9999), cx, tb + 30)
    g += U + dv.baslik("EKECEKSEN", YESIL)
    return g, (540, 860, 1.0, 1.02)


def kapak_bos(p):
    g = _kz("ko35", "#2b1a04", "#7d4d0c", "#c98f2c") + '<path d="M0 1330 Q500 1290 1080 1330 V1920 H0 Z" fill="#5a3714"/>' + "".join(f'<path d="M0 {1390+k*70} Q500 {1350+k*70} 1080 {1390+k*70}" stroke="#432709" stroke-width="14" fill="none"/>' for k in range(8))
    return g + yatak(400, 1375, 1.12) + zzz(330, 940, 1.35, "#fff") + dv.kisi(850, 2000, .97, "kasketli", "bel", "endise", "kisi-dayi")


dv.KAPAK_GORSEL["bos"] = kapak_bos
S35 = {"ndsu": s_ndsu, "ndbugday": s_ndbugday, "nddestek": s_nddestek, "ndilce": s_ndilce, "nddur": s_nddur, "ndek": s_ndek}
dv.SAHNELER.update(S35)
dv.ANIM_EK.update({
    "ndsu": A_(yagan="yağan", ancak="ancak", yuzde="yüzde"),
    "ndbugday": A_(ankara="ankara", n1="nadastan", n2="nohuttan", ustune="üstüne", kazanc="kazancı"),
    "nddestek": A_(yil="2027", nadas="nadasa", nohut="nohuda", on="tam", ilcen="ilçen"),
    "ndilce": A_(onbesi="beşi", seninkini="seninkini"),
    "nddur": A_(yagisi="yağışı", nadas="nadas", kurak="kurak", yetiyorsa="yetiyorsa", ek="nohut"),
    "ndek": A_(antraknoz="antraknoza", tav="toprak", deneme="denemede", mart="mart", nisan="nisanda"),
})
dv.JS_EK += r"""
function nHep(el,t){
  $$('.nddam',el).forEach(c=>{ const n=+c.dataset.n,a=ease((t-(+c.dataset.t)-n*.12)/6),b=ease((t-(+c.dataset.t2)-n*.1)/8),k=c.dataset.k; let o=a; const pth=c.firstElementChild;
    if(k==='g'){ o=a*(1-.86*b); if(b>.5){pth.setAttribute('fill','#b0bec5');pth.setAttribute('stroke','#90a4ae');} else {pth.setAttribute('fill','#42a5f5');pth.setAttribute('stroke','#1565c0');} }
    if(k==='b') o=a*(1-.35*b);
    c.setAttribute('opacity',Math.max(0,o).toFixed(2)); });
  $$('.ndbar',el).forEach(c=>{ const q=ease((t-(+c.dataset.t))/16),hh=+c.dataset.h*q; c.setAttribute('height',hh.toFixed(1)); c.setAttribute('y',(+c.dataset.y-hh).toFixed(1)); });
  $$('.ndz',el).forEach(c=>{ const i=+c.dataset.i,q=.5+.5*Math.sin(t*.14-i*.9); c.setAttribute('transform',`translate(${(+c.dataset.x+q*8).toFixed(1)} ${(+c.dataset.y-q*16).toFixed(1)})`); c.setAttribute('opacity',(.55+.45*q).toFixed(2)); });
  $$('.ndyor',el).forEach(c=>c.setAttribute('transform',`translate(0 ${(Math.sin(t*.11)*4-2).toFixed(1)})`));
  iHep(el,t);
}
{ const _h=SAHNE.hacilis; SAHNE.hacilis=(el,t)=>{ _h(el,t); $$('.ndz',el).forEach(c=>{ const i=+c.dataset.i,q=.5+.5*Math.sin(t*.14-i*.9); c.setAttribute('transform',`translate(${(+c.dataset.x+q*8).toFixed(1)} ${(+c.dataset.y-q*16).toFixed(1)})`); }); $$('.ndyor',el).forEach(c=>c.setAttribute('transform',`translate(0 ${(Math.sin(t*.11)*4-2).toFixed(1)})`)); }; }
['ndsu','ndbugday','nddestek','ndilce','nddur','ndek'].forEach(k=>{ SAHNE[k]=(el,t)=>{ bslk(el,t); nHep(el,t); }; });
"""


# ================================================================ #36 Attığın gübre havaya mı uçuyor?
def ure(x, y, w, hh, n, tohum=4, r=8):
    rnd = random.Random(tohum)
    return "".join(f'<circle cx="{x+rnd.random()*w:.0f}" cy="{y+rnd.random()*hh:.0f}" r="{r*rnd.uniform(.8,1.2):.1f}" fill="#fff" stroke="#90a4ae" stroke-width="2.5"/>' for _ in range(n))


def gaz(x1, x2, y, n=7, h_=230, renk="#fff"):
    return "".join(f'<path class="gbgaz" data-x="{x1+(x2-x1)*k/(max(1,n-1)):.0f}" data-y="{y}" data-h="{h_}" data-i="{k}" d="M0 0 q-22 -24 0 -48 t0 -48" stroke="{renk}" stroke-width="13" fill="none" stroke-linecap="round" opacity="0"/>' for k in range(n))


def bas(x, y, s=1.0, n=5):
    """Kardeşlenen kışlık buğday (kısa yeşil öbek)."""
    return f'<g transform="translate({x} {y}) scale({s})">' + "".join(f'<path d="M0 0 Q{a*.5:.0f} -42 {a} {-78+abs(a)*.5:.0f}" stroke="{c}" stroke-width="8" fill="none" stroke-linecap="round"/>' for a, c in ((-46, "#558b2f"), (-24, "#7cb342"), (2, "#689f38"), (26, "#7cb342"), (48, "#558b2f"))) + '</g>'


def konu_ure():
    g = '<circle cx="960" cy="690" r="76" fill="#ffb300"/><circle cx="960" cy="690" r="108" fill="#ffb300" opacity=".25"/><path d="M430 1160 L1090 1140 V1500 H430 Z" fill="#7a5233"/>'
    g += "".join(bas(500 + (k % 6) * 108 + (k // 6) * 40, 1190 + (k // 6) * 92, .95) for k in range(12)) + ure(450, 1165, 620, 150, 60, 4, 7)
    return g + '<g transform="translate(880 1176) scale(.95)">' + cuval(0, 0, 1.0, "ÜRE") + '</g>'


h.KONU["ure"] = konu_ure


def s_gbuc(p):
    A = p.get("_a", {}); Y = 900
    g = '<rect width="1080" height="1920" fill="#8ec5e8"/><circle cx="900" cy="560" r="78" fill="#ffb300"/><circle cx="900" cy="560" r="112" fill="#ffb300" opacity=".25"/>' + toprak(0, Y, 1080, 1020, "#7a5233", 0)
    g += "".join(bas(70 + k * 135, Y + 8, 1.05) for k in range(8)) + ure(20, Y - 8, 1040, 26, 70, 4, 11)
    g += f'<g class="hgor" data-t="{A.get("gaza", 9999)}" opacity="0">{gaz(120, 960, Y - 30, 9, 330)}</g>'
    g += pop(hap(540, 1010, "⚪ Üre toprağın ÜSTÜNDE kalırsa", KOYU, "#FFD54F", 46), A.get("ustunde", 9999), 540, 1010)
    g += pop(hap(440, 560, "💨 bir kısmı gaza döner, uçar", KIRMIZI, "#fff", 40), A.get("gaza", 9999), 440, 560)
    g += U + dv.baslik("GÜBRE NASIL UÇAR?", KIRMIZI, fs=54)
    return g, (540, 860, 1.0, 1.02)


def s_gbtakvim(p):
    A = p.get("_a", {}); x0, w = 90, 900
    g = zemin_krem() + pop(hap(540, 486, "📜 Resmî Gazete 12.10.2025 · tablo", KOYU, "#FFD54F", 38), A.get("resmi", 9999), 540, 486)
    # Aralık | Ocak | Şubat şeridi, 1 gün = 10 px
    ay = "".join(f'<rect x="{x0+a*10}" y="640" width="{d*10}" height="120" fill="{c}" stroke="{KOYU}" stroke-width="6"/>' + T(x0 + a * 10 + d * 5, 618, ad, 44) for a, d, ad, c in ((0, 31, "ARALIK", "#fff"), (31, 31, "OCAK", "#fff"), (62, 28, "ŞUBAT", "#fff")))
    g += pop(kutu(60, 536, 960, 350, "#fffdf5", YESIL) + ay, 4, 540, 700)
    g += f'<g class="hgor" data-t="{A.get("bir", 9999)}" opacity="0"><rect x="{x0+3}" y="643" width="{46*10-3}" height="114" fill="{KIRMIZI}" opacity=".88"/>' + T(x0 + 230, 716, "UYGUN DEĞİL", 46, "#fff") + '</g>'
    g += pop(T(x0 + 40, 816, "1 Aralık", 36, KIRMIZI, "start") + f'<path d="M{x0+460} 764 V786" stroke="{KIRMIZI}" stroke-width="8"/>' + T(x0 + 460, 820, "15 Ocak", 38, KIRMIZI), A.get("onbes", 9999), 540, 810)
    g += pop(T(x0 + 680, 716, "...", 60, "#90a4ae") + T(540, 868, "Kışlık ekinde kimyasal gübre", 32, "#6d5c3c"), A.get("bir", 9999), 540, 840)
    g += pop(kutu(60, 910, 960, 180, MAVI, ALTIN) + T(540, 966, "Nitrata hassas bölgede kural daha sıkı", 42, "#fff"), A.get("nitrata", 9999), 540, 990)
    g += pop(T(540, 1046, "Denizli'den 100'ü aşkın mahalle listede", 42, "#FFD54F"), A.get("denizli", 9999), 540, 1036)
    g += pop(hap(540, 1176, "📍 Seninkini ilçe tarıma sor", KOYU, "#FFD54F", 48), A.get("seninkini", 9999), 540, 1176)
    g += U + ss.rozet(1, 4, YESIL) + dv.baslik("1. TAKVİM", YESIL)
    return g, (540, 860, 1.0, 1.02)


def s_gbyagmur(p):
    A = p.get("_a", {})
    g = zemin_krem() + pop(hap(560, 486, "🔬 Adana İl Tarım Müdürlüğü", MAVI, "#fff", 38), A.get("adana", 9999), 560, 486)
    sol = '<rect x="85" y="610" width="410" height="220" fill="#cfdde7"/>' + bulut(200, 670, .8) + bulut(390, 665, .75) + yagmur(110, 470, 700, 810, 14) + toprak(85, 830, 410, 110, "#6d4a2c", 0) + "".join(bas(130 + k * 82, 838, .7) for k in range(5)) + "".join(f'<circle cx="{130+k*41}" cy="{872+(k%3)*22}" r="7" fill="#fff" opacity=".9"/>' for k in range(9))
    sag = '<rect x="585" y="610" width="410" height="220" fill="#ffe3b0"/><circle cx="900" cy="680" r="46" fill="#ff8f00"/>' + toprak(585, 830, 410, 110, "#a9794c", 0) + "".join(bas(630 + k * 82, 838, .7) for k in range(5)) + ure(595, 822, 390, 14, 26, 8, 8) + gaz(620, 960, 810, 5, 170, "#90a4ae")
    g += pop('<defs><clipPath id="gby1"><rect x="85" y="610" width="410" height="330"/></clipPath></defs>' + kutu(65, 535, 450, 560, "#fff", YESIL) + T(290, 592, "1–2 günde yağarsa", 42, YESIL) + f'<g clip-path="url(#gby1)">{sol}</g>', 4, 290, 800)
    g += pop('<defs><clipPath id="gby2"><rect x="585" y="610" width="410" height="330"/></clipPath></defs>' + kutu(565, 535, 450, 560, "#fff", KIRMIZI) + T(790, 592, "Yağmaz, ısınırsa", 42, KIRMIZI) + f'<g clip-path="url(#gby2)">{sag}</g>', 8, 790, 800)
    g += pop(T(290, 1020, "%96", 92, YESIL) + T(290, 1072, "bitkiye gider", 38, KOYU), A.get("alti", 9999), 290, 1010)
    g += pop(T(790, 1012, "Büyük kısmı", 52, KIRMIZI) + T(790, 1072, "uçup gider 💨", 46, KIRMIZI), A.get("buyuk", 9999), 790, 1030)
    g += pop(hap(540, 1180, "🌧️ Yağmurdan hemen önce at", KOYU, "#FFD54F", 48), A.get("yagarsa", 9999) + 10, 540, 1180)
    g += U + ss.rozet(2, 4, MAVI) + dv.baslik("2. YAĞMUR", MAVI)
    return g, (540, 860, 1.0, 1.02)


def s_gbmm(p):
    A = p.get("_a", {}); Y = 850
    g = '<rect width="1080" height="1920" fill="#cddbe5"/>' + bulut(230, 540, 1.1) + bulut(560, 525, 1.3, "#607d8b") + yagmur(60, 690, 600, Y - 10, 18) + toprak(0, Y, 1080, 1070, "#7a5233", 0) + "".join(bas(70 + k * 125, Y + 8, 1.0) for k in range(6))
    g += f'<path d="M0 {Y+240} H720" stroke="#5a3a21" stroke-width="5" stroke-dasharray="22 16"/>'
    rnd = random.Random(5)
    g += "".join(f'<circle class="gbin" data-t="{A.get("alti", 9999)}" data-x="{40+k*28}" data-y1="{Y+rnd.randint(-6,10)}" data-y2="{Y+rnd.randint(70,215)}" data-i="{k}" r="10" fill="#fff" stroke="#90a4ae" stroke-width="2.5"/>' for k in range(24))
    # yağış ölçer
    X, T0, H = 780, 560, 560; mm = H / 14
    g += f'<path d="M{X-34} {T0-40} H{X+194} L{X+160} {T0} V{T0+H} Q{X+160} {T0+H+26} {X+134} {T0+H+26} H{X+26} Q{X} {T0+H+26} {X} {T0+H} V{T0} Z" fill="#fff" fill-opacity=".92" stroke="{KOYU}" stroke-width="9" stroke-linejoin="round"/>'
    g += f'<rect class="osu" data-t="{A.get("alti", 9999)}" data-h1="{1.2*mm:.0f}" data-h2="{8*mm:.0f}" data-y="{T0+H+18}" x="{X+7}" y="{T0+H-10}" width="146" height="40" fill="#42a5f5"/>'
    g += "".join(f'<path d="M{X+160} {T0+H-m*mm:.0f} h-{44 if m%2==0 else 24}" stroke="{KOYU}" stroke-width="6"/>' + (T(X + 100, T0 + H - m * mm + 12, m, 34, KOYU, "end") if m % 2 == 0 and m else "") for m in range(0, 14))
    g += pop(f'<rect x="{X-14}" y="{T0+H-10*mm:.0f}" width="188" height="{4*mm:.0f}" rx="12" fill="{YESIL}" fill-opacity=".22" stroke="{YESIL}" stroke-width="9"/>' + hap(X - 135, T0 + H - 8 * mm, "6–10 mm", YESIL, "#fff", 46), A.get("alti", 9999) + 10, X + 80, T0 + H - 8 * mm)
    g += pop(hap(345, 700, "❌ Çiseleme yetmez", KIRMIZI, "#fff", 48), A.get("cis", 9999), 345, 700)
    g += pop(hap(350, 1175, "⬇️ Üre toprağa iner", KOYU, "#FFD54F", 48), A.get("indirmek", 9999), 350, 1175)
    g += U + ss.rozet(2, 4, MAVI) + dv.baslik("KAÇ MİLİMETRE YAĞMALI?", MAVI, fs=50)
    return g, (540, 860, 1.0, 1.02)


def termo(x, y, der, renk, t):
    """Dikey termometre; 0-30 °C, 1° = 11 px."""
    H = 330
    return (f'<rect x="{x-32}" y="{y-H-24}" width="64" height="{H+40}" rx="32" fill="#fff" stroke="{KOYU}" stroke-width="7"/><circle cx="{x}" cy="{y+34}" r="52" fill="{renk}" stroke="{KOYU}" stroke-width="7"/>'
            f'<rect class="osu" data-t="{t}" data-h1="20" data-h2="{der*11}" data-y="{y+4}" x="{x-15}" y="{y-20}" width="30" height="24" fill="{renk}"/>' + "".join(f'<path d="M{x+36} {y-k*55} h{26 if k%2==0 else 16}" stroke="{KOYU}" stroke-width="5"/>' for k in range(7)))


def s_gbsicak(p):
    A = p.get("_a", {})
    g = zemin_krem() + pop(hap(560, 486, "🔬 Kanada'da ölçmüşler · 5 günde kayıp", MAVI, "#fff", 34), A.get("kanada", 9999), 560, 486)
    for cx, der, k, c, yz, kk in ((290, 15, "s15", MAVI, "%7'nin altı", "yedi"), (790, 25, "s25", KIRMIZI, "%40'ı bulur", "kirk")):
        g += pop(kutu(cx - 225, 540, 450, 560, "#fff", c) + termo(cx - 120, 930, der, c, A.get(k, 9999)), 4, cx, 820)
        g += pop(T(cx + 75, 650, f"{der} °C", 72, c), 8, cx + 75, 630)
        nk = 1 if der == 15 else 6
        g += pop(gaz(cx + 10, cx + 150, 860, nk if nk > 1 else 2, 150 if der == 25 else 70, "#90a4ae") + ure(cx - 10, 880, 180, 22, 16, 3, 9), A.get(kk, 9999) - 8, cx + 75, 840)
        g += pop(T(cx, 1070, yz, 54, c), A.get(kk, 9999), cx, 1050)
    g += pop(hap(540, 1180, "⚪ Toprağın kireçliyse daha da artar", KOYU, "#FFD54F", 44), A.get("kirec", 9999), 540, 1180)
    g += U + ss.rozet(3, 4, "#e65100") + dv.baslik("3. SICAKLIK", "#e65100")
    return g, (540, 860, 1.0, 1.02)


def s_gbdon(p):
    A = p.get("_a", {})
    g = zemin_krem()
    buz = "".join(f'<path d="M{k*46} 0 l16 30 l-12 26 l18 24" stroke="#4fc3f7" stroke-width="6" fill="none"/>' for k in range(6))
    for cx, k, ad, ic in ((210, "donmus", "DONMUŞ", toprak(70, 700, 280, 130, "#8d8178", 0) + f'<g transform="translate(90 704)">{buz}</g><path d="M70 700 H350" stroke="#b3e5fc" stroke-width="16"/>'),
                          (540, "karli", "KARLI", toprak(400, 720, 280, 110, "#7a5233", 0) + '<path d="M400 726 Q440 640 500 668 Q560 626 610 664 Q660 650 680 726 Z" fill="#fff" stroke="#b0bec5" stroke-width="5"/>' + "".join(f'<circle cx="{420+j*37}" cy="{560+(j*53)%90}" r="7" fill="#fff" stroke="#90a4ae" stroke-width="2.5"/>' for j in range(7))),
                          (870, "su", "SU BASMIŞ", toprak(730, 740, 280, 90, "#5d3f26", 0) + '<rect x="730" y="690" width="280" height="60" fill="#64b5f6"/><path d="M740 706 q24 -14 48 0 t48 0 t48 0 t48 0 t48 0" stroke="#e3f2fd" stroke-width="7" fill="none"/>')):
        g += pop(kutu(cx - 155, 470, 310, 450, "#fff", KIRMIZI) + f'<rect x="{cx-140}" y="530" width="280" height="300" fill="#dcecf6"/>' + ic + T(cx, 890, ad, 42 if ad != "SU BASMIŞ" else 38, KIRMIZI), 4, cx, 700)
        g += pop(tik(cx, 610, 62, False), A.get(k, 9999), cx, 610)
    # yamaç + dere
    dere = '<rect x="75" y="955" width="930" height="280" rx="26" fill="#dcecf6"/><path d="M75 1000 L700 1150 H1005 V1209 Q1005 1235 979 1235 H101 Q75 1235 75 1209 Z" fill="#7a5233"/><path d="M75 1000 L700 1150" stroke="#b3e5fc" stroke-width="14"/><path d="M700 1146 H1005 V1209 Q1005 1235 979 1235 H760 Q700 1235 700 1146 Z" fill="#42a5f5"/><path d="M716 1170 q24 -14 48 0 t48 0 t48 0 t48 0 t48 0" stroke="#e3f2fd" stroke-width="7" fill="none"/>'
    dere += "".join(f'<circle class="gbdere" data-i="{k}" r="10" fill="#fff" stroke="#78909c" stroke-width="3"/>' for k in range(12)) + T(852, 1108, "DERE", 48, MAVI) + T(560, 1024, "gübre akıp gider", 42, KIRMIZI)
    g += pop(dere, A.get("sular", 9999), 540, 1095)
    g += f'<g class="ilsol" data-t="{A.get("sular", 9999)}">' + pop(hap(540, 1050, "❌ Bu toprağa gübre ATMA", KIRMIZI, "#fff", 52), A.get("atma", 9999), 540, 1050) + '</g>'
    g += U + ss.rozet(4, 4, KIRMIZI) + dv.baslik("4. DONMUŞ TOPRAK", KIRMIZI, fs=56)
    return g, (540, 860, 1.0, 1.02)


def s_gbozet(p):
    A = p.get("_a", {})
    g = zemin_krem()
    for i, (e, ad, k) in enumerate((("📅", "15 Ocak geçsin", "onbes"), ("🌡️", "Hava serin olsun", "serin"), ("🌱", "Toprak donsuz olsun", "donsuz"), ("🌧️", "Yağmur kapıda olsun", "yagmur"), ("🧪", "Miktar: toprak analizi", "miktar"))):
        y = 460 + i * 152
        g += pop(kutu(90, y, 900, 128, "#fff", "#b8860b" if k == "miktar" else YESIL, 40) + T(175, y + 88, e, 68) + T(255, y + 82, ad, 52, KOYU, "start"), 4 + i * 4, 540, y + 64)
        g += pop(tik(925, y + 64, 38, True), A.get(k, 9999), 925, y + 64)
    g += U + dv.baslik("ÖZETİ ŞU DAYI", YESIL)
    return g, (540, 860, 1.0, 1.02)


def kapak_ucan(p):
    g = _kz("ko36", "#03240f", "#0f5a2c", "#3f9a57") + bulut(170, 800, .8, "#e8f5e9") + bulut(930, 860, .6, "#e8f5e9")
    g += toprak(-10, 1440, 1100, 500, "#4a2a18", 0) + "".join(bas(60 + k * 118, 1452, 1.15) for k in range(9))
    kanat = lambda sg: f'<g transform="translate({sg*78} -170) scale({sg} 1)"><path d="M0 0 C60 -120 190 -150 250 -110 C230 -80 220 -70 196 -58 C214 -40 196 -16 160 -10 C170 12 130 34 92 26 C70 50 20 46 0 34 Z" fill="#fff" stroke="#90a4ae" stroke-width="7" stroke-linejoin="round"/><path d="M40 -20 Q120 -70 190 -62 M40 6 Q100 -20 156 -12" stroke="#b0bec5" stroke-width="6" fill="none"/></g>'
    g += f'<g transform="translate(400 1200) rotate(-9) scale(1.18)">{kanat(-1)}{kanat(1)}{cuval(0, 0, 1.0, "ÜRE")}</g>'
    rnd = random.Random(9)
    g += "".join(f'<circle cx="{430+rnd.uniform(-1,1)*(40+k*4):.0f}" cy="{1225+k*7}" r="{rnd.uniform(8,13):.0f}" fill="#fff" stroke="#90a4ae" stroke-width="2.5"/>' for k in range(30))
    return g + dv.kisi(850, 2000, .97, "kasketli", "bel", "endise", "kisi-dayi")


dv.KAPAK_GORSEL["ucan"] = kapak_ucan
S36 = {"gbuc": s_gbuc, "gbtakvim": s_gbtakvim, "gbyagmur": s_gbyagmur, "gbmm": s_gbmm, "gbsicak": s_gbsicak, "gbdon": s_gbdon, "gbozet": s_gbozet}
dv.SAHNELER.update(S36)
dv.ANIM_EK.update({
    "gbuc": A_(ustunde="toprağın", gaza="gaza"),
    "gbtakvim": A_(resmi="resmî", bir="bir", onbes="beş", nitrata="nitrata", denizli="denizli", seninkini="seninkini"),
    "gbyagmur": A_(adana="adana", yagarsa="yağarsa", alti="doksan", buyuk="büyük"),
    "gbmm": A_(cis="çiseleme", indirmek="üreyi", alti="altı"),
    "gbsicak": A_(kanada="kanada", s15="on", yedi="yedinin", s25="yirmi", kirk="kırkı", kirec="toprağın"),
    "gbdon": A_(donmus="donmuş", karli="karlı", su="su", atma="atma", sular="sular"),
    "gbozet": A_(onbes="on", serin="serin", donsuz="donsuz", yagmur="yağmur", miktar="miktarını"),
})
dv.JS_EK += r"""
function gHep(el,t){
  $$('.gbgaz',el).forEach(c=>{ const i=+c.dataset.i,q=((t+i*11)%46)/46; c.setAttribute('transform',`translate(${(+c.dataset.x+Math.sin(t*.15+i)*14).toFixed(1)} ${(+c.dataset.y-q*(+c.dataset.h)).toFixed(1)})`); c.setAttribute('opacity',(Math.sin(q*Math.PI)*.9).toFixed(2)); });
  $$('.gbin',el).forEach(c=>{ const q=ease((t-(+c.dataset.t)-(+c.dataset.i%6)*2)/30); c.setAttribute('cx',c.dataset.x); c.setAttribute('cy',(+c.dataset.y1+(+c.dataset.y2-(+c.dataset.y1))*q).toFixed(1)); });
  $$('.gbdere',el).forEach(c=>{ const i=+c.dataset.i,q=((t+i*6)%72)/72,x=90+q*760; c.setAttribute('cx',x.toFixed(1)); c.setAttribute('cy',(x<700?1000+(x-75)*.24-4:1150+Math.min(40,(x-700)*.35)).toFixed(1)); c.setAttribute('opacity',(q>.88?(1-q)/.12:1).toFixed(2)); });
  iHep(el,t);
}
['gbuc','gbtakvim','gbyagmur','gbmm','gbsicak','gbdon','gbozet'].forEach(k=>{ SAHNE[k]=(el,t)=>{ bslk(el,t); gHep(el,t); }; });
"""


# ================================================================ #37 Yağmur defteri
def olcer(x, y, s=1.0, dolu=.25, direk=170):
    """Kazığa takılı yağış ölçer; (x,y) toprak yüzeyi."""
    H = 190; top = -direk - H
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-12" y="{-direk-60}" width="24" height="{direk+90}" fill="#8d5a2b" stroke="#5d3816" stroke-width="5"/>'
            f'<path d="M-66 {top-20} H66 L40 {top+24} V{top+H} Q40 {top+H+18} 22 {top+H+18} H-22 Q-40 {top+H+18} -40 {top+H} V{top+24} Z" fill="#fff" fill-opacity=".95" stroke="{KOYU}" stroke-width="7" stroke-linejoin="round"/>'
            f'<rect x="-34" y="{top+H+12-H*dolu:.0f}" width="68" height="{H*dolu:.0f}" fill="#42a5f5"/>' + "".join(f'<path d="M40 {top+H-k*26} h-{26 if k%2==0 else 15}" stroke="{KOYU}" stroke-width="4"/>' for k in range(7)) + '</g>')


def defter(x, y, s=1.0, satir=None, a=0):
    """Açık yağmur defteri. satir: [[gün, mm], ...]"""
    satir = satir or [["Pzt", "0"], ["Sal", "2"], ["Çar", "0"], ["Per", "4"]]
    g = '<path d="M-190 -140 Q-100 -166 0 -140 Q100 -166 190 -140 V140 Q100 114 0 140 Q-100 114 -190 140 Z" fill="#fffdf2" stroke="#6d4322" stroke-width="9" stroke-linejoin="round"/><path d="M0 -140 V140" stroke="#c9b98f" stroke-width="6"/>'
    g += "".join(f'<path d="M{sx} {-84+k*50} h158" stroke="#b3cbe0" stroke-width="3"/>' for sx in (-176, 18) for k in range(5))
    g += T(-97, -98, "YAĞMUR", 32, KIRMIZI) + T(97, -98, "mm", 34, MAVI)
    g += "".join(T(-97, -42 + k * 50, d, 34, KOYU) + T(97, -42 + k * 50, m, 38, MAVI) for k, (d, m) in enumerate(satir))
    return f'<g transform="translate({x} {y}) rotate({a}) scale({s})">{g}</g>'


def s_dfsohbet(p):
    """İkili sohbet: p["konusan"] balonu alır. dayi/usta ifadesi ve pozu ayrı; p["defter"]: dayının elinde defter; p["yagmur"]: ıslak tarla."""
    k = p.get("konusan", "dayi"); A = p.get("_a", {})
    g = arka.manzara()
    if p.get("yagmur"):
        g += "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.2:.0f}" fill="#90caf9" stroke="#64b5f6" stroke-width="4" opacity=".9"/>' for x, y, r in ((560, 1240, 90), (150, 1330, 110), (930, 1470, 120), (560, 1600, 130)))
    g += dv.kisi(820, 1420, .8, "genc", p.get("ustapoz", "bel"), p.get("usta", "mutlu"), "kisi-usta") + dv.kisi(300, 1700, 1.1, "kasketli", p.get("poz", "bel"), p.get("ifade", "mutlu"), "kisi-dayi")
    if p.get("defter"): g += defter(330, 1130, .78, p.get("satir"), -6)
    g += U
    if p.get("kanca"): g += pop(hap(540, 196, p["kanca"], KIRMIZI, "#fff", 34), 6, 540, 196)
    kx, ky = (280, 600) if k == "dayi" else (800, 690)
    return g + '<g class="balon" data-x="540" data-y="380">' + dayi.balon(60, 236, 960, 274, p["balon"], kx, ky, p.get("bfs", 60)) + '</g>', (540, 1100, 1.1, 1.0)


def s_dfolcer(p):
    A = p.get("_a", {}); Y = 960
    g = '<rect width="1080" height="1920" fill="#bfe0f2"/>' + arka._bulut(330, 560, .7) + '<path d="M0 880 Q400 830 1080 880 V1000 H0 Z" fill="#7cb342"/>' + toprak(0, Y, 1080, 960, "#7a5233", 0) + "".join(bas(40 + k * 118, Y + 6, .95) for k in range(10))
    g += pop(olcer(230, Y + 20, 1.35, .24), A.get("yagis", 9999), 230, 760)
    g += pop(hap(212, 1050, "🌧️ Yağış ölçer", KOYU, "#FFD54F", 38), A.get("yagis", 9999) + 4, 212, 1050)
    g += pop(defter(715, 730, 1.35), A.get("defter", 4), 715, 730)
    g += pop(kutu(425, 975, 595, 150, "#fff", YESIL) + saatkadran(510, 1050, 56, 7, "#fff8e1") + T(785, 1066, "Her sabah 07:00", 50, YESIL), A.get("yedide", 9999), 720, 1050)
    g += pop(hap(540, 1206, "📡 Meteoroloji de o saatte ölçer", MAVI, "#fff", 44), A.get("meteor", 9999), 540, 1206)
    g += U + dv.baslik("YAĞMUR DEFTERİ", MAVI)
    return g, (540, 860, 1.0, 1.02)


def tank(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-86" y="-190" width="172" height="176" rx="14" fill="#e3f2fd" stroke="#546e7a" stroke-width="7"/><rect x="-79" y="-176" width="158" height="158" rx="8" fill="#42a5f5"/>'
            + "".join(f'<path d="M{-52+k*35} -190 V-14" stroke="#546e7a" stroke-width="5" opacity=".7"/>' for k in range(4)) + '<path d="M-86 -102 H86" stroke="#546e7a" stroke-width="5" opacity=".7"/><rect x="-96" y="-16" width="192" height="18" rx="4" fill="#8d5a2b"/><rect x="-24" y="-208" width="48" height="20" rx="6" fill="#37474f"/>' + T(0, -84, "1 TON", 44, "#fff") + '</g>')


def s_dfton(p):
    A = p.get("_a", {})
    g = zemin_krem()
    tarla = '<path d="M250 500 H830 L1000 760 H80 Z" fill="#7a5233" stroke="#4f3520" stroke-width="7" stroke-linejoin="round"/>' + "".join(f'<path d="M{250+k*64} 504 L{80+k*102} 756" stroke="#5d3f26" stroke-width="6"/>' for k in range(1, 9)) + '<path d="M80 760 H1000 V800 H80 Z" fill="#5d3f26"/>'
    g += pop(tarla, 4, 540, 650)
    g += pop('<path d="M250 484 H830 L1000 744 H80 Z" fill="#42a5f5" fill-opacity=".45" stroke="#1565c0" stroke-width="7" stroke-linejoin="round"/>' + hap(540, 566, "1 mm yağmur", MAVI, "#fff", 54), A.get("mm", 9999), 540, 600) + pop(hap(540, 700, "1 dönüm = 1.000 m²", KOYU, "#FFD54F", 48), 8, 540, 700)
    g += pop(T(230, 960, "=", 110, KOYU) + tank(420, 1045, 1.0) + T(700, 936, "dönüme", 52) + T(700, 1000, "1 TON SU", 60, MAVI), A.get("ton", 9999), 540, 920)
    g += f'<g class="hgor" data-t="{A.get("dun", 9999)}" opacity="0"><rect x="60" y="815" width="960" height="340" fill="#F7F1E3"/></g>'
    g += pop(hap(540, 868, "Dün gece: 4 mm", KIRMIZI, "#fff", 48), A.get("dun", 9999), 540, 868)
    g += "".join(pop(tank(165 + k * 250, 1130, 1.05), A.get("dort", 9999) + k * 5, 165 + k * 250, 1040) for k in range(4))
    g += pop(hap(540, 1212, "Dönüme 4 ton su", KOYU, "#FFD54F", 50), A.get("dustu", 9999), 540, 1212)
    g += U + ss.rozet(1, 3, MAVI) + dv.baslik("1. YAĞMURUN HESABI", MAVI, fs=56)
    return g, (540, 860, 1.0, 1.02)


def s_dfocak(p):
    A = p.get("_a", {}); tb = 1100; mm = 5.4
    g = zemin_krem() + pop(hap(560, 486, "📊 Meteoroloji · Denizli, ocak ayı", KOYU, "#FFD54F", 38), A.get("deniz", 9999), 560, 486)
    for cx, k, v, ust, alt, c in ((290, "doksan", 90, "≈ 90 mm", "Ocak ortalaması", MAVI), (770, "dortmm", 4, "4 mm", "Dün gece", KIRMIZI)):
        t = A.get(k, 9999)
        g += pop(f'<rect x="{cx-95}" y="{tb-520}" width="190" height="530" rx="26" fill="#fff" stroke="{KOYU}" stroke-width="8"/>' + "".join(f'<path d="M{cx+95} {tb-m*mm:.0f} h-{40 if m%50==0 else 24}" stroke="{KOYU}" stroke-width="5"/>' for m in range(10, 95, 10)) + T(cx, tb + 62, alt, 42, c), 4, cx, 860)
        g += f'<rect class="ndbar" data-t="{t}" data-h="{v*mm:.0f}" data-y="{tb}" x="{cx-88}" y="{tb}" width="154" height="0" fill="#42a5f5"/>'
    g += pop(hap(290, 850, "≈ 90 mm", MAVI, "#fff", 54), A.get("doksan", 9999) + 8, 290, 850)
    g += pop(hap(770, 1030, "4 mm", KIRMIZI, "#fff", 54), A.get("dortmm", 9999), 770, 1030)
    g += pop(T(770, 800, "🐪", 200) + hap(770, 900, "Devede kulak!", KOYU, "#FFD54F", 46), A.get("devede", 9999), 770, 800)
    g += U + ss.rozet(1, 3, MAVI) + dv.baslik("4 TON ÇOK MU?", MAVI)
    return g, (540, 860, 1.0, 1.02)


def s_dfgubre(p):
    A = p.get("_a", {}); X, T0, H = 110, 520, 560; mm = H / 14
    g = zemin_krem()
    g += pop(f'<path d="M{X-34} {T0-40} H{X+194} L{X+160} {T0} V{T0+H} Q{X+160} {T0+H+26} {X+134} {T0+H+26} H{X+26} Q{X} {T0+H+26} {X} {T0+H} V{T0} Z" fill="#fff" stroke="{KOYU}" stroke-width="9" stroke-linejoin="round"/>'
             f'<rect x="{X+7}" y="{T0+H+18-4*mm:.0f}" width="146" height="{4*mm:.0f}" fill="#42a5f5"/>' + "".join(f'<path d="M{X+160} {T0+H-m*mm:.0f} h-{44 if m%2==0 else 24}" stroke="{KOYU}" stroke-width="6"/>' + (T(X + 100, T0 + H - m * mm + 12, m, 34, KOYU, "end") if m % 2 == 0 and m else "") for m in range(0, 14)) + T(X + 80, 1170, "Dün gece", 40, "#6d5c3c"), 4, X + 80, 820)
    g += pop(f'<path d="M{X+106} {T0+H-10*mm:.0f} H{X+206}" stroke="{YESIL}" stroke-width="12" stroke-linecap="round"/>', A.get("onmm", 9999), X + 80, T0 + H - 10 * mm)
    g += pop(kutu(330, 500, 690, 180, "#fff", KIRMIZI) + tik(410, 590, 46, False) + T(745, 575, "4 mm üreyi toprağa", 48) + T(745, 638, "indirmeye YETMEZ", 50, KIRMIZI), A.get("yetmez", 9999), 675, 590)
    g += pop(kutu(330, 710, 690, 130, "#fff", YESIL) + T(410, 798, "📅", 62) + T(480, 794, "15 Ocak geçsin", 54, KOYU, "start"), A.get("onbes", 9999), 675, 775)
    g += pop(kutu(330, 870, 690, 130, "#fff", YESIL) + T(410, 958, "🌧️", 62) + T(480, 954, "10 mm'lik yağmur gelsin", 41, KOYU, "start"), A.get("onmm", 9999), 675, 935)
    g += pop(kutu(330, 1030, 690, 200, YESIL, ALTIN) + "".join(f'<g transform="translate({410+k*92} 1212) scale(.56)">{cuval(0, 0, 1.0, "ÜRE")}</g>' for k in range(2)) + T(780, 1112, "Kalan torbalar", 50, "#fff") + T(780, 1178, "o zaman!", 54, "#FFD54F"), A.get("kalan", 9999), 675, 1130)
    g += U + ss.rozet(2, 3, YESIL) + dv.baslik("2. GÜBRE", YESIL)
    return g, (540, 860, 1.0, 1.02)


def basak(x, y, h_, evre, s=1.0):
    """evre 1: sapa kalkma (boğumlu, başaksız) 2: başak kından çıkıyor 3: dolu yeşil başak."""
    g = f'<path d="M0 0 V{-h_}" stroke="#7cb342" stroke-width="13" stroke-linecap="round"/>' + "".join(f'<circle cy="{-h_*o:.0f}" r="10" fill="#558b2f"/><path d="M0 {-h_*o:.0f} q{sg*50} -34 {sg*84} {10}" stroke="#689f38" stroke-width="11" fill="none" stroke-linecap="round"/>' for o, sg in ((.28, 1), (.55, -1), (.8, 1)))
    if evre == 1: g += f'<path d="M0 {-h_} q-14 -40 -34 -58 M0 {-h_} q14 -40 34 -58" stroke="#7cb342" stroke-width="10" fill="none" stroke-linecap="round"/>'
    n = {1: 0, 2: 3, 3: 6}[evre]
    for k in range(n):
        yy = -h_ - 6 - k * 24
        g += "".join(f'<ellipse cx="{sg*13}" cy="{yy}" rx="11" ry="17" fill="#9ccc65" stroke="#558b2f" stroke-width="3" transform="rotate({sg*24} {sg*13} {yy})"/><path d="M{sg*18} {yy-12} l{sg*16} -38" stroke="#8bc34a" stroke-width="3.5"/>' for sg in (-1, 1))
    if n: g += f'<ellipse cy="{-h_-6-n*24}" rx="9" ry="17" fill="#9ccc65" stroke="#558b2f" stroke-width="3"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def s_dfbugday(p):
    A = p.get("_a", {})
    g = zemin_krem() + pop(hap(540, 486, "🔬 Adana İl Tarım Müdürlüğü", MAVI, "#fff", 38), A.get("bugday", 9999), 540, 486)
    for cx, k, no, a1, a2, ev, hh in ((205, "sapa", "1", "Sapa", "kalkarken", 1, 170), (540, "basak", "2", "Başak-", "lanırken", 2, 230), (875, "sut", "3", "Süt", "olumunda", 3, 230)):
        g += pop(kutu(cx - 155, 545, 310, 530, "#fff", "#b8860b") + f'<rect x="{cx-140}" y="560" width="280" height="350" rx="20" fill="#dcecf6"/>' + toprak(cx - 140, 890, 280, 50, "#7a5233", 0) + "".join(basak(cx + dx, 896, hh, ev, .8) for dx in (-72, 0, 72)) + T(cx, 1058 - 30, "?", 90, "#d8c79c"), 4, cx, 800)
        g += pop(f'<rect x="{cx-140}" y="945" width="280" height="118" rx="16" fill="#fff"/>' + T(cx, 995, a1, 44, KOYU) + T(cx, 1045, a2, 44, KOYU) + damla(cx + 108, 610, .8), A.get(k, 9999), cx, 1000)
    g += pop(f'<rect x="385" y="545" width="310" height="530" rx="32" fill="none" stroke="{KIRMIZI}" stroke-width="16"/>', A.get("basaklanmanin", 9999), 540, 800)
    g += pop(kutu(80, 1105, 920, 130, KOYU, ALTIN) + T(540, 1160, "Suyun azsa TEK sulama:", 44, "#fff"), A.get("suyun", 9999), 540, 1165)
    g += pop(T(540, 1214, "başaklanmanın başında", 46, "#FFD54F"), A.get("basaklanmanin", 9999), 540, 1200)
    g += U + ss.rozet(3, 3, "#b8860b") + dv.baslik("3. BUĞDAY NE ZAMAN SU İSTER?", "#8a6100", fs=46)
    return g, (540, 860, 1.0, 1.02)


def agac(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-22" y="-190" width="44" height="190" fill="#795548"/><g fill="#558b2f"><circle cx="-70" cy="-230" r="84"/><circle cx="66" cy="-236" r="88"/><circle cx="0" cy="-310" r="96"/></g><g fill="#7cb342" opacity=".6"><circle cx="-34" cy="-320" r="40"/><circle cx="60" cy="-270" r="34"/></g></g>'


def s_dfyer(p):
    A = p.get("_a", {})
    g = zemin_krem()
    def kart(cx, w, y, hh, c, ic, ad, ok, t, cid):
        return pop(f'<defs><clipPath id="{cid}"><rect x="{cx-w/2+14}" y="{y+14}" width="{w-28}" height="{hh-104}" rx="18"/></clipPath></defs>' + kutu(cx - w / 2, y, w, hh, "#fff", c) + f'<g clip-path="url(#{cid})"><rect x="{cx-w/2}" y="{y}" width="{w}" height="{hh}" fill="#cfe6f4"/>{ic}</g>' + T(cx, y + hh - 32, ad, 44, c) + tik(cx + w / 2 - 50, y + 54, 38, ok), t, cx, y + hh / 2)
    yb = 830
    g += kart(540, 940, 450, 460, YESIL, yagmur(90, 990, 470, yb - 20, 26) + toprak(60, yb - 20, 960, 120, "#7a5233", 0) + "".join(bas(110 + k * 108, yb - 14, .8) for k in range(9)) + olcer(540, yb, .95, .3, 110), "AÇIK YERE", True, 4, "dfy1")
    g += kart(300, 460, 940, 300, KIRMIZI, toprak(60, 1120, 480, 60, "#7a5233", 0) + agac(330, 1130, .62) + olcer(210, 1128, .42, .1, 60), "Ağaç altı", False, A.get("agac", 9999), "dfy2")
    g += kart(780, 460, 940, 300, KIRMIZI, toprak(540, 1120, 480, 60, "#7a5233", 0) + '<rect x="800" y="1030" width="230" height="100" fill="#ffe0b2" stroke="#6d4322" stroke-width="5"/><path d="M730 1040 L900 950 L1070 1040 Z" fill="#c62828" stroke="#7f1414" stroke-width="6"/>' + olcer(752, 1128, .3, .9, 60), "Dam altı", False, A.get("dam", 9999), "dfy3")
    g += U + dv.baslik("ÖLÇERİ NEREYE KOYMALI?", YESIL, fs=50)
    return g, (540, 860, 1.0, 1.02)


def kapak_olcen(p):
    g = _kz("ko37", "#3d1503", "#a8480c", "#ef9b3d") + bulut(200, 760, 1.2, "#fbe3cf") + bulut(560, 730, 1.0, "#f6d2b3") + yagmur(60, 660, 830, 1330, 22).replace("#42a5f5", "#e3f2fd")
    g += toprak(-10, 1440, 1100, 500, "#4a2a18", 0) + "".join(bas(60 + k * 118, 1452, 1.15) for k in range(9))
    g += olcer(370, 1460, 1.95, .3, 60) + f'<circle cx="370" cy="1060" r="74" fill="{ALTIN}" stroke="#fff" stroke-width="9"/>' + T(370, 1100, "?", 112, KIRMIZI)
    return g + dv.kisi(850, 2000, .97, "kasketli", "bel", "mutlu", "kisi-dayi") + defter(850, 1500, .62, None, -5)


dv.KAPAK_GORSEL["olcen"] = kapak_olcen
S37 = {"dfsohbet": s_dfsohbet, "dfolcer": s_dfolcer, "dfton": s_dfton, "dfocak": s_dfocak, "dfgubre": s_dfgubre, "dfbugday": s_dfbugday, "dfyer": s_dfyer}
dv.SAHNELER.update(S37)
dv.ANIM_EK.update({
    "dfolcer": A_(yagis="yağış", yedide="yedide", meteor="meteoroloji"),
    "dfton": A_(mm="milimetre", ton="ton", dun="dün", dort="dört", dustu="düşmüş"),
    "dfocak": A_(deniz="denizli", doksan="doksan", dortmm="dört", devede="devede"),
    "dfgubre": A_(yetmez="yetmez", onbes="on", onmm=("on", -1), kalan="kalan"),
    "dfbugday": A_(bugday="buğday", sapa="sapa", basak="başaklanırken", sut="süt", suyun="suyun", basaklanmanin="başaklanmanın"),
    "dfyer": A_(acik="açık", agac="ağacın", dam="damın"),
})
dv.JS_EK += r"""
SAHNE.dfsohbet=(el,t)=>{ SAHNE.tepki(el,t); poplar(el,t); };
['dfolcer','dfton','dfocak','dfgubre','dfbugday','dfyer'].forEach(k=>{ SAHNE[k]=(el,t)=>{ bslk(el,t); nHep(el,t); }; });
"""
