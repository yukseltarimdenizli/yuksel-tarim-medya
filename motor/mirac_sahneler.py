"""Miraç Kandili tebriği (04.01.2027). Metin: dayi_ses/mirac0104/senaryo_taslak.md (kaynaklar orada). Müziksiz, satış YOK.
SAYGI KURALI: Efendimiz, melek, Burak ASLA çizilmez/ima edilmez. Yalnız gökyüzü, yıldız, ışık, Kâbe, Mescid-i Aksâ, kandiller, seccade.
  mrgok   yıldızlı gece, tarlada ikisi (p["kart"], p["hap"])
  mrhuzun üç kandil; adı geçen her acıda biri söner       mrisik  sönük kandillerin üstüne gökten ışık iner
  mrayet  Kâbe → Mescid-i Aksâ ışık yolu + ayet kelime kelime  mrhadis üç hediye   mrelli  50 kandil → 5 → sevabı 50
  mrumut  gece şafağa döner   mrdua ayet duası / kendi duamız   mrson  Aksâ + tebrik
Kapak: kapak_mirac. İçerik y <= 1270."""
import random, math
import dayi_video as dv
from toprak_sahneler import pop, hap, _kt

U = "<!--UST-->"
ALTIN, ACIK, KREM = "#e8bd5a", "#ffe9a8", "#fff8e1"
DAYI, USTA = "kasketli_palto", "genc_mont"
DEFS = ('<defs><linearGradient id="mr_gok" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#020817"/><stop offset=".35" stop-color="#07204a"/><stop offset=".58" stop-color="#0f4a68"/><stop offset=".68" stop-color="#3f8a8a"/></linearGradient>'
        '<linearGradient id="mr_safak" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b3f7a"/><stop offset=".4" stop-color="#d9775a"/><stop offset=".6" stop-color="#ffc873"/><stop offset=".68" stop-color="#fff0c8"/></linearGradient>'
        '<linearGradient id="mr_top" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#173a34"/><stop offset="1" stop-color="#050f14"/></linearGradient>'
        '<linearGradient id="mr_isin" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fffbe6" stop-opacity=".95"/><stop offset=".6" stop-color="#ffe49a" stop-opacity=".5"/><stop offset="1" stop-color="#ffe49a" stop-opacity=".12"/></linearGradient>'
        '<radialGradient id="mr_nur"><stop offset="0" stop-color="#fffbe6" stop-opacity=".95"/><stop offset=".3" stop-color="#ffe49a" stop-opacity=".5"/><stop offset="1" stop-color="#ffe49a" stop-opacity="0"/></radialGradient>'
        '<linearGradient id="mr_kart" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0c3557"/><stop offset="1" stop-color="#061a33"/></linearGradient>'
        '<linearGradient id="mr_kum" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3b4a66"/><stop offset="1" stop-color="#0b1426"/></linearGradient>'
        '<radialGradient id="mr_altin" cx=".35" cy=".25" r=".9"><stop offset="0" stop-color="#ffe9a0"/><stop offset=".55" stop-color="#e0a92f"/><stop offset="1" stop-color="#8a5c10"/></radialGradient>'
        '<radialGradient id="mr_kursun" cx=".35" cy=".25" r=".9"><stop offset="0" stop-color="#b9cbd6"/><stop offset="1" stop-color="#43606f"/></radialGradient>'
        '<filter id="mr_bul" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="9"/></filter></defs>')


def yildiz(n=110, tohum=3, ymax=1050):
    r = random.Random(tohum); g = ""
    for k in range(n):   # %35'i samanyolu kuşağında
        if k < n * .35: x = r.uniform(0, 1080); y = 760 - x * .55 + r.gauss(0, 70)
        else: x, y = r.uniform(8, 1072), r.uniform(10, ymax)
        if 0 < y < ymax: g += f'<circle class="mryil" data-f="{r.uniform(0,6.28):.2f}" cx="{x:.0f}" cy="{y:.0f}" r="{r.choice([1.8,2.4,3,3.8]):.1f}" fill="{r.choice(["#fff","#fff","#ffe9b8","#cfe6ff"])}"/>'
    return g


def gok(tohum=3):
    return DEFS + '<rect width="1080" height="1920" fill="url(#mr_gok)"/><path d="M-80 830 Q500 420 1160 60 L1160 250 Q560 600 -80 1000 Z" fill="#9fd0ff" opacity=".13" filter="url(#mr_bul)"/>' + yildiz(tohum=tohum) + '<path class="mrkay" d="M0 0 L-150 -62" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity="0"/>'


def tarla(y=1110, ev=False):   # ev yalnız kişisiz sahnede (karakterin başının arkasında kalmasın)
    g = f'<path d="M0 {y+20} Q250 {y-55} 540 {y-10} Q820 {y+30} 1080 {y-40} V1920 H0 Z" fill="url(#mr_top)"/>'
    g += "".join(f'<path d="M540 {y+10} Q{540+(i-6)*110} {y+260} {540+(i-6)*330} 1920" stroke="#0a211f" stroke-width="{8+abs(i-6)}" fill="none" opacity=".8"/>' for i in range(13))
    selvi = lambda X: "".join(f'<path d="M{x} {y+6} q-20 -70 0 -150 q20 80 0 150 Z" fill="#081a20"/>' for x in X)
    if not ev: return g + selvi((60, 100, 1020))
    return g + f'<g transform="translate(905 {y-6})"><rect x="-58" y="-62" width="116" height="66" fill="#0c2230"/><path d="M-72 -60 L0 -112 L72 -60 Z" fill="#081722"/><rect x="-16" y="-44" width="32" height="28" fill="#ffd98a"/></g>' + "".join(f'<path d="M{x} {y+6} q-20 -70 0 -150 q20 80 0 150 Z" fill="#081a20"/>' for x in (790, 60, 100))


def iki(a="bel", b="bel", ia="mutlu", ib="mutlu"):
    return dv.kisi(270, 1920, .88, DAYI, a, ia, "kisi-dayi") + dv.kisi(820, 1930, .9, USTA, b, ib, "kisi-usta")


def yaz(y, L, fs, ara=1.28, renk=KREM, x=540, w=900):
    v = lambda s: s.replace('[', f'<tspan fill="{ALTIN}">').replace(']', '</tspan>')
    return "".join(f'<text x="{x}" y="{y+i*fs*ara:.0f}" text-anchor="middle" font-size="{fs}" font-weight="{w}" fill="{renk}">{v(s)}</text>' for i, s in enumerate(L))


def kart(x, y, w, h, bas=None, kay=None):
    """lacivert-altın kart; köşelerde 8 köşeli Selçuklu yıldızı"""
    st = lambda cx, cy: f'<g transform="translate({cx} {cy})"><rect x="-21" y="-21" width="42" height="42" fill="{ALTIN}"/><rect x="-21" y="-21" width="42" height="42" fill="{ALTIN}" transform="rotate(45)"/><circle r="11" fill="#0c3557"/></g>'
    g = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="34" fill="url(#mr_kart)" stroke="{ALTIN}" stroke-width="6" filter="url(#golge)"/><rect x="{x+15}" y="{y+15}" width="{w-30}" height="{h-30}" rx="24" fill="none" stroke="{ALTIN}" stroke-width="2.5" opacity=".65"/>' + "".join(st(cx, cy) for cx in (x + 6, x + w - 6) for cy in (y + 6, y + h - 6))
    if bas: bw = len(bas) * 25 + 80; g += f'<rect x="{x+w/2-bw/2:.0f}" y="{y-34}" width="{bw}" height="68" rx="34" fill="{ALTIN}"/><text x="{x+w/2}" y="{y+13}" text-anchor="middle" font-size="36" font-weight="900" fill="#08213d">{bas}</text>'
    if kay: g += f'<text x="{x+w/2}" y="{y+h-34}" text-anchor="middle" font-size="38" font-weight="800" fill="{ALTIN}">{kay}</text>'
    return g


def fener(x, y, s=1.0, i=0, t=None, on=None):
    """Asılı/yer kandili. t: sönme karesi (yoksa hep yanar)."""
    d = (f' data-t="{t}"' if t is not None else "") + (f' data-on="{on}"' if on is not None else "")
    return (f'<g transform="translate({x} {y}) scale({s})"><g class="mralev" data-i="{i}"{d}><circle cy="-92" r="170" fill="url(#mr_nur)"/></g>'
            f'<path d="M-46 -30 L-58 -130 Q-52 -176 0 -200 Q52 -176 58 -130 L46 -30 Z" fill="#1b2b44" stroke="#b98a2e" stroke-width="8" stroke-linejoin="round"/><path d="M-32 -40 L-41 -126 Q-34 -156 0 -170 Q34 -156 41 -126 L32 -40 Z" fill="#33435c"/>'
            f'<g class="mralev" data-i="{i}"{d}><path d="M-32 -40 L-41 -126 Q-34 -156 0 -170 Q34 -156 41 -126 L32 -40 Z" fill="#ffd36b"/><path d="M0 -140 Q26 -100 14 -72 Q0 -52 -14 -72 Q-26 -100 0 -140 Z" fill="#fff8dc"/></g>'
            f'<path d="M0 -200 V-228" stroke="#b98a2e" stroke-width="8"/><circle cy="-240" r="13" fill="none" stroke="#b98a2e" stroke-width="7"/><rect x="-56" y="-34" width="112" height="24" rx="8" fill="#b98a2e"/></g>')


def kabe(x, y, s=1.0):
    """Kâbe ve çevresinde revak; (x,y) taban ortası."""
    g = '<ellipse cy="6" rx="250" ry="34" fill="#cfe0ea" opacity=".35"/>' + "".join(f'<path d="M{k} -2 V-46 A17 19 0 0 1 {k+34} -46 V-2 Z" fill="#41607a"/><rect x="{k-5}" y="-74" width="44" height="12" fill="#8fb0c4"/>' for k in list(range(-246, -120, 42)) + list(range(126, 246, 42)))
    g += '<path d="M-112 0 V-226 L28 -240 V8 Z" fill="#10151c"/><path d="M28 8 V-240 L112 -222 V-2 Z" fill="#1f2731"/><path d="M-112 -226 L28 -240 L112 -222 L-20 -212 Z" fill="#2c3642"/>'
    g += '<path d="M-112 -172 L28 -183 V-155 L-112 -146 Z" fill="#e0a92f"/><path d="M28 -183 L112 -168 V-142 L28 -155 Z" fill="#b57f1c"/>' + "".join(f'<path d="M{-104+k*22} {-166-k*1.7:.0f} q5 9 11 0" stroke="#7a5410" stroke-width="3" fill="none"/>' for k in range(6))
    return f'<g transform="translate({x} {y}) scale({s})">{g}<path d="M46 2 V-92 L84 -87 V-1 Z" fill="#e8b94a" stroke="#8a5c10" stroke-width="4"/></g>'


def aksa(x, y, s=1.0):
    """Mescid-i Aksâ (Harem-i Şerif): önde Kıble Mescidi (kurşun kubbe, 7 kemerli cephe, ortası yüksek), arkada altın kubbeli Kubbetü's-Sahra."""
    g = '<ellipse cy="8" rx="410" ry="34" fill="#cfe0ea" opacity=".25"/>'
    # Kubbetü's-Sahra (arkada solda)
    g += '<g transform="translate(-252 -40) scale(.86)"><rect x="-140" y="-6" width="280" height="54" fill="#8fa3ad"/><path d="M-122 -6 V-84 L-74 -96 H74 L122 -84 V-6 Z" fill="#2f7fa6"/><path d="M-122 -84 L-74 -96 H74 L122 -84 V-70 L74 -80 H-74 L-122 -70 Z" fill="#e8d9a8"/>' + "".join(f'<path d="M{k} -6 V-42 a9 10 0 0 1 18 0 V-6 Z" fill="#123c54"/>' for k in (-108, -62, -26, 10, 46, 90)) + '<rect x="-52" y="-128" width="104" height="36" fill="#2b6f94"/><path d="M-60 -126 C-66 -176 -30 -212 0 -222 C30 -212 66 -176 60 -126 Z" fill="url(#mr_altin)"/><path d="M0 -222 v-26" stroke="#e8bd5a" stroke-width="5"/><path d="M-7 -258 a9 9 0 1 0 14 0" stroke="#e8bd5a" stroke-width="4" fill="none"/></g>'
    # Kıble Mescidi
    g += '<g transform="translate(150 0)"><rect x="-44" y="-204" width="88" height="40" fill="#d8cba8"/><path d="M-56 -200 C-60 -246 -28 -274 0 -282 C28 -274 60 -246 56 -200 Z" fill="url(#mr_kursun)"/><path d="M0 -282 v-22" stroke="#e8bd5a" stroke-width="5"/><path d="M-6 -313 a8 8 0 1 0 12 0" stroke="#e8bd5a" stroke-width="4" fill="none"/>'
    g += '<path d="M-70 -120 L0 -172 L70 -120 Z" fill="#c9b98f"/><rect x="-205" y="-126" width="410" height="130" fill="#e6d8b4"/><path d="M-52 -124 V-146 L0 -176 L52 -146 V-124 Z" fill="#efe4c6"/><rect x="-211" y="-133" width="150" height="11" fill="#a8956a"/><rect x="61" y="-133" width="150" height="11" fill="#a8956a"/>'
    g += "".join(f'<path d="M{k*56-(24 if k==0 else 19)} 4 V{-74 if k==0 else -56} Q{k*56-(24 if k==0 else 19)} {-98 if k==0 else -78} {k*56} {-112 if k==0 else -90} Q{k*56+(24 if k==0 else 19)} {-98 if k==0 else -78} {k*56+(24 if k==0 else 19)} {-74 if k==0 else -56} V4 Z" fill="#ffd98a"/><path d="M{k*56-(24 if k==0 else 19)} 4 V{-74 if k==0 else -56} Q{k*56-(24 if k==0 else 19)} {-98 if k==0 else -78} {k*56} {-112 if k==0 else -90} Q{k*56+(24 if k==0 else 19)} {-98 if k==0 else -78} {k*56+(24 if k==0 else 19)} {-74 if k==0 else -56} V4" stroke="#a8956a" stroke-width="5" fill="none"/>' for k in range(-3, 4)) + '</g>'
    g += _selvi(-98, 8, 128) + _selvi(384, 8, 124) + _selvi(-392, 8, 100)
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def _selvi(x, y, h): return f'<path d="M{x} {y} q{-h*.17:.0f} {-h*.45:.0f} 0 {-h} q{h*.17:.0f} {h*.55:.0f} 0 {h} Z" fill="#123b34"/>'


def isin(x, y, w1=60, w2=240, t=None):
    d = f'data-t="{t}"' if t is not None else 'data-t="-99"'
    return f'<g class="mrisin" {d} opacity="0"><path d="M{x-w1} -20 H{x+w1} L{x+w2} {y} H{x-w2} Z" fill="url(#mr_isin)" filter="url(#mr_bul)"/><path d="M{x-w1*.4:.0f} -20 H{x+w1*.4:.0f} L{x+w2*.45:.0f} {y} H{x-w2*.45:.0f} Z" fill="url(#mr_isin)" opacity=".7"/><ellipse cx="{x}" cy="{y}" rx="{w2*1.35:.0f}" ry="{w2*.26:.0f}" fill="url(#mr_nur)"/>' + "".join(f'<circle class="mrtoz" data-x="{x}" data-w="{w2}" data-y="{y}" data-i="{k}" r="{3+k%3}" fill="#fff6cf"/>' for k in range(16)) + '</g>'


def s_mrgok(p):
    A = p.get("_a", {})
    g = gok() + tarla() + iki(p.get("pa", "bel"), p.get("pb", "bel"), p.get("ia", "mutlu"), p.get("ib", "mutlu")) + U
    L = p["kart"]; fs = p.get("fs", 78); h = int(len(L) * fs * 1.28 + 110)
    g += pop(kart(80, 300, 920, h, p.get("hap")) + yaz(300 + 62 + fs * .82, L, fs), 4 if not p.get("k") else A.get("k", 4), 540, 300 + h / 2)
    return g, (540, 960, 1.0, 1.0)


KAYIP = (("a", "Eşi Hz. Hatice'yi", "kaybetti", 205), ("b", "Amcası Ebû Tâlib'i", "kaybetti", 540), ("c", "Taif'te", "taşlandı", 875))


def cadir_col(): return '<path d="M0 1010 Q260 900 560 985 Q820 1050 1080 940 V1920 H0 Z" fill="#26344f"/><path d="M0 1110 Q330 1010 640 1090 Q880 1140 1080 1070 V1920 H0 Z" fill="url(#mr_kum)"/>'


def s_mrhuzun(p):
    A = p.get("_a", {})
    g = gok(5) + '<rect width="1080" height="1920" fill="#01050f" opacity=".35"/>' + cadir_col()
    g += pop(yaz(330, ["Çok zor bir yıldı…"], 72), 4, 540, 310)
    for i, (k, a, b, x) in enumerate(KAYIP):
        t = A.get(k, 9999)
        g += fener(x, 830, 1.15, i, t + 8) + pop(yaz(950, [a], 34, renk=KREM, x=x) + yaz(1004, [b], 42, renk="#ff9d8a", x=x), t, x, 960)
    return g + U, (540, 860, 1.0, 1.0)


def s_mrisik(p):
    A = p.get("_a", {})
    g = gok(5) + '<rect width="1080" height="1920" fill="#01050f" opacity=".2"/>' + cadir_col() + isin(540, 1120, 80, 330, A.get("davet", 9999) - 34)
    g += "".join(fener(x, 1130, .82, i, -99, A.get("davet", 9999) + 14 + i * 8) for i, x in enumerate((130, 290, 790, 950)))
    g += pop(yaz(320, ["En dar zamanında…"], 76), 4, 540, 300) + pop(kart(110, 480, 860, 250) + yaz(590, ["Rabbi onu huzuruna", "[davet etti]"], 72, 1.2), A.get("davet", 9999), 540, 600)
    return g + U, (540, 860, 1.0, 1.0)


AYET = ["“Bir gece, kendisine bazı", "âyetlerimizi gösterelim diye", "kulunu Mescid-i Harâm'dan", "çevresini mübarek kıldığımız", "Mescid-i Aksâ'ya götüren", "Allah eksikliklerden", "münezzehtir.”"]


def s_mrayet(p):
    A = p.get("_a", {}); W = p.get("_w", [])
    g = gok(9) + cadir_col()
    # ışık yolu: Harâm -> Aksâ
    yol = "M205 985 C300 770 680 740 768 950"
    g += f'<path class="mryol" data-t="{A.get("haram", 9999)}" data-t2="{A.get("aksa", 9999)+16}" d="{yol}" stroke="#fff3c4" stroke-width="26" fill="none" stroke-linecap="round" opacity=".28" filter="url(#mr_bul)"/><path class="mryol" data-t="{A.get("haram", 9999)}" data-t2="{A.get("aksa", 9999)+16}" d="{yol}" stroke="#ffe9a8" stroke-width="7" fill="none" stroke-linecap="round"/>'
    g += f'<g class="mrisin" data-t="{A.get("haram", 9999)}" opacity="0"><circle cx="205" cy="1090" r="230" fill="url(#mr_nur)"/></g><g class="mrisin" data-t="{A.get("aksa", 9999)}" opacity="0"><circle cx="768" cy="1070" r="290" fill="url(#mr_nur)"/></g>'
    g += kabe(205, 1165, .84) + aksa(768, 1165, .7)
    g += pop(hap(205, 1222, "Mescid-i Harâm", "#08213d", "#ffe9a8", 32), A.get("haram", 9999), 205, 1222) + pop(hap(768, 1222, "Mescid-i Aksâ", "#08213d", "#ffe9a8", 32), A.get("aksa", 9999), 800, 1222)
    n = 0; satir = ""
    for i, s in enumerate(AYET):
        sp = ""
        for w in s.split():
            sp += f'<tspan class="mrkel" data-t="{W[n] if n < len(W) else 9999}" fill="#7f97b0">{w} </tspan>'; n += 1
        satir += f'<text x="540" y="{312+i*61}" text-anchor="middle" font-size="49" font-weight="800">{sp}</text>'
    g += pop(kart(60, 222, 960, 560, "AYET-İ KERİME", "İsrâ suresi, 1. ayet") + satir, 4, 540, 500)
    return g + U, (540, 860, 1.0, 1.0)


def seccade(x, y, s=1.0, r="#8e2a3a"):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-60" y="-104" width="120" height="208" rx="6" fill="{r}" stroke="{ALTIN}" stroke-width="6"/><path d="M-42 86 V-34 Q-42 -56 0 -88 Q42 -56 42 -34 V86 Z" fill="#0f5a55" stroke="{ALTIN}" stroke-width="5"/><path d="M0 -70 V-34" stroke="{ALTIN}" stroke-width="4"/><path d="M-13 -34 H13 L9 -6 H-9 Z" fill="{ALTIN}"/><path d="M-24 60 H24 M-16 44 H16" stroke="{ALTIN}" stroke-width="5"/>' + "".join(f'<path d="M{-54+k*12} {sg*104} v{sg*14}" stroke="{ALTIN}" stroke-width="4"/>' for k in range(10) for sg in (-1, 1)) + '</g>'


def mushaf(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-90 62 L70 104 M90 62 L-70 104" stroke="#8d5a2b" stroke-width="15" stroke-linecap="round"/><path d="M-112 -44 Q-54 -78 0 -44 Q54 -78 112 -44 V56 Q54 24 0 58 Q-54 24 -112 56 Z" fill="#fffdf2" stroke="#0f5a55" stroke-width="10" stroke-linejoin="round"/><path d="M0 -44 V58" stroke="#c9b98f" stroke-width="5"/>' + "".join(f'<path d="M{sx} {-28+k*18} q42 -18 84 0" stroke="#7a8c94" stroke-width="4.5" fill="none"/>' for sx in (-98, 14) for k in range(4)) + f'</g>'


def kalp(x, y, s=1.0): return f'<g transform="translate({x} {y}) scale({s})"><circle r="96" fill="url(#mr_nur)"/><path d="M0 62 C-90 0 -66 -72 -24 -62 Q-6 -56 0 -34 Q6 -56 24 -62 C66 -72 90 0 0 62 Z" fill="#fff" stroke="{ALTIN}" stroke-width="7"/><path d="M-26 -4 L-6 18 L30 -24" stroke="#2f8f5b" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'


def s_mrhadis(p):
    A = p.get("_a", {})
    g = gok(12) + cadir_col() + '<g opacity=".5">' + isin(540, 1230, 60, 300, 0) + '</g>'
    g += pop(hap(540, 262, "HADİS-İ ŞERİF · Müslim, Îmân, 279", ALTIN, "#08213d", 40), 4, 540, 262) + pop('<rect x="80" y="312" width="920" height="116" rx="58" fill="#061a33" opacity=".9"/>' + yaz(389, ["O gece Efendimize [üç şey] verildi"], 50), A.get("uc", 9999), 540, 370)
    for i, (k, L, cz) in enumerate((("bes", ["Beş vakit", "[namaz]"], lambda y: seccade(190, y, .82)), ("bakara", ["Bakara suresinin", "[son ayetleri]"], lambda y: mushaf(190, y - 6, .92)), ("mujde", ["Allah'a ortak koşmayanların", "[bağışlanacağı müjdesi]"], lambda y: kalp(190, y, 1.05)))):
        y = 566 + i * 246
        g += f'<g class="mrin" data-t="{A.get(k, 9999)}" opacity="0">' + kart(60, y - 100, 960, 200) + cz(y) + yaz(y - 10, L, 46 if i == 2 else 60, 1.25, x=646 if i == 2 else 620) + '</g>'
    return g + U, (540, 860, 1.0, 1.0)


def s_mrelli(p):
    A = p.get("_a", {}); g = gok(15) + tarla(1230, True) + U
    t1, t2, t3 = A.get("elli", 9999), A.get("bese", 9999), A.get("sevap", 9999)
    for i in range(50):
        r, c = divmod(i, 10); x, y = 108 + c * 96, 560 + r * 104; bes = c == 4
        g += f'<g class="mrk50" data-t1="{t1+i*.35:.1f}" data-t2="{t2}" data-t3="{t3+abs(c-4)*3+r}" data-b="{int(bes)}" transform="translate({x} {y})"><circle class="nur" r="58" fill="url(#mr_nur)"/><path d="M0 -34 Q23 0 13 20 Q0 34 -13 20 Q-23 0 0 -34 Z" fill="#ffd36b" stroke="#b98a2e" stroke-width="3"/><path d="M0 -10 Q9 6 5 15 Q0 21 -5 15 Q-9 6 0 -10 Z" fill="#fff8dc"/></g>'
    for k, (a, s_) in enumerate((("50", "vakit farz kılındı"), ("5", "vakte indirildi"), ("50", "vakit sevabı yazılıyor"))):
        t, son = (t1, t2, t3)[k], (t2, t3, 99999)[k]
        g += f'<g class="mrsay" data-t="{t}" data-t2="{son}" opacity="0">{yaz(376, [a], 190, renk=ALTIN)}{yaz(456, [s_], 54)}</g>'
    g += "".join(f'<g class="mrsay" data-t="{t2+10+k*4}" data-t2="{t3}" opacity="0"><rect x="560" y="{560+k*104-32}" width="230" height="64" rx="32" fill="#08213d" stroke="{ALTIN}" stroke-width="4"/>{yaz(560+k*104+14, [ad], 38, x=675)}</g>' for k, ad in enumerate(("Sabah", "Öğle", "İkindi", "Akşam", "Yatsı")))
    g += pop(yaz(1190, ["Buhârî, Salât, 1 · Müslim, Îmân, 259"], 34, renk=ALTIN, x=470), 6, 540, 1180)
    return g, (540, 860, 1.0, 1.0)


def s_mrnamaz(p):
    g = gok(3) + tarla() + iki("salla", "bel") + U
    g += pop(kart(90, 290, 900, 470) + '<circle cx="540" cy="480" r="230" fill="url(#mr_nur)" opacity=".7"/>' + f'<g transform="rotate(0 540 470)">{seccade(540, 462, 1.02)}</g>' + yaz(692, ["Namaz bize [Miraç'tan hediye]"], 52), 4, 540, 520)
    return g, (540, 960, 1.0, 1.0)


def s_mrumut(p):
    A = p.get("_a", {}); t = A.get("umut", 9999)
    g = gok() + f'<g class="mrsafak" data-t="{t}" opacity="0"><rect width="1080" height="1920" fill="url(#mr_safak)"/><circle cx="540" cy="1090" r="430" fill="url(#mr_nur)"/><circle class="mrgun" cx="540" cy="1230" r="92" fill="#fff3c0"/></g>' + tarla()
    g += f'<g class="mrsafak" data-t="{t}" opacity="0"><path d="M0 1130 Q250 1055 540 1100 Q820 1140 1080 1070 V1920 H0 Z" fill="#6b8f3a" opacity=".55"/></g>' + iki("bel", "bel") + U
    for i, (k, e, a) in enumerate((("dert", "💧", "Derdi olan"), ("hasta", "🩺", "Hastası olan"), ("borc", "📄", "Borcu olan"))):
        y = 300 + i * 112
        g += pop(f'<rect x="250" y="{y-46}" width="580" height="94" rx="47" fill="#08213d" stroke="{ALTIN}" stroke-width="5" opacity=".95"/><text x="290" y="{y+20}" font-size="54">{e}</text>' + yaz(y + 19, [a], 54, x=596), A.get(k, 9999), 540, y)
    g += pop(kart(70, 590, 940, 170) + yaz(702, ["[Umudunu] kesmesin!"], 80), t, 540, 675)
    g += pop(hap(540, 830, "En zor yılın içinde Miraç varmış 🌅", ALTIN, "#08213d", 44), A.get("zor", 9999), 540, 830)
    return g, (540, 960, 1.0, 1.0)


def s_mrdua(p):
    A = p.get("_a", {})
    g = gok(9) + tarla() + iki("dua", "dua") + U
    if p.get("ayet"):
        g += kart(80, 270, 920, 560, "BAKARA SURESİNDEN DUA", "Bakara suresi, 286. ayet")
        for i, (k, s_) in enumerate((("affet", "“Bizi [affet,]"), ("bagisla", "bizi [bağışla,]"), ("aci", "bize [acı!]”"))): g += pop(yaz(430 + i * 122, [s_], 92), A.get(k, 9999), 540, 400 + i * 122)
    else:
        g += kart(80, 270, 920, 560, "ALLAH'IM")
        for i, (k, e, s_) in enumerate((("tar", "🌧️", "Tarlamıza [rahmet]"), ("sof", "🍞", "Soframıza [bereket]"), ("has", "🤲", "Hastalarımıza [şifa]"))):
            y = 420 + i * 122; v = s_.replace('[', f'<tspan fill="{ALTIN}">').replace(']', '</tspan>')
            g += pop(f'<text x="150" y="{y+4}" font-size="74">{e}</text><text x="270" y="{y}" font-size="62" font-weight="900" fill="{KREM}">{v}</text>', A.get(k, 9999), 540, y - 20)
        g += pop(yaz(782, ["Amin 🤲"], 66, renk=ALTIN), A.get("amin", 9999), 540, 760)
    return g, (540, 960, 1.0, 1.0)


def s_mrson(p):
    g = gok(21) + isin(530, 975, 40, 190, -99) + '<path d="M0 1060 Q250 965 540 968 Q830 965 1080 1050 V1920 H0 Z" fill="#123a3c"/>' + aksa(530, 976, .55) + tarla(1130) + iki(p.get("pa", "bel"), p.get("pb", "salla")) + U
    g += pop(kart(70, 262, 940, 400) + yaz(364, ["Tüm İslam âleminin", "[Miraç Kandili]", "mübarek olsun"], 78, 1.32), 4, 540, 460)
    g += pop('<g><rect x="290" y="694" width="500" height="96" rx="48" fill="#F7F1E3" filter="url(#golge)"/><image href="LOGO" x="308" y="702" width="80" height="80"/><text x="590" y="756" text-anchor="middle" font-size="38" font-weight="900" fill="#2F5737">Yüksel Tarım ailesi</text></g>', 16, 540, 742)
    return g, (540, 960, 1.0, 1.0)


def kapak_mirac(p):
    g = gok(31) + '<circle cx="330" cy="700" r="420" fill="url(#mr_nur)" opacity=".5"/>' + isin(330, 1270, 46, 250, -99).replace('opacity="0"', 'opacity="1"', 1)
    g += '<path d="M0 1262 Q400 1230 1080 1270 V1920 H0 Z" fill="#0b2a2c"/><path d="M0 1330 Q500 1290 1080 1340 V1920 H0 Z" fill="#071c20"/>' + aksa(330, 1290, .76)
    g += '<rect x="40" y="1346" width="400" height="52" rx="26" fill="#08213d" opacity=".85"/><text x="240" y="1382" text-anchor="middle" font-size="29" font-weight="700" fill="#fff">Mescid-i Aksâ · Kudüs</text>'
    return g + dv.kisi(845, 2010, .95, DAYI, "dua", "mutlu", "kisi-dayi")


dv.KAPAK_GORSEL["mirac"] = kapak_mirac
dv.SAHNELER.update({"mrgok": s_mrgok, "mrhuzun": s_mrhuzun, "mrisik": s_mrisik, "mrayet": s_mrayet, "mrhadis": s_mrhadis, "mrelli": s_mrelli, "mrnamaz": s_mrnamaz, "mrumut": s_mrumut, "mrdua": s_mrdua, "mrson": s_mrson})
_k = lambda kt, a, d=9999: _kt(kt, a, d) - 3


def _a_ayet(p, kt, n):
    fps = dv.FPS; ks = p["metin"].split(); i0 = ks.index("Bir")
    p["_w"] = [round(p["kelime_t"][i] * fps) for i in range(i0, len(ks))]
    assert " ".join(AYET).replace("“", "").replace("”", "").split() == ks[i0:], "AYET METNİ SESLE AYNI DEĞİL"
    j = [i for i, w in enumerate(ks) if w == "Mescid-i"]
    return {"haram": round(p["kelime_t"][j[0]] * fps), "aksa": round(p["kelime_t"][j[1]] * fps)}


dv.ANIM_EK.update({
    "mrgok": lambda p, kt, n: {"k": _k(kt, p["k"]) if p.get("k") else 4},
    "mrhuzun": lambda p, kt, n: {"a": _k(kt, "eşi"), "b": _k(kt, "amcası"), "c": _k(kt, "taif")},
    "mrisik": lambda p, kt, n: {"davet": _k(kt, "huzuruna")},
    "mrayet": _a_ayet,
    "mrhadis": lambda p, kt, n: {"uc": _k(kt, "üç"), "bes": _k(kt, "beş"), "bakara": _k(kt, "bakara"), "mujde": _k(kt, "allah")},
    "mrelli": lambda p, kt, n: {"elli": _k(kt, "elli"), "bese": _k(kt, "beşe"), "sevap": round(p["kelime_t"][len(p["metin"].split()) - 4] * dv.FPS) - 3},
    "mrumut": lambda p, kt, n: {"dert": _k(kt, "derdi"), "hasta": _k(kt, "hastası"), "borc": _k(kt, "borcu"), "umut": _k(kt, "umudunu"), "zor": _k(kt, "en")},
    "mrdua": lambda p, kt, n: {"affet": _k(kt, "bizi"), "bagisla": round(p["kelime_t"][-4] * dv.FPS) - 3, "aci": round(p["kelime_t"][-2] * dv.FPS) - 3} if p.get("ayet") else {"tar": _k(kt, "tarla"), "sof": _k(kt, "sofra"), "has": _k(kt, "hasta"), "amin": _k(kt, "amin")},
})
dv.JS_EK += r"""
function mrHep(el,t){
  const E=x=>{x=Math.max(0,Math.min(1,x));return x*x*(3-2*x)};
  $$('.mryil',el).forEach(s=>s.setAttribute('opacity',(0.42+0.58*Math.abs(Math.sin(t*0.05+(+s.dataset.f)))).toFixed(2)));
  $$('.mrkay',el).forEach(s=>{ const q=((t+20)%130)/22; if(q<1){ s.setAttribute('transform',`translate(${(260+q*520).toFixed(0)} ${(90+q*215).toFixed(0)})`); s.setAttribute('opacity',(Math.sin(q*Math.PI)*.95).toFixed(2)); } else s.setAttribute('opacity','0'); });
  $$('.mralev',el).forEach(s=>{ const f=0.86+0.14*Math.sin(t*0.33+(+s.dataset.i)*2.1); let o=s.dataset.t===undefined?1:1-E((t-(+s.dataset.t))/16); if(s.dataset.on!==undefined) o=Math.max(o,E((t-(+s.dataset.on))/20)); s.setAttribute('opacity',(f*o).toFixed(2)); });
  $$('.mrisin',el).forEach(s=>s.setAttribute('opacity',(E((t-(+s.dataset.t))/34)*(0.88+0.12*Math.sin(t*0.09))).toFixed(2)));
  $$('.mrtoz',el).forEach(s=>{ const i=+s.dataset.i,q=((t*0.8+i*37)%150)/150,y=+s.dataset.y; s.setAttribute('cx',(+s.dataset.x+Math.sin(i*2.4+t*0.02)*(+s.dataset.w)*.42*(1-q*.6)).toFixed(1)); s.setAttribute('cy',(y-40-q*(y-160)).toFixed(1)); s.setAttribute('opacity',Math.sin(q*Math.PI).toFixed(2)); });
  $$('.mryol',el).forEach(s=>{ const L=s.getTotalLength(),q=E((t-(+s.dataset.t))/Math.max(1,(+s.dataset.t2)-(+s.dataset.t))); s.setAttribute('stroke-dasharray',`${(L*q).toFixed(1)} ${(L+60).toFixed(1)}`); s.style.visibility=q>0.002?'visible':'hidden'; });
  $$('.mrkel',el).forEach(s=>s.setAttribute('fill',t>=+s.dataset.t?'#fff8e1':'#7f97b0'));
  $$('.mrin',el).forEach(s=>{ const q=E((t-(+s.dataset.t))/18); s.setAttribute('opacity',q.toFixed(2)); s.setAttribute('transform',`translate(0 ${((1-q)*-150).toFixed(1)})`); });
  $$('.mrk50',el).forEach(s=>{ const a=E((t-(+s.dataset.t1))/6),b=E((t-(+s.dataset.t2))/18),c=E((t-(+s.dataset.t3))/14); let o=a; if(s.dataset.b==='0') o=a*(1-.88*b*(1-c)); s.setAttribute('opacity',o.toFixed(2)); s.firstElementChild.setAttribute('opacity',(0.6+0.25*Math.sin(t*.2+(+s.dataset.t1))).toFixed(2)); });
  $$('.mrsay',el).forEach(s=>s.setAttribute('opacity',(E((t-(+s.dataset.t))/8)*(1-E((t-(+s.dataset.t2)+4)/6))).toFixed(2)));
  $$('.mrsafak',el).forEach(s=>s.setAttribute('opacity',E((t-(+s.dataset.t))/70).toFixed(2)));
  $$('.mrgun',el).forEach(s=>{ const q=E((t-(+s.parentNode.dataset.t))/110); s.setAttribute('cy',(1230-q*230).toFixed(1)); });
  sallan(el,t); poplar(el,t);
}
['mrgok','mrhuzun','mrisik','mrayet','mrhadis','mrelli','mrnamaz','mrumut','mrdua','mrson'].forEach(k=>{ SAHNE[k]=mrHep; });
"""
