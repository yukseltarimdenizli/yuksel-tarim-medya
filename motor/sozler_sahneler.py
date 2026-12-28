"""Hasan Dayı'nın Hafta Sonu — 3 yeni yıl sözü (02.01.2027; numarasız, ~45 sn; senaryo kullanıcı onaylı 28.12.2026).
  szacilis  köy evi önü; Dayı elinde açılan uzun liste + balon        szoku   ikisi yan yana, "Oku bakalım"
  szyag     1. madde: yağ bidonu + filtre + traktör                   szeski  eski takvim yaprağı, "aynı söz" damgası
  szgubre   2. madde: göz kararı ✗ → toprak numunesi ✓                sztoprak  numune + rapor (örnek, değer YOK)
  szcks     3. madde: kuyruk + SON GÜN takvimi + öfkeli hanım         szkapanis soru + yoruma yaz + hayırlı seneler
Destek/mevzuat/rakam yok. Titreme/nefes YOK. Kapak: kapak_sozler (gece mavisi, yere uzanan liste, BÜYÜK Dayı). İçerik y <= 1270.
"""
import dayi_video as dv
import dayi, arka, cizim
from toprak_sahneler import pop, hap, zemin_krem, _kt, cuval, tik
from cks_sahneler import takvim, bina
from telefon_sahneler import insan

U = "<!--UST-->"
YESIL, KIRMIZI, KOYU, ALTIN = "#2F5737", "#c62828", "#14281A", "#E2B654"
DAYI, USTA = "kasketli_palto", "genc_mont"


def T(x, y, s, fs, renk=KOYU, a="middle", w=900, ek=""):
    return f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{fs}" font-weight="{w}" fill="{renk}" {ek}>{s}</text>'


def liste(x, y, w=300, h=1000, cls="szkagit", fs=34, tik1=False, tik2=False):
    """Elden sarkan uzun kâğıt; (x,y) üst orta. JS .szkagit clip yüksekliğini açar."""
    c = f"szc_{cls}"
    satir = [("1.", "Yağ, filtre"), ("2.", "Toprak analizi"), ("3.", "(hanım yazdı)")]
    g = (f'<g transform="translate({x} {y})"><clipPath id="{c}"><rect class="{cls}" data-h="{h+60}" x="{-w/2-40}" y="-40" width="{w+80}" height="{h+60}"/></clipPath>'
         f'<g clip-path="url(#{c})"><path d="M{-w/2} 0 H{w/2} V{h-60} Q{w/2} {h} {w/2-60} {h} H{-w/2} Z" fill="#fffaf0" stroke="#8d6e63" stroke-width="5" filter="url(#golge)"/>'
         + T(0, 92, "YENİ YIL", fs, KIRMIZI) + T(0, 92 + fs * 1.15, "SÖZLERİM", fs, KIRMIZI) + f'<path d="M{-w/2+26} {114+fs*1.15:.0f} H{w/2-26}" stroke="{ALTIN}" stroke-width="6"/>')
    y0 = 180 + fs * 1.15
    for i, (n, s) in enumerate(satir):
        yy = y0 + i * fs * 2.3
        g += T(-w / 2 + 24, yy, n, fs, YESIL, "start") + T(-w / 2 + 24 + fs * 1.15, yy, s, fs * .74, KOYU, "start", 800)
    for k in range(int((h - y0 - fs * 7) / (fs * 1.5))):
        yy = y0 + fs * 7 + k * fs * 1.5
        g += f'<path d="M{-w/2+26} {yy:.0f} q18 -12 36 0 t36 0 t36 0 t36 0 {"t36 0" if k%2 else ""}" stroke="#b0a08a" stroke-width="5" fill="none" stroke-linecap="round"/>'
    return g + '</g></g>'


def madde(no, metin, fs=52):
    """Üstteki defter yaprağı başlığı: numara + söz."""
    return (f'<g class="bslk"><rect x="70" y="205" width="940" height="130" rx="30" fill="#fffaf0" stroke="{ALTIN}" stroke-width="7" filter="url(#golge)"/>'
            f'<circle cx="150" cy="270" r="48" fill="{KIRMIZI}"/>' + T(150, 290, no, 58, "#fff") + T(600, 270 + fs * .36, metin, fs, KOYU) + '</g>')


def bidon(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-95 0 V-210 Q-95 -240 -65 -240 H10 V-280 H60 V-240 Q95 -236 95 -205 V0 Q95 18 76 18 H-76 Q-95 18 -95 0 Z" fill="#37474f" stroke="#1c262b" stroke-width="7" filter="url(#golge)"/>'
            '<rect x="6" y="-306" width="58" height="34" rx="8" fill="#E2B654" stroke="#8d6a1f" stroke-width="5"/>'
            '<path d="M-68 -214 H-14 V-176 H-68 Z" fill="#F7F1E3" opacity=".9"/><rect x="-74" y="-150" width="148" height="118" rx="12" fill="#E2B654"/>'
            + T(0, -82, "YAĞ", 52) + '</g>')


def damla(x, y, s=1.0, cls=""):
    return f'<g transform="translate({x} {y}) scale({s})" class="{cls}"><path d="M0 -44 C26 -8 34 10 34 24 A34 34 0 0 1 -34 24 C-34 10 -26 -8 0 -44 Z" fill="#e0a21c" stroke="#8d6a1f" stroke-width="5"/><path d="M-14 22 a16 16 0 0 0 12 16" stroke="#fff" stroke-width="5" fill="none" opacity=".7"/></g>'


def filtre(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-72" y="-196" width="144" height="200" rx="20" fill="#ef6c00" stroke="#a34700" stroke-width="7" filter="url(#golge)"/>'
            '<rect x="-80" y="-222" width="160" height="44" rx="12" fill="#546e7a" stroke="#2c3b42" stroke-width="6"/>'
            + "".join(f'<path d="M{k} -170 V-14" stroke="#a34700" stroke-width="6" opacity=".55"/>' for k in range(-52, 60, 21))
            + '<rect x="-60" y="-128" width="120" height="64" rx="10" fill="#fff"/>' + T(0, -84, "FİLTRE", 30) + '</g>')


def ikili(poz_d="bel", poz_u="bel", ifade_d="mutlu", ifade_u="mutlu"):
    return dv.kisi(180, 1990, .92, DAYI, poz_d, ifade_d, "kisi-dayi") + dv.kisi(900, 2000, .94, USTA, poz_u, ifade_u, "kisi-usta")


def hanim(x, y, s=1.0):
    """Dayının hanımı: yazmalı, elleri belinde, kaşları çatık ama sevimli. (x,y) ayak ucu; boy ~620."""
    return (f'<g class="szhanim" data-x="{x}" data-y="{y}" data-s="{s}" transform="translate({x} {y}) scale({s})">'
            '<ellipse cx="0" cy="6" rx="150" ry="18" fill="#000" opacity=".18"/>'
            '<path d="M-60 -20 h44 v26 h-60 q0 -22 16 -26 Z M60 -20 h-44 v26 h60 q0 -22 -16 -26 Z" fill="#4e342e"/>'
            '<path d="M-92 -300 Q-150 -120 -120 -24 Q-60 6 -8 -24 L0 -60 L8 -24 Q60 6 120 -24 Q150 -120 92 -300 Z" fill="#6a1b4d" stroke="#470f33" stroke-width="5"/>'
            + "".join(f'<g transform="translate({a} {b})"><circle r="9" fill="#f8bbd0"/><circle r="4" fill="#ffd54f"/></g>' for a, b in [(-90, -200), (-50, -130), (-100, -90), (40, -190), (90, -140), (50, -70), (100, -60), (-20, -230)])
            + '<path d="M-96 -420 Q-110 -330 -100 -280 H100 Q110 -330 96 -420 Q60 -450 0 -450 Q-60 -450 -96 -420 Z" fill="#00695c" stroke="#00443c" stroke-width="5"/><path d="M0 -440 V-284" stroke="#00443c" stroke-width="4"/>'
            '<circle cx="12" cy="-390" r="6" fill="#E2B654"/><circle cx="12" cy="-345" r="6" fill="#E2B654"/>'
            '<path d="M-92 -412 L-172 -340 L-96 -296" stroke="#00695c" stroke-width="44" fill="none" stroke-linejoin="round" stroke-linecap="round"/><path d="M92 -412 L172 -340 L96 -296" stroke="#00695c" stroke-width="44" fill="none" stroke-linejoin="round" stroke-linecap="round"/>'
            '<circle cx="-92" cy="-294" r="21" fill="#f0c09a"/><circle cx="92" cy="-294" r="21" fill="#f0c09a"/>'
            '<path d="M-86 -520 Q-104 -640 0 -646 Q104 -640 86 -520 Q92 -450 50 -424 Q0 -400 -50 -424 Q-92 -450 -86 -520 Z" fill="#fff" stroke="#c9b9a6" stroke-width="5"/>'
            + "".join(f'<circle cx="{a}" cy="{b}" r="6" fill="{c}"/>' for a, b, c in [(-70, -590, "#e53935"), (-36, -628, "#43a047"), (6, -636, "#e53935"), (46, -622, "#43a047"), (76, -584, "#e53935"), (-80, -540, "#43a047"), (82, -538, "#43a047"), (-60, -450, "#e53935"), (60, -450, "#e53935")])
            + '<ellipse cx="0" cy="-524" rx="62" ry="70" fill="#f3c9a3"/><circle cx="-38" cy="-500" r="13" fill="#e98b7a" opacity=".55"/><circle cx="38" cy="-500" r="13" fill="#e98b7a" opacity=".55"/>'
            '<ellipse cx="-24" cy="-530" rx="11" ry="12" fill="#fff"/><ellipse cx="24" cy="-530" rx="11" ry="12" fill="#fff"/><circle cx="-21" cy="-528" r="6.5" fill="#3e2723"/><circle cx="21" cy="-528" r="6.5" fill="#3e2723"/>'
            '<path d="M-42 -560 L-12 -546 M42 -560 L12 -546" stroke="#5d4037" stroke-width="8" stroke-linecap="round"/>'
            '<path d="M0 -526 q-9 18 0 24" stroke="#c98552" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M-18 -480 Q0 -494 18 -480" stroke="#a33b34" stroke-width="7" fill="none" stroke-linecap="round"/>'
            '</g>')


# ------------------------------------------------------------------ sahneler
def s_szacilis(p):
    A = p.get("_a", {})
    g = arka.manzara() + dv.kisi(930, 1330, .52, USTA, "bel", "mutlu", "kisi-usta")
    g += dv.kisi(300, 2010, 1.3, DAYI, "salla", "mutlu", "kisi-dayi")
    g += liste(300 + 250 * 1.3 + 30, 2010 - 872 * 1.3 - 20, 300, 1000)
    g += f'<circle cx="{300+250*1.3-4:.0f}" cy="{2010-872*1.3+6:.0f}" r="26" fill="#e9b184" stroke="#a86c42" stroke-width="4"/>'
    g += U + pop(hap(712, 612, "📜 Üçüncüsünü hanım yazdırdı!", KIRMIZI, "#fff", 36), A.get("hanim", 90), 712, 612)
    g += '<g class="balon" data-x="540" data-y="420">' + dayi.balon(70, 250, 940, 290, ["Yeni yıl için", "[3 söz verdim!] 😎"], 300, 640, 66) + '</g>'
    return g, (430, 960, 1.0, 1.04)


def s_szoku(p):
    A = p.get("_a", {})
    g = arka.manzara()
    g += dv.kisi(250, 1990, 1.08, DAYI, "salla", "mutlu", "kisi-dayi") + liste(250 + 250 * 1.08 + 24, 1990 - 872 * 1.08 - 16, 250, 900, "szkagit2", 29)
    g += dv.kisi(850, 2010, 1.12, USTA, "bel", "mutlu", "kisi-usta")
    g += U + '<g class="balon" data-x="600" data-y="420">' + dayi.balon(170, 270, 850, 250, ["Hayırdır Dayı,", "[oku bakalım!] 😄"], 850, 640, 62) + '</g>'
    return g, (540, 960, 1.0, 1.04)


def s_szyag(p):
    A = p.get("_a", {})
    g = arka.manzara()
    g += f'<g class="sztrk" transform="translate(540 1030) scale(.5)">{cizim.traktor("mutlu")}</g>'
    g += ikili("isaret", "bel")
    g += U + madde("1", "Yağ ve filtre zamanında!", 50)
    g += pop('<circle cx="270" cy="560" r="160" fill="#fff" opacity=".93" stroke="#2F5737" stroke-width="8"/>' + bidon(270, 670, .82) + damla(400, 660, .7), A.get("yag", 20), 270, 560)
    g += pop('<circle cx="810" cy="560" r="160" fill="#fff" opacity=".93" stroke="#2F5737" stroke-width="8"/>' + filtre(810, 670, .98), A.get("filtre", 40), 810, 560)
    g += pop(hap(540, 1130, "🗓️ Zamanında!", YESIL, "#fff", 46), A.get("zaman", 60), 540, 1130)
    return g, (540, 900, 1.0, 1.04)


def s_szeski(p):
    A = p.get("_a", {})
    g = zemin_krem() + ikili("bel", "bel", "endise")
    g += '<g transform="translate(540 700) scale(1.35)">' + takvim("1", "OCAK", "2026", daire=False) + '</g>'
    g += U + hap(540, 262, "📅 Geçen yılın takvimi", KOYU, "#FFD54F", 50)
    g += pop('<g transform="translate(560 715) rotate(-11)"><rect x="-330" y="-74" width="660" height="148" rx="20" fill="#fff" fill-opacity=".94" stroke="#c62828" stroke-width="13"/>'
             + T(0, 27, "AYNI SÖZ! 😅", 80, KIRMIZI) + '</g>', A.get("ayni", 20), 560, 715)
    return g, (540, 860, 1.0, 1.05)


def s_szgubre(p):
    A = p.get("_a", {})
    g = zemin_krem() + ikili("isaret", "bel")
    g += U + madde("2", "Göz kararı gübre yok!", 52)
    g += pop('<rect x="60" y="390" width="460" height="600" rx="36" fill="#fff" stroke="#c62828" stroke-width="8" filter="url(#golge)"/>' + cuval(290, 810, 1.35)
             + hap(290, 900, "👀 Göz kararı", "#6d4c41", "#fff", 40), A.get("goz", 20), 290, 690)
    g += pop('<path d="M130 460 L450 960 M450 460 L130 960" stroke="#e53935" stroke-width="30" stroke-linecap="round" opacity=".88"/>', A.get("yok", 40), 290, 700)
    g += pop('<rect x="560" y="390" width="460" height="600" rx="36" fill="#fff" stroke="#2F5737" stroke-width="8" filter="url(#golge)"/>'
             '<g transform="translate(790 800)"><path d="M-120 0 Q-134 -190 -112 -300 H112 Q134 -190 120 0 Q0 26 -120 0 Z" fill="#e3f2fd" stroke="#90a4ae" stroke-width="6"/><path d="M-118 -10 Q-128 -120 -112 -170 Q0 -206 112 -170 Q128 -120 118 -10 Q0 18 -118 -10 Z" fill="#7a5233"/>'
             + "".join(f'<circle cx="{-90+(k*47)%180}" cy="{-140+(k*31)%120}" r="{6+k%3*3}" fill="#5a3b22"/>' for k in range(13))
             + '<rect x="-122" y="-322" width="244" height="34" rx="12" fill="#1565c0"/></g>' + T(790, 742, "NUMUNE", 38, "#fff") + hap(790, 900, "🧪 Önce analiz", YESIL, "#fff", 40) + tik(980, 430, 44),
             A.get("analiz", 70), 790, 690)
    return g, (540, 880, 1.0, 1.04)


def s_sztoprak(p):
    A = p.get("_a", {})
    g = zemin_krem() + ikili("basparmak", "bel")
    g += U + hap(540, 262, "🌱 Toprağın neye aç?", KOYU, "#FFD54F", 56)
    g += ('<g><rect x="190" y="370" width="700" height="640" rx="30" fill="#fff" stroke="#14281A" stroke-width="7" filter="url(#golge)"/><rect x="190" y="370" width="700" height="104" rx="30" fill="#2F5737"/><rect x="190" y="430" width="700" height="44" fill="#2F5737"/>'
          + T(540, 440, "TOPRAK ANALİZ RAPORU", 44, "#fff") + '</g>')
    for i, (ad, s) in enumerate([("Azot", "a1"), ("Fosfor", "a2"), ("Potasyum", "a3"), ("pH", "a4")]):
        y = 555 + i * 112
        g += f'<rect x="230" y="{y-46}" width="620" height="92" rx="18" fill="#f3efe4"/>' + T(262, y + 16, ad, 46, KOYU, "start")
        g += pop(T(790, y + 24, "?", 70, KIRMIZI), 4 + i * 4, 790, y) + pop(f'<rect x="744" y="{y-44}" width="100" height="88" rx="16" fill="#f3efe4"/>' + tik(790, y, 34), A.get("soyle", 60) + i * 5, 790, y)
    return g, (540, 860, 1.0, 1.05)


def s_szcks(p):
    A = p.get("_a", {})
    g = arka.manzara()
    g += bina(820, 830, .66, "İLÇE TARIM", "MÜDÜRLÜĞÜ")
    for i, r in enumerate(["#607d8b", "#8d6e63", "#5c6bc0", "#a1887f", "#546e7a"]):
        g += insan(620 - i * 108, 860 + i * 10, .98, r)
    g += dv.kisi(200, 2050, .96, DAYI, "bel", "endise", "kisi-dayi")
    g += U + madde("3", "ÇKS'yi son güne bırakma!", 48)
    g += pop('<g transform="translate(210 560) rotate(-7) scale(.56)">' + takvim("31", "ARALIK", "2026", True, True) + '</g>', A.get("son", 30), 210, 560)
    g += pop(hanim(800, 1275, .82), A.get("hanim", 80), 800, 1100)
    g += pop('<g><path d="M130 890 H610 Q640 890 640 920 V1050 Q640 1080 610 1080 H130 Q100 1080 100 1050 V920 Q100 890 130 890 Z M636 950 L712 935 L636 1000 Z" fill="#fff" stroke="#6a1b4d" stroke-width="7" stroke-linejoin="round" filter="url(#golge)"/>'
             '<path d="M628 954 V996" stroke="#fff" stroke-width="16"/>' + T(370, 968, "Bir daha", 54, "#6a1b4d") + T(370, 1036, "beklemem! 😤", 54, KIRMIZI) + '</g>', A.get("daha", 100), 370, 985)
    return g, (540, 900, 1.0, 1.03)


def s_szkapanis(p):
    A = p.get("_a", {})
    g = arka.manzara() + dv.kisi(250, 2000, 1.05, DAYI, "salla", "mutlu", "kisi-dayi") + dv.kisi(850, 2020, 1.05, USTA, "bel", "mutlu", "kisi-usta")
    g += U + "".join(f'<rect class="szkonf" data-i="{i}" width="16" height="26" rx="4" fill="{["#E2B654","#c62828","#43a047","#1e88e5"][i%4]}" opacity="0"/>' for i in range(26))
    g += pop(hap(540, 262, "😄 Yenge haklı Dayı!", KOYU, "#FFD54F", 58), 5, 540, 262)
    g += pop('<rect x="90" y="345" width="900" height="270" rx="44" fill="#fff" stroke="#E2B654" stroke-width="9" filter="url(#golge)"/>' + T(540, 452, "Siz bu yıl", 78) + T(540, 562, "ne söz verdiniz?", 88, KIRMIZI), A.get("siz", 40), 540, 505)
    g += pop(hap(540, 700, "💬 Yoruma yazın 👇", KIRMIZI, "#fff", 56), A.get("yorum", 80), 540, 700)
    g += pop(hap(540, 830, "🎉 Hayırlı seneler!", YESIL, "#fff", 58), A.get("hayir", 110), 540, 830)
    return g, (540, 960, 1.0, 1.02)


def kapak_sozler(p):
    g = ('<defs><linearGradient id="sz_z" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a1640"/><stop offset="1" stop-color="#2b3f94"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#sz_z)"/>'
         + "".join(f'<circle cx="{(i*173)%1080}" cy="{60+(i*97)%1000}" r="{2+i%3*1.6}" fill="#fff" opacity=".7"/>' for i in range(46))
         + "".join(f'<g transform="translate({x} {y}) rotate({r})"><rect x="-9" y="-16" width="18" height="32" rx="5" fill="{c}"/></g>' for x, y, r, c in [(80, 720, 20, "#E2B654"), (520, 660, -30, "#e53935"), (610, 880, 50, "#66bb6a"), (60, 1040, -12, "#e53935"), (1010, 690, 34, "#66bb6a"), (560, 1130, 10, "#E2B654")]))
    g += '<g transform="translate(310 0) rotate(-4 0 700)">' + liste(0, 690, 430, 1300, "szkapakk", 52) + '</g>'
    g += dv.kisi(800, 2010, 1.12, DAYI, "bel", "mutlu", "kisi-dayi")
    return g


dv.KAPAK_GORSEL["sozler"] = kapak_sozler
dv.SAHNELER.update({"szacilis": s_szacilis, "szoku": s_szoku, "szyag": s_szyag, "szeski": s_szeski, "szgubre": s_szgubre, "sztoprak": s_sztoprak, "szcks": s_szcks, "szkapanis": s_szkapanis})


def _k(kt, kok, d):
    return max(2, _kt(kt, kok, d) - 3)


dv.ANIM_EK.update({
    "szacilis": lambda p, kt, n: {"hanim": _k(kt, "üçüncü", 90)},
    "szoku": lambda p, kt, n: {},
    "szyag": lambda p, kt, n: {"yag": _k(kt, "yağ", 25), "filtre": _k(kt, "filtre", 45), "zaman": _k(kt, "zaman", 60)},
    "szeski": lambda p, kt, n: {"ayni": _k(kt, "aynı", 20)},
    "szgubre": lambda p, kt, n: {"goz": _k(kt, "gübre", 15), "yok": _k(kt, "yok", 45), "analiz": _k(kt, "önce", 60)},
    "sztoprak": lambda p, kt, n: {"soyle": _k(kt, "söyler", 70) - 12},
    "szcks": lambda p, kt, n: {"son": _k(kt, "son", 30), "hanim": _k(kt, "hanım", 70), "daha": _k(kt, "bir", 90)},
    "szkapanis": lambda p, kt, n: {"siz": _k(kt, "siz", 40), "yorum": _k(kt, "yorum", 80), "hayir": _k(kt, "hayırlı", 110)},
})
dv.JS_EK += r"""
function szHep(el,t){ clouds(el,t); sallan(el,t); balon(el,t); bslk(el,t); poplar(el,t);
  $$('.szkagit',el).forEach(r=>{ r.setAttribute('height',(260+(+r.dataset.h-260)*ease((t-8)/34)).toFixed(0)); });
  $$('.szkonf',el).forEach(k=>{ const i=+k.dataset.i, A=JSON.parse(el.dataset.a||'{}'), q=t-(A.hayir??110)-i%5; if(q<0){k.setAttribute('opacity',0);return;} const x=540+Math.cos(i*2.4)*(q*9+30)*(1-q/260), y=800-Math.abs(Math.sin(i*1.7))*q*13+q*q*0.16; k.setAttribute('opacity',Math.max(0,1-q/75).toFixed(2)); k.setAttribute('transform',`translate(${x.toFixed(0)} ${y.toFixed(0)}) rotate(${(q*9+i*30)%360})`); });
}
Object.assign(SAHNE,{szacilis:szHep,szoku:szHep,szyag:szHep,szeski:szHep,szgubre:szHep,sztoprak:szHep,szcks:szHep,szkapanis:szHep});
"""
