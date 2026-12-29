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
