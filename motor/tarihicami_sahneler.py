"""Hayırlı Cumalar kapakları: Türkiye'nin tarihi camileri (kullanıcı isteği 29.12.2026: "kapakları aynı yapıyorsun… değişik cami örnekleri").
Her Cuma sıradaki cami; art arda aynı kapak YOK. Kapak görseli adları (kapak.gorsel):
  c_selimiye (Edirne)  c_sultanahmet (İstanbul)  c_bursaulu (Bursa)  c_suleymaniye (İstanbul)  c_ortakoy (İstanbul)
Ayırt edici özellikler DOĞRU çizilir: Selimiye tek dev kubbe, 4 eş minare (3'er şerefe) · Sultanahmet 6 minare (4'ü 3, 2'si 2 şerefeli)
· Bursa Ulu Cami çok kubbe (20), 2 minare · Süleymaniye 4 minare (kubbe yanındaki 2'si uzun ve 3, avlu ucundaki 2'si kısa ve 2 şerefeli)
· Ortaköy deniz kenarında tek kubbe, 2 ince minare (1'er şerefe).
sahne(ad, zemin) videonun arka planı olarak da kullanılabilir. Cami x 40-1040, tepe y ~680, taban y ~1290."""
import random
import dayi_video as dv

ALTIN = "#d9a637"
P = {  # açık taş, koyu taş, kubbe açık, kubbe koyu, pencere
    "selimiye": ("#f7e3bd", "#c79a62", "#a9b4b8", "#64757f", "#6b4524"),
    "sultanahmet": ("#eef1ee", "#a9b7bd", "#8fb0c4", "#4c7089", "#33506a"),
    "bursaulu": ("#f3e6cb", "#bfa67c", "#9fb3b0", "#5e7a78", "#5a4426"),
    "suleymaniye": ("#e9b98f", "#9b5a4a", "#a06a6a", "#5c3448", "#ffd98a"),
    "ortakoy": ("#dfe6f2", "#7c8db4", "#8fa3cf", "#3f5287", "#ffd98a"),
}


def _defs(ad):
    a, b, c, d, _ = P[ad]
    return (f'<defs><linearGradient id="tc_t_{ad}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'
            f'<radialGradient id="tc_k_{ad}" cx=".32" cy=".25" r=".95"><stop offset="0" stop-color="{c}"/><stop offset="1" stop-color="{d}"/></radialGradient></defs>')


class C:
    def __init__(s, ad): s.ad = ad; s.t = f"url(#tc_t_{ad})"; s.k = f"url(#tc_k_{ad})"; s.b = P[ad][1]; s.d = P[ad][3]; s.p = P[ad][4]

    def alem(s, x, y, b=20): return f'<path d="M{x} {y} v-{b}" stroke="{ALTIN}" stroke-width="{max(3,b*.16):.0f}"/><circle cx="{x}" cy="{y-b*.45:.0f}" r="{b*.17:.1f}" fill="{ALTIN}"/><path d="M{x-b*.2:.1f} {y-b*1.35:.1f} a{b*.24:.1f} {b*.24:.1f} 0 1 0 {b*.4:.1f} 0" stroke="{ALTIN}" stroke-width="{max(2.5,b*.12):.1f}" fill="none"/>'

    def kubbe(s, x, y, r, o=.82, alem=True):
        h = r * o
        kas = "".join(f'<path d="M{x} {y-h:.0f} Q{x+r*q*1.05:.0f} {y-h*.8:.0f} {x+r*q:.0f} {y}" stroke="{s.d}" stroke-width="2" fill="none" opacity=".45"/>' for q in (-.66, -.33, 0, .33, .66))
        return (s.alem(x, y - h + 2, max(16, r * .24)) if alem else "") + f'<path d="M{x-r} {y} C{x-r} {y-h*.72:.0f} {x-r*.52:.0f} {y-h:.0f} {x} {y-h:.0f} C{x+r*.52:.0f} {y-h:.0f} {x+r} {y-h*.72:.0f} {x+r} {y} Z" fill="{s.k}"/>' + kas

    def kasnak(s, x, y, r, h, n):
        """kubbe altındaki pencereli halka"""
        a = 2 * r / n
        return f'<rect x="{x-r}" y="{y}" width="{2*r}" height="{h}" fill="{s.t}"/>' + "".join(f'<path d="M{x-r+a*(k+.28):.1f} {y+h} v-{h*.5:.1f} a{a*.22:.1f} {a*.22:.1f} 0 0 1 {a*.44:.1f} 0 v{h*.5:.1f} Z" fill="{s.p}"/>' for k in range(n)) + f'<rect x="{x-r-5}" y="{y-5}" width="{2*r+10}" height="8" fill="{s.b}"/>'

    def pencere(s, x, y, w, h): return f'<path d="M{x-w/2} {y} v-{h-w/2} a{w/2} {w/2} 0 0 1 {w} 0 v{h-w/2} Z" fill="{s.p}"/>'

    def kemer(s, x, y, w, h, n=0):
        g = f'<path d="M{x-w/2} {y} v-{h-w*.55:.0f} q0 -{w*.2:.0f} {w/2} -{w*.55:.0f} q{w/2} {w*.35:.0f} {w/2} {w*.55:.0f} v{h-w*.55:.0f} Z" fill="{s.b}" opacity=".55"/>'
        return g

    def minare(s, x, yb, yt, w, ser):
        """yt külahın ucu. ser: şerefe sayısı"""
        H = yb - yt; kul = H * .17; g = s.alem(x, yt + 3, max(14, w * .9))
        g += f'<path d="M{x-w*.46:.1f} {yt+kul:.0f} L{x} {yt} L{x+w*.46:.1f} {yt+kul:.0f} Z" fill="{s.k}"/>'
        g += f'<path d="M{x-w*.4:.1f} {yt+kul:.0f} H{x+w*.4:.1f} L{x+w*.5:.1f} {yb} H{x-w*.5:.1f} Z" fill="{s.t}"/>'
        for k in range(ser):
            y = yt + kul + H * (.09 + k * .135)
            g += f'<path d="M{x-w*.82:.1f} {y:.0f} h{w*1.64:.1f} v7 l-{w*.34:.1f} 15 h-{w*.96:.1f} l-{w*.34:.1f} -15 Z" fill="{s.b}"/><rect x="{x-w*.82:.1f}" y="{y-9:.0f}" width="{w*1.64:.1f}" height="10" fill="{s.t}"/>'
        return g + f'<rect x="{x-w*.8:.1f}" y="{yb-H*.12:.0f}" width="{w*1.6:.1f}" height="{H*.12:.0f}" fill="{s.t}"/><rect x="{x-w*.9:.1f}" y="{yb-H*.12-5:.0f}" width="{w*1.8:.1f}" height="8" fill="{s.b}"/>'

    def duvar(s, x, y, w, h, n=0, ph=.5, pw=.4, sac=True):
        a = w / max(1, n)
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{s.t}"/>' + (f'<rect x="{x-6}" y="{y-6}" width="{w+12}" height="10" fill="{s.b}"/>' if sac else "") + "".join(s.pencere(x + a * (k + .5), y + h * (.5 + ph / 2), a * pw, h * ph) for k in range(n))

    def revak(s, x, y, w, h, n):
        """kubbecikli son cemaat yeri; y = taban"""
        a = w / n
        return "".join(s.kubbe(x + a * (k + .5), y - h, a * .44, .7, False) for k in range(n)) + f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="{s.t}"/><rect x="{x-6}" y="{y-h-4}" width="{w+12}" height="9" fill="{s.b}"/>' + "".join(f'<path d="M{x+a*(k+.14):.1f} {y} v-{h*.45:.0f} q0 -{h*.2:.0f} {a*.36:.1f} -{h*.32:.0f} q{a*.36:.1f} {h*.12:.0f} {a*.36:.1f} {h*.32:.0f} v{h*.45:.0f} Z" fill="{s.p}" opacity=".82"/>' for k in range(n))

    def kapi(s, x, y, w, h): return f'<rect x="{x-w/2}" y="{y-h}" width="{w}" height="{h}" fill="{s.t}"/><rect x="{x-w/2-6}" y="{y-h-5}" width="{w+12}" height="10" fill="{s.b}"/><path d="M{x-w*.28:.0f} {y} v-{h*.5:.0f} q0 -{h*.12:.0f} {w*.28:.0f} -{h*.26:.0f} q{w*.28:.0f} {h*.14:.0f} {w*.28:.0f} {h*.26:.0f} v{h*.5:.0f} Z" fill="{s.p}"/>'


def selimiye(Y=1290):
    c = C("selimiye"); x = 500
    g = c.minare(x - 322, Y, 690, 30, 3) + c.minare(x + 322, Y, 690, 30, 3) + c.minare(x - 236, Y - 40, 712, 26, 3) + c.minare(x + 236, Y - 40, 712, 26, 3)
    g += c.kubbe(x, 990, 182, .84) + c.kasnak(x, 986, 186, 46, 14)
    g += "".join(f'<rect x="{x+dx-13}" y="968" width="26" height="82" fill="{c.t}"/>' + c.kubbe(x + dx, 970, 16, .95, False) for dx in (-204, -112, 112, 204))
    g += c.duvar(x - 226, 1036, 452, 66, 0) + c.kubbe(x - 186, 1040, 40, .8, False) + c.kubbe(x + 186, 1040, 40, .8, False)
    g += f'<path d="M{x-96} 1102 A96 78 0 0 1 {x+96} 1102 Z" fill="{c.b}"/><path d="M{x-84} 1102 A84 66 0 0 1 {x+84} 1102 Z" fill="{c.t}"/>' + "".join(c.pencere(x + k * 34, 1098, 17, [48, 40, 26][abs(k)]) for k in range(-2, 3))
    g += c.duvar(x - 266, 1102, 532, 96, 9, .55, .34) + c.revak(x - 300, Y, 600, 96, 7) + c.kapi(x, Y, 96, 132)
    return _defs("selimiye") + g


def sultanahmet(Y=1290):
    c = C("sultanahmet"); x = 505
    g = c.minare(x - 212, Y - 50, 730, 23, 3) + c.minare(x + 212, Y - 50, 730, 23, 3)            # arka köşeler
    g += c.kubbe(x, 930, 122, .84) + c.kasnak(x, 926, 124, 30, 12)
    g += c.kubbe(x - 122, 1010, 74, .82, False) + c.kubbe(x + 122, 1010, 74, .82, False) + c.kubbe(x, 1024, 128, .62, False) + c.kasnak(x, 1020, 130, 26, 12)
    g += c.kubbe(x - 178, 1064, 44, .8) + c.kubbe(x + 178, 1064, 44, .8)
    g += c.duvar(x - 226, 1044, 452, 26, 0) + c.kubbe(x - 74, 1100, 58, .7, False) + c.kubbe(x + 74, 1100, 58, .7, False) + c.kubbe(x, 1100, 58, .7, False)
    g += c.kubbe(x - 152, 1100, 44, .7, False) + c.kubbe(x + 152, 1100, 44, .7, False) + c.duvar(x - 244, 1096, 488, 100, 11, .55, .36)
    g += c.minare(x - 292, Y, 706, 27, 3) + c.minare(x + 292, Y, 706, 27, 3)                       # ön köşeler
    g += c.revak(x - 392, Y, 784, 92, 11) + c.kapi(x, Y, 92, 128)
    g += c.minare(x - 410, Y, 800, 25, 2) + c.minare(x + 410, Y, 800, 25, 2)                       # avlu ucu: 2 şerefeli
    return _defs("sultanahmet") + g


def bursaulu(Y=1290):
    c = C("bursaulu"); x = 480; g = ""
    for sira, (yy, r, n, dx) in enumerate(((1010, 46, 5, 118), (1036, 50, 5, 126), (1066, 55, 5, 134), (1100, 60, 5, 142))):   # 4 sıra x 5 = 20 kubbe
        for k in range(n): g += c.kubbe(x + (k - 2) * dx, yy, r, .86, sira == 3 or sira == 0) + f'<rect x="{x+(k-2)*dx-r}" y="{yy-3}" width="{2*r}" height="20" fill="{c.t}"/>'
    g += c.duvar(x - 366, 1112, 732, Y - 1112, 0)
    a = 732 / 7
    for k in range(7):
        kx = x - 366 + a * (k + .5)
        g += f'<path d="M{kx-a*.4:.0f} {Y} V1172 q0 -20 {a*.4:.0f} -44 q{a*.4:.0f} 24 {a*.4:.0f} 44 V{Y} Z" fill="{c.b}" opacity=".5"/>' + c.pencere(kx - 16, 1206, 17, 34) + c.pencere(kx + 16, 1206, 17, 34) + (c.pencere(kx - 18, 1268, 22, 44) + c.pencere(kx + 18, 1268, 22, 44) if k != 3 else "")
    g += c.kapi(x, Y, 118, 164)
    for sx in (-398, 398): g += c.minare(x + sx, Y, 720, 46, 1)
    return _defs("bursaulu") + g


def suleymaniye(Y=1250):
    c = C("suleymaniye"); x = 520
    # yandan görünüş: solda avlu (kısa minareler), sağda ana kubbe
    g = c.minare(x - 170, Y - 24, 690, 28, 3) + c.kubbe(x + 60, 948, 146, .84) + c.kasnak(x + 60, 944, 148, 38, 14)
    g += c.kubbe(x - 82, 1034, 70, .8, False) + c.kubbe(x + 202, 1034, 70, .8, False)
    g += f'<path d="M{x-62} 1100 L{x-44} 1000 H{x+164} L{x+182} 1100 Z" fill="{c.t}"/><path d="M{x-28} 1100 A88 88 0 0 1 {x+148} 1100 Z" fill="{c.b}"/>' + "".join(c.pencere(x + 60 + k * 30, 1098, 15, [66, 58, 38][abs(k)]) for k in range(-2, 3))
    g += "".join(c.kubbe(x + dx, 1108, 34, .8, False) for dx in (-120, -46, 60, 166, 240)) + c.duvar(x - 164, 1100, 448, Y - 1100, 10, .3, .34)
    g += "".join(c.pencere(x - 164 + 44.8 * (k + .5), Y - 6, 20, 48) for k in range(10))
    g += c.minare(x + 296, Y, 690, 30, 3)
    g += c.revak(x - 440, Y, 276, 84, 6) + c.minare(x - 440, Y, 832, 25, 2) + c.minare(x - 286, Y - 18, 846, 22, 2) + f'<rect x="{x-320}" y="{Y-84}" width="80" height="60" fill="{c.t}"/>'
    return _defs("suleymaniye") + g


def ortakoy(Y=1270):
    c = C("ortakoy"); x = 400
    g = c.minare(x - 152, Y - 60, 700, 22, 1) + c.minare(x + 152, Y - 60, 700, 22, 1)
    g += c.kubbe(x, 922, 116, .92) + c.kasnak(x, 918, 118, 26, 12)
    g += "".join(f'<rect x="{x+dx-17}" y="904" width="34" height="150" fill="{c.t}"/><rect x="{x+dx-22}" y="900" width="44" height="9" fill="{c.b}"/>' + c.kubbe(x + dx, 902, 17, 1.0, True) for dx in (-128, 128))
    g += f'<path d="M{x-112} 990 V960 A112 60 0 0 1 {x+112} 960 V990 Z" fill="{c.t}"/>' + c.duvar(x - 118, 970, 236, Y - 970, 0, sac=False)
    g += "".join(c.pencere(x + k * 72, 1090, 44, 112) + c.pencere(x + k * 72, 1212, 44, 88) for k in (-1, 0, 1)) + f'<rect x="{x-128}" y="1100" width="256" height="9" fill="{c.b}"/>'
    g += c.duvar(x - 210, 1096, 92, Y - 1096, 2, .5, .42) + c.duvar(x + 118, 1096, 92, Y - 1096, 2, .5, .42)
    g += f'<path d="M{x-330} {Y} H{x+330} V{Y+30} H{x-330} Z" fill="{c.b}"/><path d="M{x-330} {Y} H{x+330}" stroke="{P["ortakoy"][0]}" stroke-width="6"/>'
    return _defs("ortakoy") + g


def _gok(kim, *ren): return f'<defs><linearGradient id="tc_g_{kim}" x1="0" y1="0" x2="0" y2="1">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in ren) + f'</linearGradient><radialGradient id="tc_i_{kim}"><stop offset="0" stop-color="#fff6cf" stop-opacity=".95"/><stop offset=".35" stop-color="#ffe49a" stop-opacity=".5"/><stop offset="1" stop-color="#ffe49a" stop-opacity="0"/></radialGradient></defs><rect width="1080" height="1920" fill="url(#tc_g_{kim})"/>'


def _bul(x, y, s, c="#fff", o=.85): return f'<g transform="translate({x} {y}) scale({s})" fill="{c}" opacity="{o}"><ellipse rx="90" ry="30"/><ellipse cx="-52" cy="8" rx="60" ry="22"/><ellipse cx="56" cy="6" rx="64" ry="24"/><ellipse cx="8" cy="-22" rx="54" ry="30"/></g>'


def _kus(pts, c="#3b2a1c"): return "".join(f'<path d="M{x-14*s:.0f} {y-6*s:.0f} Q{x-6*s:.0f} {y-14*s:.0f} {x} {y} Q{x+6*s:.0f} {y-14*s:.0f} {x+14*s:.0f} {y-6*s:.0f}" stroke="{c}" stroke-width="{4*s:.1f}" fill="none" stroke-linecap="round"/>' for x, y, s in pts)


def _selvi(x, y, h, c): return f'<path d="M{x} {y} C{x-h*.16:.0f} {y-h*.3:.0f} {x-h*.08:.0f} {y-h*.8:.0f} {x} {y-h} C{x+h*.08:.0f} {y-h*.8:.0f} {x+h*.16:.0f} {y-h*.3:.0f} {x} {y} Z" fill="{c}"/>'


def _lale(x, y, s, c): return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V-70" stroke="#2e7d32" stroke-width="8"/><path d="M0 -10 Q-34 -30 -30 -64 Q-8 -44 0 -10 Q8 -44 30 -58 Q30 -26 0 -10 Z" fill="#43a047"/><path d="M-22 -96 Q-26 -70 0 -64 Q26 -70 22 -96 L11 -82 L0 -102 L-11 -82 Z" fill="{c}"/></g>'


def sahne(ad):
    rnd = random.Random(7)
    if ad == "selimiye":      # altın şafak
        g = _gok("s", (0, "#7b3f12"), (.36, "#e08a35"), (.56, "#ffd58a"), (.67, "#fff0cc")) + '<circle cx="500" cy="960" r="430" fill="url(#tc_i_s)"/>' + _bul(140, 800, .5, "#fff0d0", .6) + _kus([(880, 780, 1.2), (930, 745, .9), (850, 720, .8), (965, 800, .7)], "#6b4524")
        g += selimiye() + '<rect y="1290" width="1080" height="630" fill="#8a5a2c"/><path d="M0 1290 H1080 V1330 Q540 1300 0 1330 Z" fill="#a9763f"/>' + "".join(f'<path d="M540 1290 L{540+(i-6)*220} 1920" stroke="#6f4520" stroke-width="3" opacity=".5"/>' for i in range(13)) + "".join(f'<path d="M0 {1322+k*k*13} H1080" stroke="#6f4520" stroke-width="3" opacity=".45"/>' for k in range(1, 7))
        return g + _selvi(46, 1300, 210, "#5d5a1f") + _selvi(1030, 1300, 230, "#5d5a1f")
    if ad == "sultanahmet":   # parlak turkuaz gündüz, laleler
        g = _gok("a", (0, "#0b6f8c"), (.4, "#38b0cf"), (.66, "#c9f0f4")) + '<circle cx="860" cy="730" r="230" fill="url(#tc_i_a)"/>' + _bul(150, 760, .6) + _bul(560, 690, .45) + _bul(990, 900, .5) + _kus([(330, 720, 1), (375, 690, .8)], "#1d4a5c")
        g += sultanahmet() + '<rect y="1288" width="1080" height="640" fill="#4c9a4a"/><path d="M0 1288 H1080 V1330 Q500 1300 0 1340 Z" fill="#7cc06a"/><path d="M470 1288 H540 L760 1920 H250 Z" fill="#eadfc6"/>'
        ren = ("#e53935", "#fdd835", "#ec407a", "#ff7043", "#fff")
        for r_ in range(5):
            for k in range(9 + r_):
                xx = 30 + k * (120 - r_ * 5) + (r_ % 2) * 50 + rnd.randint(-10, 10); yy = 1390 + r_ * 112
                if not (470 - (yy - 1288) * .35 - 46 < xx < 540 + (yy - 1288) * .35 + 46): g += _lale(xx, yy, .5 + r_ * .15, ren[(r_ + k) % 5])
        return g
    if ad == "bursaulu":      # yeşil Bursa, karlı Uludağ
        g = _gok("b", (0, "#1d5b8f"), (.42, "#7fc0e6"), (.62, "#e6f6fb")) + _bul(700, 720, .5) + '<path d="M-20 1130 L150 900 L250 960 L420 780 L540 880 L660 800 L840 950 L930 890 L1100 1080 V1300 H-20 Z" fill="#6f93ad"/><path d="M420 780 L540 880 L660 800 L760 884 L700 900 L650 870 L590 930 L520 905 L460 935 L400 860 L350 900 L330 870 Z M150 900 L210 938 L170 965 L120 958 Z M930 890 L990 950 L930 960 L880 926 Z" fill="#fff"/>'
        g += '<path d="M-20 1200 Q250 1080 540 1150 Q820 1080 1100 1190 V1300 H-20 Z" fill="#3f7d4b"/>' + bursaulu() + '<rect y="1288" width="1080" height="640" fill="#c9b48c"/><path d="M0 1288 H1080 V1326 Q540 1304 0 1326 Z" fill="#e4d3ae"/>'
        g += "".join(f'<path d="M0 {1322+k*k*14} H1080" stroke="#a48d62" stroke-width="3" opacity=".55"/>' for k in range(1, 7)) + "".join(f'<path d="M540 1290 L{540+(i-6)*220} 1920" stroke="#a48d62" stroke-width="3" opacity=".5"/>' for i in range(13))
        for x_ in (28, 1010, 1056): g += _selvi(x_, 1300, 240 if x_ != 1056 else 180, "#2f5f34")
        return g
    if ad == "suleymaniye":   # tepede, mor-turuncu akşam, Haliç
        g = _gok("u", (0, "#2b1238"), (.38, "#7a2c55"), (.53, "#e56a4e"), (.64, "#ffc27a")) + '<circle cx="180" cy="1010" r="300" fill="url(#tc_i_u)"/><circle cx="180" cy="1010" r="64" fill="#fff0c0"/>' + "".join(f'<rect x="{x_}" y="{y_}" width="{w_}" height="9" rx="4" fill="#ffb27a" opacity=".5"/>' for x_, y_, w_ in ((60, 800, 230), (700, 760, 280), (560, 830, 170), (840, 900, 200)))
        g += '<path d="M-20 1330 Q160 1255 420 1245 H880 Q1010 1255 1100 1300 V1460 H-20 Z" fill="#4a2540"/>' + suleymaniye()
        for k in range(26):   # yamaçta evler
            x_ = -10 + k * 43; y_ = 1296 + (k * 37) % 70 + (40 if k % 2 else 0); w_ = 50 + (k * 13) % 26; hh = 60 + (k * 29) % 40
            g += f'<rect x="{x_}" y="{y_}" width="{w_}" height="{hh+80}" fill="{["#5b2f4b","#6d3a50","#4d2843"][k%3]}"/><path d="M{x_-6} {y_} L{x_+w_/2} {y_-24} L{x_+w_+6} {y_} Z" fill="#8a3f45"/>' + "".join(f'<rect x="{x_+9+q*21}" y="{y_+18}" width="11" height="16" fill="#ffd98a" opacity="{.95 if (k+q)%3 else .3}"/>' for q in range(2))
        g += '<rect y="1475" width="1080" height="450" fill="#3a2350"/>' + "".join(f'<rect x="{rnd.randint(-20,1000)}" y="{1490+k*13}" width="{rnd.randint(50,190)}" height="5" rx="2" fill="#ff9d6b" opacity="{rnd.uniform(.25,.7):.2f}"/>' for k in range(32))
        return g + _kus([(610, 760, 1.1), (660, 735, .8), (690, 775, .7)], "#2b1238")
    # ortakoy: mehtaplı gece, Boğaz ve köprü
    g = _gok("o", (0, "#050b2b"), (.45, "#1a2c6b"), (.66, "#4f68b5")) + "".join(f'<circle cx="{rnd.randint(10,1070)}" cy="{rnd.randint(660,1000)}" r="{rnd.choice((2,3,4))}" fill="#fff" opacity="{rnd.uniform(.4,1):.2f}"/>' for _ in range(60))
    g += '<circle cx="850" cy="790" r="220" fill="url(#tc_i_o)" opacity=".7"/><mask id="tc_ay"><rect width="1080" height="1920" fill="#fff"/><circle cx="880" cy="772" r="60" fill="#000"/></mask><circle cx="850" cy="790" r="72" fill="#fff3c4" mask="url(#tc_ay)"/>'
    g += '<path d="M-20 1290 V1200 Q200 1160 420 1190 Q700 1130 1100 1180 V1290 Z" fill="#16235a"/><path d="M-20 1150 Q200 1128 1100 1128" stroke="#93a5e0" stroke-width="9" fill="none"/><path d="M640 1290 V950 M676 1290 V950 M636 1010 H680 M636 1080 H680" stroke="#93a5e0" stroke-width="11"/><path d="M-20 1100 Q360 1150 658 954 Q820 1110 1100 1112" stroke="#93a5e0" stroke-width="6" fill="none"/>' + "".join(f'<path d="M{x_} {y1} V1130" stroke="#93a5e0" stroke-width="3" opacity=".8"/>' for x_, y1 in ((560, 1012), (600, 990), (720, 1010), (770, 1048), (820, 1076), (880, 1096), (950, 1106), (1020, 1110)))
    g += '<rect y="1286" width="1080" height="640" fill="#101c4d"/>' + ortakoy() + '<rect y="1300" width="1080" height="630" fill="#101c4d"/>'
    g += '<g transform="translate(0 2570) scale(1 -1)" opacity=".16"><path d="M282 1270 V970 A118 118 0 0 1 518 970 V1270 Z" fill="#dfe6f2"/></g>'
    return g + "".join(f'<rect x="{rnd.randint(-20,1000)}" y="{1318+k*15}" width="{rnd.randint(50,210)}" height="5" rx="2" fill="{rnd.choice(("#ffe49a","#93a5e0","#93a5e0"))}" opacity="{rnd.uniform(.25,.75):.2f}"/>' for k in range(38))


AD = {"selimiye": "Selimiye Camii · Edirne", "sultanahmet": "Sultanahmet Camii · İstanbul", "bursaulu": "Ulu Cami · Bursa", "suleymaniye": "Süleymaniye Camii · İstanbul", "ortakoy": "Ortaköy Camii · İstanbul"}
POZ = {"selimiye": "dua", "sultanahmet": "salla", "bursaulu": "duz", "suleymaniye": "dua", "ortakoy": "bel"}


def _kapak(ad):
    def f(p):
        et = AD[ad]; w = len(et) * 17 + 50
        return (sahne(ad) + dv.kisi(800, 2010, .95, p.get("tip", "kasketli"), p.get("poz", POZ[ad]), "mutlu", "kisi-dayi")
                + f'<rect x="40" y="1346" width="{w}" height="52" rx="26" fill="#10231a" opacity=".72"/><text x="{40+w/2:.0f}" y="1382" text-anchor="middle" font-size="29" font-weight="700" fill="#fff">{et}</text>')
    return f


for _a in AD: dv.KAPAK_GORSEL["c_" + _a] = _kapak(_a)
