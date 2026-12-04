"""Dayı Soruyor #13 — yem karma makinesi bakımı (kullanıcı onayı 04.12.2026).
  bdayi     dayı + yem karma kazanı (helezon), kanca + balon
  bgiris    kazan başında dayı + usta; "dişçi burada" + 5 konu ikonu
  bbicak    1. BIÇAKLAR: gerçek helezon bıçağı fotoğrafı + keskin/kör bıçak, mazot/süre hapları
  bhelezon  2. HELEZON VE SIYIRICI: kazan kesiti, helezon kanatları, duvara yakın sıyırıcı, güvenlik uyarısı
  bsanziman 3. ŞANZIMAN YAĞI: dişli kutusu, akan yağ, su/metal tozu
  bgres     4. GRESLEME VE KUYRUK MİLİ: kardan + koruyucu + gres tabancası, zincir-dişli
  bkantar   5. KANTAR: gösterge sıfır → bilinen ağırlık → doğru mu; fare/kablo
Kapak: kapak_bakim (mürdüm zemin, dev kesitli kazan, dişleri dökülmüş helezon, damlayan mazot, köşede dertli Hasan Dayı).
Kaynaklar: KUHN TMR bakım ipuçları; Trioliet (bıçak); Irish Farmers Journal diet feeder kontrol listesi; Wisconsin Üni. (IPCM) TMR bakım;
Progressive Dairy (Ag Proud) bakım listeleri. Sahne içeriği y <= 1270.
"""
import dayi_video as dv
import dayi
import arka
import soguk_sahneler as ss
from toprak_sahneler import pop, hap, zemin_krem, _kt
from yem_sahneler import karma_kazan
from marka_sahneler import _uri

U = "<!--UST-->"
YESIL, KIRMIZI, MAVI, KOYU = "#2F5737", "#c62828", "#1565c0", "#14281A"
FOTO = "/home/claude/yuksel-tarim-medya/dayi_ses/13/foto/"


def helezon(x, y, h=420, R=260, kotu=False, renk="#78909c"):
    """Dikey yem karma helezonu (yandan): (x,y) taban ortası; yukarı doğru daralan kanatlar, kanat uçlarında bıçaklar."""
    g = f'<rect x="{x-16}" y="{y-h}" width="32" height="{h}" rx="8" fill="#546e7a"/>'
    for i in range(4):
        yy = y - 30 - i * (h - 60) / 3.4
        rx = R * (1 - i * 0.24)
        ry = rx * 0.2
        g += (f'<ellipse cx="{x}" cy="{yy:.0f}" rx="{rx:.0f}" ry="{ry:.0f}" fill="none" stroke="#455a64" stroke-width="26"/>'
              f'<ellipse cx="{x}" cy="{yy:.0f}" rx="{rx:.0f}" ry="{ry:.0f}" fill="none" stroke="{renk}" stroke-width="16"/>')
        for k, yon in enumerate((1, -1)):
            if kotu and (i + k) % 2 == 0:
                g += f'<circle cx="{x + yon*rx:.0f}" cy="{yy:.0f}" r="9" fill="#37474f"/>'  # dökülmüş bıçağın cıvata deliği
                continue
            bx = x + yon * (rx + 6)
            if kotu:
                g += f'<path d="M{bx:.0f} {yy-14:.0f} Q{bx + yon*38:.0f} {yy:.0f} {bx:.0f} {yy+14:.0f} Z" fill="#8d6e63" stroke="#5d4037" stroke-width="4"/>'
            else:
                g += (f'<path d="M{bx:.0f} {yy-16:.0f} L{bx + yon*44:.0f} {yy-6:.0f} l{-yon*8:.0f} 6 l{yon*8:.0f} 6 l{-yon*8:.0f} 6 L{bx:.0f} {yy+16:.0f} Z" '
                      f'fill="#cfd8dc" stroke="#455a64" stroke-width="4" stroke-linejoin="round"/>')
    return g


def bicak(x, y, keskin=True, s=1.0):
    """Tek helezon bıçağı (yakın plan). keskin: tırtıklı ağız; değilse yuvarlanmış, kısalmış."""
    if keskin:
        tirtik = "".join(f"L{150 - k*18} {-60 + (k % 2) * 16}" for k in range(9))
        yol = f"M-150 40 L150 40 L170 -60 {tirtik} L-150 -10 Z"
        return (f'<g transform="translate({x} {y}) scale({s})"><path d="{yol}" fill="#cfd8dc" stroke="#455a64" stroke-width="6" stroke-linejoin="round"/>'
                '<path d="M-130 -2 L140 -44" stroke="#fff" stroke-width="6" opacity=".8"/>'
                '<circle cx="-90" cy="15" r="11" fill="#455a64"/><circle cx="60" cy="15" r="11" fill="#455a64"/></g>')
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-150 40 L120 40 Q150 20 120 -10 L-150 0 Z" fill="#a1887f" stroke="#5d4037" stroke-width="6" stroke-linejoin="round"/>'
            '<path d="M-60 -2 l10 12 l-12 8" stroke="#5d4037" stroke-width="4" fill="none"/>'
            '<circle cx="-90" cy="17" r="11" fill="#5d4037"/><circle cx="60" cy="17" r="11" fill="#5d4037"/></g>')


def foto_kart(x, y, w, h, yol, cid, konum="xMidYMid slice"):
    return (f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22"/></clipPath></defs>'
            f'<rect x="{x-10}" y="{y-10}" width="{w+20}" height="{h+20}" rx="30" fill="#fff" filter="url(#golge)"/>'
            f'<g clip-path="url(#{cid})"><image href="{_uri(yol)}" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="{konum}"/></g>')


# ------------------------------------------------------------------ sahneler
def s_bdayi(p):
    A = p.get("_a", {})
    g = arka.manzara()
    g += f'<g class="kz">{karma_kazan(800, 770, .52)}</g>'
    g += pop('<g><circle cx="800" cy="690" r="54" fill="#FFD54F" stroke="#14281A" stroke-width="6"/><text x="800" y="714" text-anchor="middle" font-size="70" font-weight="900" fill="#14281A">?</text></g>', A.get("soru", 40), 800, 690)
    g += dv.kisi(215, 2050, 1.42, "kasketli", "bel", "endise", "kisi-dayi")
    g += U
    if p.get("kanca"):
        g += pop(hap(540, 196, p["kanca"], KIRMIZI, "#fff", 36), A.get("kanca", 6), 540, 196)
    g += '<g class="balon" data-x="540" data-y="420">' + dayi.balon(70, 250, 940, 300, p.get("balon", ["?"]), 300, 640, 52) + '</g>'
    return g, (380, 900, 1.0, 1.1)


IKON = [("🔪", "Bıçak"), ("🌀", "Helezon"), ("🛢️", "Yağ"), ("🔧", "Gres"), ("⚖️", "Kantar")]


def s_bgiris(p):
    A = p.get("_a", {})
    g = arka.manzara()
    g += f'<g class="kz">{karma_kazan(560, 820, .62)}</g>'
    g += dv.kisi(150, 1960, .92, "kasketli", "bel", "normal", "kisi-dayi")
    g += dv.kisi(915, 1980, .98, "genc", "isaret", "mutlu", "kisi-usta")
    g += U + pop('<g><rect x="250" y="470" width="580" height="120" rx="60" fill="#fff" stroke="#2F5737" stroke-width="6" filter="url(#golge)"/>'
                 '<text x="540" y="552" text-anchor="middle" font-size="54" font-weight="900" fill="#2F5737">🦷🔧 Dişçi burada!</text></g>', A.get("disci", 20), 540, 530)
    for i, (e, ad) in enumerate(IKON):
        x = 140 + i * 200
        g += pop(f'<g><circle cx="{x}" cy="690" r="68" fill="#2F5737" stroke="#E2B654" stroke-width="6" filter="url(#golge)"/>'
                 f'<text x="{x}" y="712" text-anchor="middle" font-size="60">{e}</text>'
                 f'<text x="{x}" y="800" text-anchor="middle" font-size="30" font-weight="900" fill="#14281A">{ad}</text></g>', A.get("bes", 9999) + i * 5, x, 690)
    return g, (540, 900, 1.0, 1.05)


def s_bbicak(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += foto_kart(170, 370, 740, 380, FOTO + "helezon_bicak.jpg", "bbf", "xMidYMid slice")
    g += pop(hap(770, 400, "Helezon bıçağı", "#14281A", "#FFD54F", 28, 260), 6, 770, 400)
    g += pop(hap(540, 715, "Kesmenin çoğu: alttaki bıçaklar ⬇️", KIRMIZI, "#fff", 30), A.get("alt", 9999), 540, 715)
    g += pop(hap(290, 830, "KESKİN ✅", YESIL, "#fff", 34, 260), A.get("k0", 9999), 290, 830)
    g += pop(hap(790, 830, "KÖR ❌", KIRMIZI, "#fff", 34, 260), A.get("k1", 9999), 790, 830)
    g += pop(bicak(290, 960, True, .95), A.get("k0", 9999), 290, 960)
    g += pop(bicak(790, 960, False, .95), A.get("k1", 9999), 790, 960)
    g += pop(hap(290, 1110, "⛽ Mazot artar", KIRMIZI, "#fff", 32, 380), A.get("mazot", 9999), 290, 1110)
    g += pop(hap(790, 1110, "⏱️ Karıştırma uzar", KIRMIZI, "#fff", 32, 380), A.get("uzar", 9999), 790, 1110)
    g += pop(hap(540, 1215, "⏱️ Balya kaç dakikada? Not et: uzadıysa kör", "#14281A", "#FFD54F", 30), A.get("pratik", 9999), 540, 1215)
    g += U + ss.rozet(1, 5, KIRMIZI) + dv.baslik("1. BIÇAKLAR", YESIL)
    return g, (540, 860, 1.0, 1.03)


def s_bhelezon(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += ('<path d="M150 480 L930 480 L860 1150 L220 1150 Z" fill="#fff8e1" stroke="#c62828" stroke-width="14" stroke-linejoin="round"/>'
          '<rect x="130" y="464" width="820" height="30" rx="12" fill="#b71c1c"/>')
    g += helezon(540, 1140, 600, 300)
    # sıyırıcı: alt kanadın ucunda, duvara yakın
    g += '<path d="M826 1092 L858 1092 L856 1124 L826 1124 Z" fill="#263238"/>'
    g += ('<g class="zoom" opacity="0"><circle cx="846" cy="1108" r="70" fill="none" stroke="#FFD54F" stroke-width="10"/>'
          '<path d="M800 1108 L832 1108 M892 1108 L860 1108" stroke="#14281A" stroke-width="6" marker-end=""/></g>')
    g += pop(hap(330, 560, "Kanat incelir, eğilir", "#14281A", "#FFD54F", 34, 400), A.get("incelir", 9999), 330, 560)
    g += pop(hap(540, 1215, "Sıyırıcı: duvara yakın ama değmez ↔", YESIL, "#fff", 34), A.get("siyirici", 9999), 540, 1215)
    g += pop('<g><rect x="90" y="560" width="900" height="210" rx="34" fill="#c62828" stroke="#fff" stroke-width="8" filter="url(#golge)"/>'
             '<text x="540" y="650" text-anchor="middle" font-size="48" font-weight="900" fill="#fff">⚠️ Kazana girmeden önce</text>'
             '<text x="540" y="728" text-anchor="middle" font-size="46" font-weight="900" fill="#FFD54F">traktörü durdur · anahtar cebe 🔑</text></g>', A.get("guvenlik", 9999), 540, 665)
    g += U + ss.rozet(2, 5, KIRMIZI) + dv.baslik("2. HELEZON VE SIYIRICI", YESIL)
    return g, (540, 860, 1.0, 1.02)


def disli(cx, cy, r, n=12, renk="#90a4ae"):
    g = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{renk}" stroke="#455a64" stroke-width="5"/>'
    for k in range(n):
        g += f'<rect x="{cx-9}" y="{cy-r-16}" width="18" height="22" rx="3" fill="{renk}" stroke="#455a64" stroke-width="4" transform="rotate({k*360/n} {cx} {cy})"/>'
    return g + f'<circle cx="{cx}" cy="{cy}" r="{r*0.3:.0f}" fill="#455a64"/>'


def s_bsanziman(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += '<rect x="300" y="520" width="480" height="330" rx="40" fill="#607d8b" stroke="#37474f" stroke-width="10"/>'
    g += '<rect x="340" y="560" width="400" height="250" rx="24" fill="#cfd8dc" opacity=".35"/>'
    g += f'<g class="d1">{disli(460, 680, 70, 12)}</g><g class="d2">{disli(610, 680, 50, 9, "#b0bec5")}</g>'
    g += '<rect x="520" y="850" width="40" height="34" rx="6" fill="#263238"/>'  # boşaltma tapası
    g += '<path class="akis" d="M540 884 Q546 960 540 1030" stroke="#8d6e3a" stroke-width="16" fill="none" stroke-linecap="round" opacity="0"/>'
    g += ('<path d="M400 1030 L680 1030 L650 1110 L430 1110 Z" fill="#eceff1" stroke="#546e7a" stroke-width="6"/>'
          '<path class="yagkap" d="M408 1040 L672 1040 L648 1104 L432 1104 Z" fill="#6d4c1e" opacity="0"/>')
    g += '<g class="metal" opacity="0">' + "".join(f'<circle cx="{450 + k*30}" cy="{1060 + (k%3)*12}" r="4" fill="#e0e0e0"/>' for k in range(7)) + '</g>'
    g += pop(hap(540, 478, "📅 Çoğu üretici: yılda bir · sezon başında", "#14281A", "#FFD54F", 30), A.get("yil", 9999), 540, 478)
    g += pop(hap(300, 1160, "💧 Su var mı?", MAVI, "#fff", 34, 330), A.get("su", 9999), 300, 1160)
    g += pop(hap(780, 1160, "✨ Metal tozu var mı?", KIRMIZI, "#fff", 34, 380), A.get("metal", 9999), 780, 1160)
    g += pop(hap(540, 1240, "Şanzıman sana bir şey söylüyor ⚠️", "#14281A", "#FFD54F", 30), A.get("soyl", 9999), 540, 1240)
    g += U + ss.rozet(3, 5, KIRMIZI) + dv.baslik("3. ŞANZIMAN YAĞI", YESIL)
    return g, (540, 860, 1.0, 1.02)


def s_bgres(p):
    A = p.get("_a", {})
    g = zemin_krem()
    # kuyruk mili (kardan): iki mafsal + boru + koruyucu
    g += ('<g transform="translate(540 690) rotate(-8)">'
          '<rect x="-330" y="-18" width="660" height="36" rx="10" fill="#78909c"/>'
          '<g class="koruyucu" opacity="0"><rect x="-260" y="-44" width="520" height="88" rx="30" fill="#FFB300" opacity=".85" stroke="#e65100" stroke-width="5"/>'
          + "".join(f'<path d="M{x} -44 v88" stroke="#e65100" stroke-width="3" opacity=".5"/>' for x in range(-220, 260, 60)) + '</g>'
          + "".join(f'<g transform="translate({sx} 0)"><rect x="-40" y="-52" width="80" height="104" rx="16" fill="#546e7a" stroke="#263238" stroke-width="5"/>'
                    f'<path d="M-40 0 h80 M0 -52 v104" stroke="#263238" stroke-width="5"/><circle r="12" fill="#FFD54F" stroke="#263238" stroke-width="4"/></g>' for sx in (-340, 340))
          + '</g>')
    g += ('<g class="tabanca" opacity="0" transform="translate(877 520)"><rect x="-30" y="-140" width="60" height="150" rx="16" fill="#c62828"/>'
          '<rect x="-8" y="8" width="16" height="70" fill="#455a64"/><path d="M30 -110 l80 -30" stroke="#455a64" stroke-width="12" stroke-linecap="round"/></g>')
    # zincir + dişli (yatay makine)
    g += f'<g class="zincir" opacity="0">{disli(300, 1000, 62, 14)}{disli(780, 1000, 62, 14)}'
    g += ('<path d="M300 932 H780 M300 1068 H780" stroke="#37474f" stroke-width="16" stroke-dasharray="22 8"/></g>')
    g += pop(hap(420, 515, "🔧 Kılavuzdaki aralıkta gresle", "#14281A", "#FFD54F", 32), A.get("gresle", 9999), 420, 515)
    g += pop(hap(540, 850, "🛡️ Koruyucu hep takılı", YESIL, "#fff", 34, 440), A.get("koru", 9999), 540, 850)
    g += pop(hap(540, 1180, "⛓️ Yatayda: aşınmış zincir dişliyi yer", KIRMIZI, "#fff", 32), A.get("zincir", 9999), 540, 1180)
    g += U + ss.rozet(4, 5, KIRMIZI) + dv.baslik("4. GRESLEME VE KUYRUK MİLİ", YESIL, fs=50)
    return g, (540, 860, 1.0, 1.02)


def s_bkantar(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += ('<rect x="330" y="420" width="420" height="230" rx="30" fill="#263238" stroke="#E2B654" stroke-width="8" filter="url(#golge)"/>'
          '<rect x="365" y="455" width="350" height="120" rx="14" fill="#0b1f12"/>'
          '<text class="ekran" x="700" y="545" text-anchor="end" font-family="monospace" font-size="86" font-weight="900" fill="#69f0ae">1237</text>'
          '<text x="540" y="625" text-anchor="middle" font-size="28" font-weight="800" fill="#fff">KANTAR · kg</text>'
          '<path d="M540 650 Q520 720 440 760" stroke="#37474f" stroke-width="10" fill="none"/>')
    g += f'<g>{karma_kazan(560, 760, .55)}</g>'
    g += ('<g class="agirlik" opacity="0"><rect x="490" y="600" width="140" height="110" rx="14" fill="#455a64" stroke="#263238" stroke-width="6"/>'
          '<text x="560" y="672" text-anchor="middle" font-size="44" font-weight="900" fill="#fff">50</text></g>')
    g += '<g class="fare" opacity="0"><text x="380" y="800" font-size="70">🐭</text></g>'
    g += pop(hap(540, 1130, "Kantar yanlış = rasyon yanlış ❌", KIRMIZI, "#fff", 36), A.get("yanlis", 9999), 540, 1130)
    g += pop(hap(540, 1225, "🐭 Kabloları da kontrol et", "#14281A", "#FFD54F", 34), A.get("fare", 9999), 540, 1225)
    g += pop(hap(860, 450, "✅ Doğru", YESIL, "#fff", 36, 220), A.get("dogru", 9999), 860, 450)
    g += U + ss.rozet(5, 5, "#b8860b") + dv.baslik("5. EN ÇOK ATLANAN: KANTAR", YESIL, fs=50)
    return g, (540, 860, 1.0, 1.02)


def kapak_bakim(p):
    """Konuya özel kapak: mürdüm zemin, dev kesitli yem karma kazanı, dişleri dökülmüş helezon, damlayan mazot, köşede dertli Hasan Dayı."""
    g = ('<defs><linearGradient id="kb_z" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1e0f2b"/><stop offset="1" stop-color="#5a2d6e"/></linearGradient></defs>'
         '<rect width="1080" height="1920" fill="url(#kb_z)"/>')
    g += '<rect x="0" y="1400" width="1080" height="520" fill="#3b2148"/>'
    g += ('<path d="M190 760 L890 760 L820 1330 L260 1330 Z" fill="#fff8e1" stroke="#c62828" stroke-width="16" stroke-linejoin="round"/>'
          '<rect x="170" y="740" width="740" height="36" rx="14" fill="#b71c1c"/>'
          '<rect x="230" y="1330" width="620" height="70" rx="16" fill="#37474f"/>'
          '<circle cx="330" cy="1410" r="64" fill="#212121"/><circle cx="330" cy="1410" r="26" fill="#9e9e9e"/>'
          '<circle cx="750" cy="1410" r="64" fill="#212121"/><circle cx="750" cy="1410" r="26" fill="#9e9e9e"/>')
    g += helezon(540, 1310, 520, 250, kotu=True)
    g += ('<g transform="translate(965 1000)"><rect x="-55" y="-90" width="110" height="140" rx="16" fill="#c62828" stroke="#fff" stroke-width="6"/>'
          '<text y="10" text-anchor="middle" font-size="70">⛽</text></g>'
          + "".join(f'<path d="M{955 + k*14} {1080 + k*60} q-14 26 0 40 q14 -14 0 -40 Z" fill="#8d6e3a"/>' for k in range(3)))
    g += dv.kisi(965, 1990, .62, "kasketli", "bel", "endise", "kisi-dayi")
    return g


dv.KAPAK_GORSEL["bakim"] = kapak_bakim

dv.SAHNELER.update({"bdayi": s_bdayi, "bgiris": s_bgiris, "bbicak": s_bbicak, "bhelezon": s_bhelezon,
                    "bsanziman": s_bsanziman, "bgres": s_bgres, "bkantar": s_bkantar})
dv.ANIM_EK.update({
    "bdayi": lambda p, kt, n: {"kanca": 6, "soru": _kt(kt, "bakımı", 200) - 3},
    "bgiris": lambda p, kt, n: {"disci": _kt(kt, "dişçisi", 30) - 3, "bes": _kt(kt, "beş", 90) - 3},
    "bbicak": lambda p, kt, n: {"k0": _kt(kt, "kör", 30) - 6, "k1": _kt(kt, "kör", 30) + 4, "mazot": _kt(kt, "mazot", 90) - 3,
                                "uzar": _kt(kt, "karıştırma", 110) - 3, "alt": _kt(kt, "alt", 160) - 3, "pratik": _kt(kt, "pratik", 260) - 3},
    "bhelezon": lambda p, kt, n: {"incelir": _kt(kt, "incelir", 60) - 3, "siyirici": _kt(kt, "sıyırıcıdır", 150) - 3,
                                  "guvenlik": _kt(kt, "kazana", 250) - 3},
    "bsanziman": lambda p, kt, n: {"yil": _kt(kt, "yılda", 60) - 3, "akit": _kt(kt, "akıttığın", 150) - 3, "su": _kt(kt, "su", 180) - 3,
                                   "metal": _kt(kt, "metal", 200) - 3, "soyl": _kt(kt, "söylüyordur", 240) - 6},
    "bgres": lambda p, kt, n: {"gresle": _kt(kt, "gresle", 80) - 3, "koru": _kt(kt, "koruyucular", 140) - 3, "zincir": _kt(kt, "zincirleri", 220) - 3},
    "bkantar": lambda p, kt, n: {"sifir": _kt(kt, "sıfırla", 80), "agir": _kt(kt, "ağırlığını", 120), "dogru": _kt(kt, "doğru", 160),
                                 "yanlis": _kt(kt, "yanlışsa", 220) - 3, "fare": _kt(kt, "fareler", 280) - 3},
})
dv.JS_EK += r"""
function kzHelezon(el,t,hiz){ const h=$('.kz .helezon',el); if(!h) return; let s=''; for(let i=0;i<7;i++){ const y=60+i*52, q=Math.sin(t*0.05*hiz+i*0.9);
  s+=`<path d="M0 ${y} Q${(150*q).toFixed(1)} ${y+26} 0 ${y+52}" stroke="#455a64" stroke-width="14" fill="none" stroke-linecap="round"/>`; } h.innerHTML=s; }
Object.assign(SAHNE,{
 bdayi(el,t){ clouds(el,t); sallan(el,t); balon(el,t); poplar(el,t); kzHelezon(el,t,1); },
 bgiris(el,t){ clouds(el,t); poplar(el,t); kzHelezon(el,t,1); },
 bbicak(el,t){ bslk(el,t); poplar(el,t); },
 bhelezon(el,t){ bslk(el,t); poplar(el,t); const A=JSON.parse(el.dataset.a||'{}'), S=A.siyirici??150;
   const z=$('.zoom',el); if(z) z.setAttribute('opacity', t>=S ? (0.6+0.4*Math.sin(t*0.25)).toFixed(2) : 0); },
 bsanziman(el,t){ bslk(el,t); poplar(el,t); const A=JSON.parse(el.dataset.a||'{}'), K=A.akit??150, M=A.metal??200;
   $('.d1',el).setAttribute('transform',`rotate(${t*2} 460 680)`); $('.d2',el).setAttribute('transform',`rotate(${-t*2.8} 610 680)`);
   const r=Math.min(1,Math.max(0,(t-K)/20)); $('.akis',el).setAttribute('opacity', r); $('.yagkap',el).setAttribute('opacity', r*0.95);
   $('.metal',el).setAttribute('opacity', t>=M ? (0.5+0.5*Math.sin(t*0.4)).toFixed(2) : 0); },
 bgres(el,t){ bslk(el,t); poplar(el,t); const A=JSON.parse(el.dataset.a||'{}'), G=A.gresle??80, K=A.koru??140, Z=A.zincir??220;
   $('.tabanca',el).setAttribute('opacity', t>=G ? 1 : 0); $('.koruyucu',el).setAttribute('opacity', Math.min(1,Math.max(0,(t-K)/12)));
   $('.zincir',el).setAttribute('opacity', Math.min(1,Math.max(0,(t-Z)/12))); },
 bkantar(el,t){ bslk(el,t); poplar(el,t); const A=JSON.parse(el.dataset.a||'{}'), S=A.sifir??80, W=A.agir??120, F=A.fare??280;
   const e=$('.ekran',el); const r=Math.min(1,Math.max(0,(t-W)/16));
   e.textContent = t<S ? '1237' : (t<W ? '0' : String(Math.round(50*r)));
   const a=$('.agirlik',el); a.setAttribute('opacity', t>=W-4 ? 1 : 0); a.setAttribute('transform',`translate(0 ${190-(1-r)*200})`);
   $('.fare',el).setAttribute('opacity', t>=F ? 1 : 0); },
});
"""
