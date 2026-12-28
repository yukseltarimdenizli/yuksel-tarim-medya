"""YILBAŞI ÖZEL — "Yılın son gecesi ışık hâlâ yanıyor" (31.12.2026; numarasız, kullanıcı kararı 28.12.2026; firma tanıtımı + genel yıl sonu kampanyası).
  ybdis/ybkapi  karlı gece, ışıkları yanan bayi önü (Dayı sorar / Usta çağırır)     ybic   dükkânın içi: soba, semaver, çay; üstte hap
  ybyol         4 GERÇEK teslimat fotoğrafı (site referansları)                      ybfirma işyeri fotoğrafları + ürün grupları, "2009'dan beri"
  ybsaat        23:58    ybkampanya  "KAMPANYA BİTMİYOR!"    ybkart  5 yıl kredi (sıfır) · taksit · gönderim
  ybpulluk      emektar pulluk (mod: soru|takas|yasli)       ybgeri  birlikte 3-2-1 → 2027 + havai fişek   ybdilek, ybson
Fiyat ya da belirli kampanya YOK. Kar yağar ama titreme/nefes YOK. İçerik y <= 1270. Fotoğraflar: dayi_ses/yilbasi2027/foto.
"""
import os
import dayi_video as dv
import dayi, arka, cizim
from toprak_sahneler import pop, hap, zemin_krem, _kt, tik
from marka_sahneler import bayi_arka, _uri, TELEFON, SITE
from kahve_sahneler import kahve_ic, masa, cay
from cks_sahneler import takvim

U = "<!--UST-->"
YESIL, KIRMIZI, KOYU, ALTIN = "#2F5737", "#c62828", "#14281A", "#E2B654"
DAYI, USTA = "kasketli_palto", "genc_mont"
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "dayi_ses", "yilbasi2027", "foto")


def T(x, y, s, fs, renk=KOYU, a="middle", w=900, ek=""):
    return f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{fs}" font-weight="{w}" fill="{renk}" {ek}>{s}</text>'


def isiklar(x1, x2, y, n=14, sark=26):
    R = ["#ffd54f", "#ef5350", "#66bb6a", "#42a5f5"]; g = f'<path d="M{x1} {y} ' + " ".join(f'Q{x1+(x2-x1)*(k+.5)/4:.0f} {y+sark*2} {x1+(x2-x1)*(k+1)/4:.0f} {y}' for k in range(4)) + '" stroke="#263238" stroke-width="5" fill="none"/>'
    for i in range(n):
        q = (i + .5) / n; f = (q * 4) % 1; yy = y + sark * 4 * f * (1 - f); g += f'<circle class="ybis" data-i="{i}" cx="{x1+(x2-x1)*q:.0f}" cy="{yy+10:.0f}" r="11" fill="{R[i%4]}"/>'
    return g


def gece_bayi(kapi=False):
    g = bayi_arka()
    g += '<rect width="1080" height="1920" fill="#0a1238" opacity=".70"/>'
    g += "".join(f'<circle cx="{(i*197)%1080}" cy="{30+(i*83)%470}" r="{1.6+i%3}" fill="#fff" opacity=".85"/>' for i in range(46))
    g += '<circle cx="930" cy="330" r="150" fill="#fff6d0" opacity=".12"/><circle cx="930" cy="330" r="62" fill="#fff3c4"/><circle cx="908" cy="316" r="11" fill="#eadca0"/><circle cx="948" cy="350" r="8" fill="#eadca0"/>'
    g += '<defs><radialGradient id="yb_i" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffd76a" stop-opacity=".75"/><stop offset="1" stop-color="#ffd76a" stop-opacity="0"/></radialGradient></defs>'
    for x in (110, 300, 780):
        g += f'<ellipse cx="{x+75}" cy="900" rx="190" ry="210" fill="url(#yb_i)"/>'
    for x in (110, 300, 780):
        g += f'<rect x="{x}" y="800" width="150" height="200" rx="6" fill="#ffdf7e" stroke="#fff" stroke-width="8"/><path d="M{x+75} 800 V1000 M{x} 890 H{x+150}" stroke="#fff" stroke-width="5"/>'
    if kapi:
        g += '<rect x="520" y="790" width="200" height="240" fill="#ffe28a"/><path d="M520 1030 L400 1290 H840 L720 1030 Z" fill="#ffe28a" opacity=".35"/><rect x="520" y="790" width="200" height="34" fill="#7b8790"/>'
    # ışıklı tabela
    g += ('<ellipse cx="540" cy="665" rx="600" ry="190" fill="url(#yb_i)" opacity=".7"/><rect x="60" y="560" width="960" height="210" rx="22" fill="#2F5737" stroke="#FFD54F" stroke-width="12"/>'
          '<circle cx="190" cy="665" r="78" fill="#F7F1E3" stroke="#E2B654" stroke-width="6"/><image href="LOGO" x="122" y="597" width="136" height="136"/>'
          '<text x="640" y="652" text-anchor="middle" textLength="700" lengthAdjust="spacingAndGlyphs" font-size="66" font-weight="900" fill="#fff" letter-spacing="2">YÜKSEL TARIM DENİZLİ</text>'
          '<text x="640" y="724" text-anchor="middle" textLength="700" lengthAdjust="spacingAndGlyphs" font-size="35" font-weight="800" fill="#FFD54F" letter-spacing="2">TARIM MAKİNELERİ · LS TRACTOR YETKİLİ BAYİİ</text>'
          '<path d="M52 566 Q60 536 120 542 Q200 526 300 540 Q430 526 560 540 Q700 526 830 540 Q940 526 1000 542 Q1034 540 1028 566 Z" fill="#f4f8fb"/>')
    g += isiklar(60, 1020, 776)
    # kar örtüsü
    g += ('<path d="M0 1130 Q200 1096 420 1124 T820 1118 T1080 1126 V1920 H0 Z" fill="#dfe9f5" opacity=".92"/>'
          + "".join(f'<ellipse cx="{(k*149)%1080}" cy="{1180+(k*71)%640}" rx="{60+k%4*24}" ry="{9+k%3*4}" fill="#bccfe4" opacity=".7"/>' for k in range(16)))
    return g


def havai():
    return '<g class="ybhav"></g>'


def semaver(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="4" rx="86" ry="14" fill="#000" opacity=".2"/><path d="M-60 0 H60 L46 -34 H-46 Z" fill="#8d6a1f"/>'
            '<path d="M-74 -170 Q-84 -60 -44 -34 H44 Q84 -60 74 -170 Z" fill="#d9a63a" stroke="#8d6a1f" stroke-width="5"/><path d="M-50 -160 Q-58 -80 -30 -50" stroke="#fff3c4" stroke-width="10" fill="none" stroke-linecap="round" opacity=".8"/>'
            '<rect x="-82" y="-188" width="164" height="24" rx="10" fill="#b8860b"/><path d="M-40 -188 Q0 -226 40 -188 Z" fill="#d9a63a" stroke="#8d6a1f" stroke-width="4"/>'
            '<ellipse cx="0" cy="-246" rx="44" ry="34" fill="#f4f4f4" stroke="#90a4ae" stroke-width="5"/><path d="M42 -256 q30 -6 34 -28" stroke="#f4f4f4" stroke-width="13" fill="none"/><path d="M42 -256 q30 -6 34 -28" stroke="#90a4ae" stroke-width="3" fill="none"/><circle cx="0" cy="-284" r="8" fill="#90a4ae"/>'
            '<path d="M-74 -130 q-40 0 -34 34 M74 -130 q40 0 34 34" stroke="#8d6a1f" stroke-width="11" fill="none"/><path d="M0 -70 V-44 M-14 -76 H14" stroke="#5d4037" stroke-width="10" stroke-linecap="round"/>'
            '<g class="ybbu" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round" opacity=".6"><path d="M-14 -300 q-14 -26 0 -48 q14 -24 0 -46"/><path d="M16 -300 q14 -26 0 -48 q-14 -24 0 -46"/></g></g>')


def ic(poz_d="bel", poz_u="bel", ifade_d="mutlu"):
    g = kahve_ic()
    i = g.index('<circle cx="470" cy="300" r="82"'); j = g.index('<rect x="380" y="430"'); g = g[:i] + g[j:]  # duvar saati yok (üst yazının altında kalıyordu)
    g = g.replace('<stop offset="0" stop-color="#3c3f78"/><stop offset=".55" stop-color="#b46a86"/><stop offset="1" stop-color="#f3a86b"/>', '<stop offset="0" stop-color="#0b1338"/><stop offset="1" stop-color="#2c3a78"/>')
    g = g.replace('<circle cx="900" cy="640" r="40" fill="#ffd38a" opacity=".85"/>', '<circle cx="905" cy="410" r="30" fill="#fff3c4"/>').replace('V750 H700 Z" fill="#4b3a5a"/>', 'V750 H700 Z" fill="#dfe9f5"/>')
    g += '<rect x="380" y="430" width="190" height="140" fill="#6d4426"/><rect x="394" y="444" width="162" height="112" fill="#F7F1E3"/><image href="LOGO" x="425" y="450" width="100" height="100"/>'
    g += '<g transform="translate(618 500) scale(.24)">' + takvim("31", "ARALIK", "2026", daire=False) + '</g>'
    g += isiklar(0, 1080, 78, 18, 30)
    g += "".join(f'<circle class="ybkc" data-i="{i}" cx="0" cy="0" r="{4+i%3*2}" fill="#fff"/>' for i in range(14))
    g += dv.kisi(290, 1800, .9, DAYI, poz_d, ifade_d, "kisi-dayi") + dv.kisi(800, 1810, .9, USTA, poz_u, "mutlu", "kisi-usta")
    return g + masa(True, True, False) + semaver(540, 1700, 1.0)


def ikili(poz_d="bel", poz_u="bel", ifade_d="mutlu"):
    return dv.kisi(170, 2010, .9, DAYI, poz_d, ifade_d, "kisi-dayi") + dv.kisi(910, 2020, .92, USTA, poz_u, "mutlu", "kisi-usta")


# ------------------------------------------------------------------ sahneler
def s_ybdis(p):
    A = p.get("_a", {})
    g = gece_bayi() + '<g class="kar"></g>' + dv.kisi(330, 2030, 1.2, DAYI, "salla", "endise", "kisi-dayi")
    g += U + '<g class="balon" data-x="540" data-y="380">' + dayi.balon(90, 210, 900, 250, ["Yılın son gecesi,", "[hâlâ dükkândasın!] 🤔"], 330, 548, 62) + '</g>'
    return g, (480, 900, 1.0, 1.06)


def s_ybkapi(p):
    g = gece_bayi(True) + '<g class="kar"></g>' + dv.kisi(240, 2030, 1.05, DAYI, "bel", "mutlu", "kisi-dayi") + dv.kisi(790, 2030, 1.14, USTA, "salla", "mutlu", "kisi-usta")
    g += U + '<g class="balon" data-x="560" data-y="380">' + dayi.balon(170, 210, 800, 250, ["Gel Dayı gel,", "[çay taze!] ☕"], 790, 548, 70) + '</g>'
    return g, (560, 900, 1.0, 1.06)


def s_ybic(p):
    A = p.get("_a", {})
    g = ic(p.get("poz_d", "bel"), p.get("poz_u", "bel"), p.get("ifade", "mutlu"))
    g += U + pop(hap(540, 262, p["hap"], p.get("renk", KOYU), p.get("yazi", "#FFD54F"), p.get("fs", 54)), A.get("hap", 6), 540, 262)
    return g, (540, 960, 1.0, 1.04)


def foto_kart(cid, x, y, w, h, foto, ad, renk="#1565c0", rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot})"><rect x="{-w/2-12}" y="{-h/2-12}" width="{w+24}" height="{h+92}" rx="18" fill="#fff" filter="url(#golge)"/>'
            f'<clipPath id="{cid}"><rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="10"/></clipPath><image href="{_uri(os.path.join(F, foto))}" x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid slice" clip-path="url(#{cid})"/>'
            f'<rect x="{-w/2}" y="{h/2+10}" width="{w}" height="60" rx="12" fill="{renk}"/>' + T(0, h / 2 + 54, ad, 38, "#fff") + '</g>')


def s_ybyol(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += U + dv.baslik("🚚 KAPI KAPI GİTTİK", YESIL)
    for cid, x, y, f, ad, k, r, rot in [("yb1", 285, 530, "acipayam.jpg", "ACIPAYAM", "a1", "#1565c0", -2), ("yb2", 795, 530, "elmali.jpg", "ELMALI", "a2", "#1565c0", 2),
                                        ("yb3", 285, 985, "datca.jpg", "DATÇA", "a3", "#1565c0", 2), ("yb4", 795, 985, "turkmenistan.jpg", "TÜRKMENİSTAN!", "a4", KIRMIZI, -2)]:
        g += pop(foto_kart(cid, x, y, 440, 330, f, ad, r, rot), A.get(k, 9999), x, y)
    return g, (540, 900, 1.0, 1.02)


def s_ybfirma(p):
    A = p.get("_a", {})
    g = zemin_krem()
    fs = [("saha.jpg", "s0"), ("traktor.jpg", "s1"), ("sevkiyat.jpg", "s2"), ("saha2.jpg", "s3")]
    g += U + '<defs><clipPath id="ybf"><rect x="80" y="350" width="920" height="560" rx="30"/></clipPath></defs><rect x="62" y="332" width="956" height="596" rx="40" fill="#fff" filter="url(#golge)"/><g clip-path="url(#ybf)">'
    for i, (f, k) in enumerate(fs):
        g += f'<image class="ybfoto" data-t="{A.get(k, i*50)}" href="{_uri(os.path.join(F, f))}" x="60" y="336" width="960" height="590" preserveAspectRatio="xMidYMid slice" opacity="{1 if i==0 else 0}"/>'
    g += '</g>' + dv.baslik("🏡 2009'DAN BERİ BURADAYIZ", YESIL, fs=50)
    for i, (e, ad, k) in enumerate([("🚜", "Traktör", "c0"), ("⚙️", "Pulluk", "c1"), ("🚛", "Römork", "c2"), ("🐄", "Yem karma", "c3")]):
        x, y = 300 + (i % 2) * 480, 1010 + (i // 2) * 116
        g += pop(hap(x, y, f"{e} {ad}", "#fff", YESIL, 48, 440), A.get(k, 9999), x, y)
    g += pop(hap(540, 868, "✅ Çiftçiye ne lazımsa burada", KIRMIZI, "#fff", 44), A.get("ne", 9999), 540, 868)
    return g, (540, 900, 1.0, 1.02)


def s_ybsaat(p):
    A = p.get("_a", {})
    g = ic("bel", "bel", "endise")
    g += U + ('<g><circle cx="540" cy="560" r="262" fill="#5a3820" filter="url(#golge)"/><circle cx="540" cy="560" r="230" fill="#fbf4ea"/>'
              + "".join(f'<rect x="534" y="346" width="12" height="{34 if k%3==0 else 20}" rx="5" fill="#5a3820" transform="rotate({k*30} 540 560)"/>' for k in range(12))
              + '<path d="M540 560 V432" stroke="#2b1d14" stroke-width="20" stroke-linecap="round" transform="rotate(-1 540 560)"/><path d="M540 560 V374" stroke="#2b1d14" stroke-width="13" stroke-linecap="round" transform="rotate(-12 540 560)"/>'
              '<path class="ybsn" d="M540 590 V366" stroke="#c62828" stroke-width="6" stroke-linecap="round"/><circle cx="540" cy="560" r="17" fill="#c62828"/>' + T(540, 700, "23:58", 58, KIRMIZI) + '</g>')
    g += pop(hap(540, 262, "😱 Eyvah, yıl bitiyor!", KIRMIZI, "#fff", 56), 4, 540, 262)
    g += pop(hap(540, 880, "Kampanyalar da mı bitti? 😟", KOYU, "#FFD54F", 48), A.get("kamp", 40), 540, 880)
    return g, (540, 860, 1.0, 1.05)


def s_ybkampanya(p):
    A = p.get("_a", {})
    g = zemin_krem() + ikili("salla", "bel")
    g += U + pop('<g transform="translate(540 520) scale(1.0)">' + takvim("31", "ARALIK", "2026", daire=False) + '</g>', 2, 540, 520)
    g += pop('<g transform="translate(540 700) rotate(-4)"><rect x="-480" y="-92" width="960" height="184" rx="28" fill="#c62828" stroke="#fff" stroke-width="10" filter="url(#golge)"/>' + T(0, 32, "KAMPANYA BİTMİYOR!", 82, "#fff") + '</g>', A.get("bitmiyor", 40), 540, 700)
    g += pop(hap(540, 890, "🔥 Yıl sonu kampanyaları", YESIL, "#fff", 52), A.get("sonu", 70), 540, 890) + pop(hap(540, 1000, "devam ediyor!", ALTIN, KOYU, 58), A.get("devam", 90), 540, 1000)
    g += hap(540, 262, "⏳ Yıl bitiyor ama…", KOYU, "#FFD54F", 54)
    return g, (540, 860, 1.0, 1.04)


def s_ybkart(p):
    A = p.get("_a", {})
    g = zemin_krem() + ikili("bel", "bel")
    g += U + dv.baslik("🎁 YÜKSEL TARIM'DA", YESIL)
    for i, (e, b, a, k) in enumerate([("🏦", "5 YIL KREDİ", "sıfır makinelerde", "k0"), ("💳", "KARTA TAKSİT", "kredi kartına taksit imkânı", "k1"), ("🚚", "HER YERE GÖNDERİM", "Denizli'den tüm Türkiye'ye", "k2")]):
        y = 450 + i * 205
        g += pop(f'<rect x="100" y="{y-88}" width="880" height="176" rx="38" fill="#fff" stroke="{ALTIN}" stroke-width="7" filter="url(#golge)"/><circle cx="205" cy="{y}" r="66" fill="{YESIL}"/>' + T(205, y + 24, e, 68)
                 + T(300, y + 2, b, 62, KOYU, "start") + T(300, y + 54, a, 36, "#6d5c3c", "start", 800), A.get(k, 9999), 540, y)
    return g, (540, 860, 1.0, 1.03)


def eski_pulluk(n=3, yeni=False):
    s = cizim.pulluk(n, 1.0)
    return s if yeni else s.replace("url(#kirmizi)", "#8d5a3b").replace("#a31f1f", "#6b4226").replace("#8e1c1c", "#5c3820").replace("#7d1717", "#5a3721").replace("#ff9d93", "#c9a184").replace("#c62828", "#7a4a2c").replace("#8e1b1b", "#5c3820").replace("#b71c1c", "#7a4a2c")


def gece_tarla():
    g = arka.manzara() + '<rect width="1080" height="1920" fill="#0a1238" opacity=".66"/>' + "".join(f'<circle cx="{(i*197)%1080}" cy="{30+(i*83)%760}" r="{1.6+i%3}" fill="#fff" opacity=".85"/>' for i in range(60))
    g += ('<path d="M0 1150 Q240 1110 500 1140 T1080 1130 V1920 H0 Z" fill="#dfe9f5" opacity=".94"/>' + "".join(f'<ellipse cx="{(k*149)%1080}" cy="{1200+(k*71)%640}" rx="{60+k%4*24}" ry="{9+k%3*4}" fill="#bccfe4" opacity=".7"/>' for k in range(16)))
    return g + '<g class="kar"></g>'


def s_ybpulluk(p):
    A = p.get("_a", {}); m = p.get("mod", "soru")
    g = gece_tarla()
    if m == "takas":
        g += dv.kisi(180, 2020, .95, DAYI, "bel", "mutlu", "kisi-dayi") + dv.kisi(890, 2020, 1.0, USTA, "bel", "mutlu", "kisi-usta")
        g += U + pop(hap(540, 270, "🔄 TAKAS DA VAR!", KIRMIZI, "#fff", 76), A.get("takas", 6), 540, 270)
        for x, y, ad, yeni, r in [(290, 640, "ESKİSİ", False, "#6d4c41"), (790, 640, "YENİSİ ✨", True, YESIL)]:
            g += f'<rect x="{x-215}" y="{y-215}" width="430" height="430" rx="38" fill="#fff" stroke="{r}" stroke-width="8" filter="url(#golge)"/><g transform="translate({x+185} {y-10}) scale(.76)">{eski_pulluk(3, yeni)}</g>' + hap(x, y + 166, ad, r, "#fff", 40)
        g += pop('<circle cx="540" cy="640" r="66" fill="#E2B654" stroke="#fff" stroke-width="8"/>' + T(540, 668, "🔄", 78), A.get("takas", 6) + 5, 540, 640)
        return g, (540, 860, 1.0, 1.04)
    g += f'<g transform="translate(1000 1110) scale(1.12)">{eski_pulluk(3)}</g>'
    g += dv.kisi(270, 2030, 1.2, DAYI, "salla" if m == "soru" else "bel", "endise" if m == "soru" else "mutlu", "kisi-dayi")
    if m == "soru":
        g += U + pop(hap(540, 270, "🥲 Benim emektar pulluk…", KOYU, "#FFD54F", 56), 5, 540, 270)
        g += pop(hap(760, 760, "Kaç yıllık kim bilir!", "#6d4c41", "#fff", 40), 24, 760, 760)
    else:
        g += U + pop('<g transform="translate(740 700) rotate(-5)"><rect x="-290" y="-84" width="580" height="168" rx="22" fill="#ffca28" stroke="#212121" stroke-width="9" filter="url(#golge)"/>' + T(0, -14, "⚠️ DİKKAT", 56) + T(0, 50, "DAYI'DAN YAŞLI!", 52, KIRMIZI) + '</g>', A.get("yasli", 40), 740, 700)
        g += pop(hap(540, 270, "😂 Aman yavaş taşıyın!", KOYU, "#FFD54F", 58), A.get("dikkat", 60), 540, 270)
    return g, (540, 900, 1.0, 1.04)


def s_ybgeri(p):
    A = p.get("_a", {})
    g = gece_bayi(True) + '<g class="kar"></g>' + havai() + dv.kisi(290, 2030, 1.1, DAYI, "salla", "mutlu", "kisi-dayi") + dv.kisi(800, 2030, 1.12, USTA, "bel", "mutlu", "kisi-usta")
    g += U
    for i, s in enumerate("321"):
        t0 = A.get(f"n{i}", 8 + i * 34); t1 = A.get(f"n{i+1}", 8 + (i + 1) * 34)
        g += f'<g class="ybsay" data-t0="{t0}" data-t1="{t1}" opacity="0"><circle cx="540" cy="390" r="170" fill="{KIRMIZI}" stroke="#FFD54F" stroke-width="14"/>' + T(540, 485, s, 270, "#fff") + '</g>'
    g += pop(T(540, 480, "2027", 300, "#FFD54F", ek='stroke="#c62828" stroke-width="14" paint-order="stroke"'), A.get("n3", 110), 540, 400)
    return g, (540, 880, 1.0, 1.04)


def s_ybdilek(p):
    A = p.get("_a", {})
    g = gece_bayi(True) + '<g class="kar"></g>' + havai() + dv.kisi(540, 2040, 1.25, DAYI, "basparmak", "mutlu", "kisi-dayi")
    g += U + pop(hap(540, 262, "🌧️ Yağmurunuz vaktinde", "#1565c0", "#fff", 60), A.get("yag", 6), 540, 262) + pop(hap(540, 398, "🌾 Hasadınız bol olsun!", YESIL, "#fff", 60), A.get("has", 40), 540, 398)
    return g, (540, 900, 1.0, 1.05)


def s_ybson(p):
    A = p.get("_a", {})
    g = ('<defs><linearGradient id="yb_s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b1a3c"/><stop offset="1" stop-color="#1f4a35"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#yb_s)"/>'
         + "".join(f'<circle cx="{(i*197)%1080}" cy="{30+(i*83)%1100}" r="{1.6+i%3}" fill="#fff" opacity=".7"/>' for i in range(60)) + '<g opacity=".55">' + havai() + '</g>' + '<g class="kar"></g>')
    g += dv.kisi(200, 2060, .82, DAYI, "salla", "mutlu", "kisi-dayi") + dv.kisi(880, 2070, .84, USTA, "bel", "mutlu", "kisi-usta")
    g += U + ('<circle cx="540" cy="318" r="104" fill="#F7F1E3" stroke="#E2B654" stroke-width="8" filter="url(#golge)"/><image href="LOGO" x="448" y="226" width="184" height="184"/>'
              + T(540, 506, "YÜKSEL TARIM AİLESİ", 68, "#fff", ek='letter-spacing="2"'))
    g += pop(T(540, 640, "Bereketli, sağlıklı bir", 54, "#FFD54F") + T(540, 790, "2027", 170, "#FFD54F", ek='stroke="#c62828" stroke-width="10" paint-order="stroke"'), A.get("yil", 30), 540, 700)
    g += pop(hap(540, 880, "☕ Çayımız demli, kapımız açık!", "#fff", YESIL, 48), A.get("cay", 80), 540, 880)
    g += f'<rect x="90" y="955" width="900" height="92" rx="46" fill="#14281A" stroke="#E2B654" stroke-width="5"/>' + T(540, 1016, f"📞 {TELEFON}", 44, "#fff") + T(540, 1102, f"🌐 {SITE}", 38, "#E2B654", w=800)
    return g, (540, 900, 1.0, 1.02)


def kapak_yilbasi(p):
    g = '<g transform="translate(0 210)">' + gece_bayi(True) + '</g>' + '<defs><linearGradient id="yb_k" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a1238"/><stop offset=".62" stop-color="#0a1238"/><stop offset="1" stop-color="#0a1238" stop-opacity="0"/></linearGradient></defs><rect width="1080" height="760" fill="url(#yb_k)"/>' + "".join(f'<circle cx="{(i*197)%1080}" cy="{30+(i*83)%640}" r="{1.6+i%3}" fill="#fff" opacity=".85"/>' for i in range(50))
    g += "".join(f'<circle cx="{(i*137)%1080}" cy="{(i*263)%1920}" r="{4+i%4*2}" fill="#fff" opacity=".8"/>' for i in range(60))
    g += dv.kisi(785, 2060, 1.1, DAYI, "bel", "endise", "kisi-dayi")
    return g


dv.KAPAK_GORSEL["yilbasi"] = kapak_yilbasi
dv.SAHNELER.update({k: globals()["s_" + k] for k in ("ybdis", "ybkapi", "ybic", "ybyol", "ybfirma", "ybsaat", "ybkampanya", "ybkart", "ybpulluk", "ybgeri", "ybdilek", "ybson")})


def _k(kt, kok, d):
    return max(2, _kt(kt, kok, d) - 3)


def _firma(p, kt, n):
    a = {"s0": 0, "s1": _k(kt, "traktör", 60), "s2": _k(kt, "römork", 90), "s3": _k(kt, "çiftçi", 120), "c0": _k(kt, "traktör", 60), "c1": _k(kt, "pulluğa", 75), "c2": _k(kt, "römork", 90), "c3": _k(kt, "yem", 105), "ne": _k(kt, "lazımsa", 130)}
    return a


dv.ANIM_EK.update({
    "ybdis": lambda p, kt, n: {}, "ybkapi": lambda p, kt, n: {}, "ybic": lambda p, kt, n: {"hap": 6},
    "ybyol": lambda p, kt, n: {"a1": _k(kt, "acıpayam", 6), "a2": _k(kt, "elmalı", 40), "a3": _k(kt, "datça", 70), "a4": _k(kt, "türkmenistan", 110)},
    "ybfirma": _firma,
    "ybsaat": lambda p, kt, n: {"kamp": _k(kt, "kampanya", 40)},
    "ybkampanya": lambda p, kt, n: {"bitmiyor": _k(kt, "kampanya", 30), "sonu": _k(kt, "sonu", 60), "devam": _k(kt, "devam", 80)},
    "ybkart": lambda p, kt, n: {"k0": _k(kt, "beş", 15), "k1": _k(kt, "kartına", 45), "k2": _k(kt, "türkiye", 80)},
    "ybpulluk": lambda p, kt, n: {"takas": _k(kt, "takas", 20), "yasli": _k(kt, "benden", 40), "dikkat": _k(kt, "dikkatli", 60)},
    "ybgeri": lambda p, kt, n: {f"n{i}": max(2, round(t * dv.FPS) - 2) for i, t in enumerate(p["_say"])},
    "ybdilek": lambda p, kt, n: {"yag": _k(kt, "yağmur", 6), "has": _k(kt, "hasad", 40)},
    "ybson": lambda p, kt, n: {"yil": _k(kt, "bereketli", 30), "cay": _k(kt, "çayımız", 90)},
})
dv.JS_EK += r"""
function ybHep(el,t){
  if($('.kar',el)) kar(el,t); balon(el,t); bslk(el,t); sallan(el,t); poplar(el,t);
  $$('.ybis',el).forEach(c=>{ const i=+c.dataset.i; c.setAttribute('opacity',(0.35+0.65*Math.abs(Math.sin(t*0.09+i*1.1))).toFixed(2)); });
  $$('.ybkc',el).forEach(c=>{ const i=+c.dataset.i; c.setAttribute('cx',(710+(i*67)%270+Math.sin(t*0.04+i)*7).toFixed(1)); c.setAttribute('cy',(325+((i*53+t*(0.9+i%3*0.3))%415)).toFixed(1)); });
  $$('.ybbu',el).forEach(b=>{ b.setAttribute('transform',`translate(0 ${-(t%30)*0.6})`); b.setAttribute('opacity',(0.65-(t%30)/60).toFixed(2)); });
  $$('.ybfoto',el).forEach((f,i)=>{ if(i===0) return; f.setAttribute('opacity',ease((t-(+f.dataset.t))/8).toFixed(2)); });
  const sn=$('.ybsn',el); if(sn) sn.setAttribute('transform',`rotate(${Math.floor(t/15)*6-120} 540 560)`);
  $$('.ybsay',el).forEach(g=>{ const a=+g.dataset.t0,b=+g.dataset.t1; if(t<a||t>=b){g.setAttribute('opacity',0);return;} const e=spring(t-a,0.25); g.setAttribute('opacity',1); g.setAttribute('transform',`translate(540 390) scale(${Math.min(e,1.12).toFixed(3)}) translate(-540 -390)`); });
  const h=$('.ybhav',el); if(h){ const A=JSON.parse(el.dataset.a||'{}'), T0=A.n3??0; let s=''; const R=['#ffd54f','#ef5350','#66bb6a','#42a5f5','#ffffff','#ff9800']; const P=[[170,300],[900,240],[520,150],[320,120],[790,340],[985,130]];
    P.forEach(([x,y],k)=>{ const q=(t-T0-k*9); if(q<0) return; const c=(q%54)/54, r=170*(1-Math.pow(1-c,3)), o=Math.max(0,1-c*1.15); for(let i=0;i<16;i++){ const a=i*Math.PI/8+k, X=x+Math.cos(a)*r, Y=y+Math.sin(a)*r+c*c*46; s+=`<path d="M${(x+Math.cos(a)*r*0.62).toFixed(0)} ${(y+Math.sin(a)*r*0.62+c*c*30).toFixed(0)} L${X.toFixed(0)} ${Y.toFixed(0)}" stroke="${R[(k+i%2)%6]}" stroke-width="7" stroke-linecap="round" opacity="${o.toFixed(2)}"/><circle cx="${X.toFixed(0)}" cy="${Y.toFixed(0)}" r="7" fill="#fff" opacity="${o.toFixed(2)}"/>`; } }); h.innerHTML=s; }
}
['ybdis','ybkapi','ybic','ybyol','ybfirma','ybsaat','ybkampanya','ybkart','ybpulluk','ybgeri','ybdilek','ybson'].forEach(k=>SAHNE[k]=ybHep);
"""
