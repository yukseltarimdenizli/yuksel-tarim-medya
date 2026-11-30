"""Dayı Soruyor #8 — yem karmanın faydaları (süt, işkembe, verim) sahneleri.
  sdayi8    dayı ahırda: yemlik temiz (karışık yem), süt kovası yarım; kanca hapı + balon
  siskembe  1. İŞKEMBE RAHAT: işkembe kesiti, içine aynı renkte karışık lokmalar akar, pH göstergesi yeşilde durur
  sogun     2. KÜÇÜK KÜÇÜK, SIK SIK: 24 saatlik iki şerit (elle: 2 büyük öğün + pH dalgası kırmızıya iner / karma: çok küçük öğün, düz çizgi)
  sverim    3. VERİM: süt kovası dolar (%6-8 ↑), yem çuvalı küçülür (~%5 ↓), besi rozeti; "bildirilen" notu
Kapanış: merdane_sahneler.mkapanis (p: soru1, soru2).
"""
import dayi_video as dv
import arka
import soguk_sahneler as ss
from toprak_sahneler import pop, hap, kart, emo, zemin_krem, _kt
from yem_sahneler import yemlik

U = "<!--UST-->"
SAMAN, SILAJ, KESIF = "#e8c547", "#7cb342", "#8d5a2b"


def kova(x, y, s=1.0, cls="sutk"):
    """Süt kovası; içteki süt seviyesi .sutk dikdörtgeninin height'ı ile JS'te değişir (0-1 → data-max)."""
    return (f'<g transform="translate({x} {y}) scale({s})">'
            '<ellipse cx="0" cy="182" rx="120" ry="16" fill="#000" opacity=".18"/>'
            '<defs><clipPath id="kovaic"><path d="M-100 0 L100 0 L80 180 L-80 180 Z"/></clipPath></defs>'
            '<path d="M-100 0 L100 0 L80 180 L-80 180 Z" fill="#cfd8dc" stroke="#607d8b" stroke-width="8"/>'
            f'<g clip-path="url(#kovaic)"><rect class="{cls}" x="-110" y="180" width="220" height="0" fill="#fffdf5" data-max="170"/></g>'
            '<path d="M-100 0 L100 0 L80 180 L-80 180 Z" fill="none" stroke="#607d8b" stroke-width="8"/>'
            '<path d="M-96 0 Q0 -110 96 0" stroke="#607d8b" stroke-width="7" fill="none"/>'
            '<rect x="-104" y="-6" width="208" height="14" rx="7" fill="#90a4ae"/></g>')


def s_sdayi8(p):
    A = p.get("_a", {})
    g = arka.manzara()
    g += yemlik(600, 1150, 520, 120, "karisik")
    g += '<text x="840" y="1120" font-size="84">🐄</text>'
    g += kova(880, 1060, .6, "sutk0")
    g += dv.kisi(300, 2050, 1.42, "kasketli", "bel", "endise", "kisi-dayi")
    g += U
    if p.get("kanca"):
        g += pop(hap(540, 196, p["kanca"], "#c62828", "#fff", 38), A.get("kanca", 12), 540, 196)
    g += '<g class="balon" data-x="540" data-y="420">' + dv.dayi.balon(70, 250, 940, 300, p.get("balon", ["?"]), 300, 640, 52) + '</g>'
    return g, (340, 860, 1.0, 1.12)


def iskembe(x, y, s=1.0):
    """Stilize işkembe (yuvarlak kese) + içte karışık lokma bölgesi (.lokmalar JS ile dolar)."""
    return (f'<g transform="translate({x} {y}) scale({s})">'
            '<defs><clipPath id="iskic"><path d="M-260 -40 C-260 -200 -60 -230 40 -190 C200 -240 300 -120 280 20 C300 180 120 230 -20 200 C-180 230 -280 120 -260 -40 Z"/></clipPath></defs>'
            '<path d="M-260 -40 C-260 -200 -60 -230 40 -190 C200 -240 300 -120 280 20 C300 180 120 230 -20 200 C-180 230 -280 120 -260 -40 Z" fill="#f8bbd0" stroke="#ad1457" stroke-width="10"/>'
            '<g clip-path="url(#iskic)"><g class="lokmalar"></g>'
            + "".join(f'<circle cx="{-200+(k*67)%420}" cy="{-150+(k*43)%320}" r="5" fill="#ad1457" opacity=".35"/>' for k in range(24)) + '</g>'
            '<path d="M-150 -175 Q-170 -270 -120 -330" stroke="#ad1457" stroke-width="44" fill="none" stroke-linecap="round"/>'
            '<path d="M-150 -175 Q-170 -270 -120 -330" stroke="#f8bbd0" stroke-width="28" fill="none" stroke-linecap="round"/></g>')


def ph_gostergesi(x, y, cls="ibre"):
    """Yarım daire gösterge: sol kırmızı (asit), orta sarı, sağ yeşil (dengeli). .ibre JS ile döner."""
    import math
    g = f'<g transform="translate({x} {y})">'
    for a0, a1, c in [(180, 240, "#e53935"), (240, 290, "#fbc02d"), (290, 360, "#43a047")]:
        r = 120
        x0, y0 = r * math.cos(math.radians(a0)), r * math.sin(math.radians(a0))
        x1, y1 = r * math.cos(math.radians(a1)), r * math.sin(math.radians(a1))
        g += f'<path d="M{x0:.1f} {y0:.1f} A{r} {r} 0 0 1 {x1:.1f} {y1:.1f}" stroke="{c}" stroke-width="34" fill="none"/>'
    g += (f'<g class="{cls}"><path d="M0 0 L-100 0" stroke="#14281A" stroke-width="10" stroke-linecap="round"/></g><circle r="16" fill="#14281A"/>'
          '<text x="0" y="56" text-anchor="middle" font-size="36" font-weight="900" fill="#14281A">İşkembe pH</text></g>')
    return g


def s_siskembe(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += iskembe(400, 860, .95)
    g += ph_gostergesi(840, 720)
    g += pop(hap(820, 840, "Dengede ✅", "#2F5737", "#fff", 36), A.get("denge", 9999), 820, 840)
    g += pop(hap(540, 1170, "Her lokma aynı: saman + silaj + kesif", "#14281A", "#FFD54F", 34), A.get("lokma", 20), 540, 1170)
    g += pop(hap(800, 1010, "Geviş düzenli 🐄", "#2F5737", "#fff", 34), A.get("gevis", 9999), 800, 1010)
    g += U + ss.rozet(1, 4, "#2F5737") + dv.baslik("1. İŞKEMBE RAHAT", "#2F5737") + dv.pip(925, 460, 110)
    return g, (540, 900, 1.0, 1.03)


def s_sogun(p):
    A = p.get("_a", {})
    g = zemin_krem()
    for k, (ad, renk, y, ogun) in enumerate([("ELLE", "#c62828", 660, [(7, 1.6), (17, 1.6)]),
                                             ("YEM KARMA", "#2F5737", 960, [(h, .35) for h in (6, 8.5, 11, 13.5, 16, 18.5, 21, 23.5)])]):
        g += f'<text x="80" y="{y-60}" font-size="40" font-weight="900" fill="{renk}">{ad}</text>'
        g += f'<rect x="80" y="{y}" width="920" height="16" rx="8" fill="#d7ccc8"/>'
        for h in (0, 6, 12, 18, 24):
            g += f'<text x="{80+h*920/24:.0f}" y="{y+56}" text-anchor="middle" font-size="26" font-weight="800" fill="#8d6e63">{h:02d}:00</text>'
        for j, (h, w) in enumerate(ogun):
            cx = 80 + h * 920 / 24
            bw, bh = 34 + w * 60, 30 + w * 70
            g += pop(f'<rect x="{cx-bw/2:.0f}" y="{y-bh-6:.0f}" width="{bw:.0f}" height="{bh:.0f}" rx="12" fill="{renk}" opacity=".9"/>', A.get(f"o{k}", 20 + k * 60) + j * 3, cx, y - bh / 2)
    # pH dalgası (elle): öğünlerden sonra kırmızıya iner
    g += pop('<path d="M80 760 C200 760 260 830 300 840 C360 770 520 760 560 760 C660 760 700 840 740 845 C800 770 900 760 1000 760" stroke="#e53935" stroke-width="7" fill="none" stroke-dasharray="14 10"/>'
             '<text x="800" y="830" font-size="30" font-weight="900" fill="#e53935">pH düşer ⚠️</text>', A.get("dusus", 9999), 540, 800)
    g += pop('<path d="M80 1060 H1000" stroke="#43a047" stroke-width="7" stroke-dasharray="14 10"/><text x="800" y="1110" font-size="30" font-weight="900" fill="#2e7d32">Dengede ✅</text>', A.get("denge", 9999), 540, 1070)
    g += pop(hap(540, 1180, "Asitlenen işkembe = sütün yağı düşer", "#c62828", "#fff", 34), A.get("yag", 9999), 540, 1180)
    g += U + ss.rozet(2, 4, "#2F5737") + dv.baslik("2. KÜÇÜK KÜÇÜK, SIK SIK", "#2F5737") + dv.pip(925, 460, 110)
    return g, (540, 900, 1.0, 1.02)


def s_sverim(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += kova(300, 600, 1.25, "sutk1")
    g += pop('<text x="300" y="930" text-anchor="middle" font-size="64" font-weight="900" fill="#2F5737">Süt %6-8 ↑</text>', A.get("sut", 20), 300, 910)
    g += ('<g class="cuval" transform="translate(780 760)"><path d="M-110 -150 Q-130 -170 -100 -185 L100 -185 Q130 -170 110 -150 L130 150 Q0 180 -130 150 Z" fill="#d7b98c" stroke="#8d6e63" stroke-width="8"/>'
          '<text x="0" y="20" text-anchor="middle" font-size="44" font-weight="900" fill="#6d4c41">YEM</text></g>')
    g += pop('<text x="780" y="1000" text-anchor="middle" font-size="58" font-weight="900" fill="#c62828">Masraf ~%5 ↓</text>', A.get("masraf", 9999), 780, 980)
    g += pop(hap(540, 1110, "🐂 Besi: büyüme ve karkas verimi ↑", "#14281A", "#FFD54F", 36), A.get("besi", 9999), 540, 1110)
    g += pop('<text x="540" y="1200" text-anchor="middle" font-size="26" font-weight="700" fill="#8d6e63">Doğru hazırlanan karma yemle bildirilen sonuçlar</text>', A.get("sut", 20) + 10, 540, 1195)
    g += U + ss.rozet(3, 4, "#2F5737") + dv.baslik("3. VERİM", "#2F5737") + dv.pip(925, 460, 110)
    return g, (540, 900, 1.0, 1.03)


dv.SAHNELER.update({"sdayi8": s_sdayi8, "siskembe": s_siskembe, "sogun": s_sogun, "sverim": s_sverim})
dv.ANIM_EK.update({
    "sdayi8": lambda p, kt, n: {"kanca": 12},
    "siskembe": lambda p, kt, n: {"lokma": _kt(kt, "lokmada", 20) - 3, "denge": _kt(kt, "dengeli", 120) - 3, "gevis": _kt(kt, "gevişini", 200) - 3},
    "sogun": lambda p, kt, n: {"o0": _kt(kt, "kesif", 20) - 3, "o1": _kt(kt, "gün", 60) - 3, "dusus": _kt(kt, "bir", 150) - 3,
                               "denge": _kt(kt, "asitlenme", 200) - 3, "yag": _kt(kt, "sütün", 260) - 3},
    "sverim": lambda p, kt, n: {"sut": _kt(kt, "süt", 30) - 3, "masraf": _kt(kt, "masrafında", 90) - 3, "besi": _kt(kt, "besi", 150) - 3},
})
dv.JS_EK += r"""
Object.assign(SAHNE,{
 sdayi8(el,t){ clouds(el,t); sallan(el,t); balon(el,t); poplar(el,t); const k=$('.sutk0',el); if(k){ const h=70; k.setAttribute('y',180-h); k.setAttribute('height',h);} },
 siskembe(el,t){ pipf(el,t); bslk(el,t); poplar(el,t); const A=JSON.parse(el.dataset.a||'{}'), L=A.lokma??20, D=A.denge??120;
   let h=''; const C=['#e8c547','#7cb342','#8d5a2b']; const n=Math.max(0,Math.min(60,Math.floor((t-L)/2)));
   for(let i=0;i<n;i++){ const x=-200+((i*137)%400), y=-150+((i*89)%330); h+=`<circle cx="${x}" cy="${y}" r="${13+i%3*3}" fill="${C[i%3]}"/>`; } $('.lokmalar',el).innerHTML=h;
   const r = t<D ? 85+25*Math.sin(t*0.15) : 85+65*ease((t-D)/20)+4*Math.sin(t*0.1);
   $('.ibre',el).setAttribute('transform',`rotate(${r})`); },
 sogun(el,t){ pipf(el,t); bslk(el,t); poplar(el,t); },
 sverim(el,t){ pipf(el,t); bslk(el,t); poplar(el,t); const A=JSON.parse(el.dataset.a||'{}'), S=A.sut??20, M=A.masraf??90;
   const k=$('.sutk1',el); const h=60+110*ease((t-S)/40); k.setAttribute('y',180-h); k.setAttribute('height',h);
   const s=1-0.18*ease((t-M)/30); $('.cuval',el).setAttribute('transform',`translate(780 ${760+150*(1-s)}) scale(${s})`); },
});
"""
