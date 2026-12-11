"""Dayı Soruyor — firma tanıtım sahneleri (kullanıcı isteği 30.11.2026: "firmamızın adını ve geniş ürün yelpazemizi duyurma vakti").
Sahneler:
  mbayi   Yüksel Tarım bayisinin önü: tabela + dizili makineler; usta önde, dayı ziyarette
  mkopru  konuya bağlı ürün köprüsü: sitedeki gerçek ürün fotoğrafı + fiyat + satış koşulu rozetleri
          p: urun_ad, urun_alt, foto (yol), fiyat (int, opsiyonel), ikinci_el (bool)
  mimza   kapanış imzası: logo, ürün grupları, Türkiye'ye gönderim, telefonlar, site, takip
Sahne içeriği y <= 1270 (altında konuşan etiketi ve altyazı var).
"""
import base64, pathlib
import dayi_video as dv
import arka
import cizim
from toprak_sahneler import pop, hap, kart, emo, _kt
from yem_sahneler import karma_kazan
import dayi

U = "<!--UST-->"
TELEFON = "0543 509 19 01 · 0535 601 99 17"
SITE = "www.yukseltarimdenizli.com.tr"
# Yalnız sitede gerçekten satılan ürün grupları (meta/urunler, 30.11.2026)
GRUPLAR = [("🚜", "Traktör"), ("⚙️", "Pulluk"), ("🌾", "Mibzer"), ("🐄", "Yem karma"), ("🚛", "Römork"), ("🔧", "Tırmık · Çizel")]


def _uri(yol):
    b = pathlib.Path(yol).read_bytes()
    tur = "png" if str(yol).endswith(".png") else "jpeg"
    return f"data:image/{tur};base64," + base64.b64encode(b).decode()


def bayi_arka():
    """Bayi önü: gök + uzak tepeler + bina/tabela + çakıllı saha."""
    g = '<rect width="1080" height="1920" fill="url(#a_gok)"/>'
    g += arka._bulut(820, 260, .8) + arka._bulut(200, 420, .55)
    g += '<path d="M0 860 Q180 760 380 820 T760 800 T1080 830 L1080 1000 L0 1000 Z" fill="url(#a_dag2)"/>'
    # bina
    g += ('<rect x="40" y="610" width="1000" height="420" fill="#eae3d2"/><rect x="40" y="610" width="1000" height="420" filter="url(#a_doku)" opacity=".25"/>'
          '<rect x="40" y="1000" width="1000" height="30" fill="#cfc6b0"/>'
          + "".join(f'<rect x="{x}" y="800" width="150" height="200" rx="6" fill="#7fb6d9" stroke="#fff" stroke-width="8"/><path d="M{x+75} 800 V1000" stroke="#fff" stroke-width="5"/>' for x in (110, 300, 780))
          + '<rect x="520" y="790" width="200" height="240" fill="#5b6770"/><path d="M520 830 H720 M520 870 H720 M520 910 H720 M520 950 H720 M520 990 H720" stroke="#7b8790" stroke-width="5"/>')
    # tabela
    g += ('<rect x="60" y="560" width="960" height="210" rx="22" fill="#2F5737" stroke="#E2B654" stroke-width="10" filter="url(#golge)"/>'
          '<circle cx="190" cy="665" r="78" fill="#F7F1E3" stroke="#E2B654" stroke-width="6"/><image href="LOGO" x="122" y="597" width="136" height="136"/>'
          '<text x="640" y="652" text-anchor="middle" textLength="700" lengthAdjust="spacingAndGlyphs" font-size="66" font-weight="900" fill="#fff" letter-spacing="2">YÜKSEL TARIM DENİZLİ</text>'
          '<text x="640" y="724" text-anchor="middle" textLength="700" lengthAdjust="spacingAndGlyphs" font-size="35" font-weight="800" fill="#E2B654" letter-spacing="2">TARIM MAKİNELERİ · LS TRACTOR YETKİLİ BAYİİ</text>')
    # bayraklar
    for x in (30, 1050):
        g += f'<rect x="{x-5}" y="470" width="10" height="560" fill="#9e9e9e"/><path d="M{x+5} 480 q60 -20 90 20 q-40 30 -90 120 Z" fill="#E2B654"/>' if x < 500 else \
             f'<rect x="{x-5}" y="470" width="10" height="560" fill="#9e9e9e"/><path d="M{x-5} 480 q-60 -20 -90 20 q40 30 90 120 Z" fill="#2F5737"/>'
    # saha
    g += ('<rect x="0" y="1030" width="1080" height="890" fill="#d8ccb1"/><rect x="0" y="1030" width="1080" height="890" filter="url(#a_doku)" opacity=".45"/>'
          + "".join(f'<ellipse cx="{(k*131)%1080}" cy="{1060+(k*67)%800}" rx="{6+k%4*3}" ry="{3+k%3*2}" fill="#b9ab8c"/>' for k in range(60)))
    # dizili makineler (arka sıra)
    g += f'<g transform="translate(760 1010) scale(.34)">{karma_kazan(0, 0, 1.0)}</g>'
    g += f'<g transform="translate(300 1215) scale(.44)">{cizim.traktor("normal")}<g transform="translate(-235 -120)">{dayi.rotavator(1.0, toprak=False)}</g></g>'
    return g


def s_mbayi(p):
    A = p.get("_a", {})
    g = bayi_arka()
    g += dv.kisi(150, 1960, .92, "kasketli", "bel", "normal", "kisi-dayi")
    g += dv.kisi(900, 1980, .98, "genc", "isaret", "mutlu", "kisi-usta")
    g += U + pop(hap(540, 830, "Denizli'den tüm Türkiye'ye gönderim 🚚", "#14281A", "#FFD54F", 40), A.get("turkiye", 30), 540, 830)
    return g, (540, 900, 1.0, 1.05)


def s_mkopru(p):
    A = p.get("_a", {})
    g = '<rect width="1080" height="1920" fill="#F7F1E3"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#efe5cc"/>' for x, y, r in [(120, 1320, 90), (980, 1300, 140)])
    g += ('<defs><clipPath id="kfoto"><rect x="110" y="380" width="860" height="520" rx="28"/></clipPath></defs>'
          + kart(90, 360, 900, 560, "#fff", 40)
          + f'<g clip-path="url(#kfoto)"><image href="{_uri(p["foto"])}" x="110" y="380" width="860" height="520" preserveAspectRatio="xMidYMid slice"/></g>')
    g += pop('<rect x="90" y="830" width="430" height="86" rx="43" fill="#2F5737" stroke="#E2B654" stroke-width="5"/>'
             '<text x="305" y="887" text-anchor="middle" font-size="38" font-weight="900" fill="#fff">Yüksel Tarım\'da ✅</text>', A.get("var", 6), 305, 873)
    by = 1110
    if p.get("baslayan"):  # kullanıcı uyarısı 07.12.2026: başlayan fiyat BÜYÜK kırmızı bantla
        g += pop('<rect x="190" y="928" width="700" height="72" rx="20" fill="#c62828" stroke="#fff" stroke-width="5" filter="url(#golge)"/>'
                 '<text x="540" y="979" text-anchor="middle" font-size="46" font-weight="900" fill="#fff" letter-spacing="2">BAŞLAYAN FİYATLARLA</text>', A.get("fiyat", 10) + 4, 540, 964)
        g += f'<text x="540" y="1072" text-anchor="middle" font-size="62" font-weight="900" fill="#14281A">{p.get("urun_ad", "")}</text>'
        if p.get("urun_alt"):
            g += f'<text x="540" y="1116" text-anchor="middle" font-size="34" font-weight="800" fill="#6d5c3c">{p["urun_alt"]}</text>'
        by = 1140
    else:
        g += f'<text x="540" y="1000" text-anchor="middle" font-size="70" font-weight="900" fill="#14281A">{p.get("urun_ad", "")}</text>'
        if p.get("urun_alt"):
            g += f'<text x="540" y="1052" text-anchor="middle" font-size="36" font-weight="800" fill="#6d5c3c">{p["urun_alt"]}</text>'
    if p.get("fiyat"):
        f = f'{p["fiyat"]:,}'.replace(",", ".") + (" TL'den" if p.get("baslayan") else " TL")
        g += pop('<rect x="610" y="830" width="380" height="86" rx="43" fill="#E2B654" stroke="#fff" stroke-width="5" filter="url(#golge)"/>'
                 f'<text x="800" y="889" text-anchor="middle" font-size="{44 if p.get("baslayan") else 52}" font-weight="900" fill="#14281A">{f}</text>', A.get("fiyat", 10), 800, 873)
    perks = (["Kredi kartına taksit", "Takas imkânı"] if p.get("ikinci_el") else ["5 yıl kredi", "Kredi kartına taksit", "Takas imkânı"])
    ikon = {"5 yıl kredi": "🏦", "Kredi kartına taksit": "💳", "Takas imkânı": "🔄"}
    xs = [540] if len(perks) == 1 else ([330, 750] if len(perks) == 2 else [205, 540, 875])
    for i, (x, pk) in enumerate(zip(xs, perks)):
        w = 320
        g += pop(f'<rect x="{x-w/2+5}" y="{by}" width="{w-10}" height="120" rx="26" fill="#fff" stroke="#2F5737" stroke-width="4" filter="url(#golge)"/>'
                 + emo(x, by + 56, ikon[pk], 46) + f'<text x="{x}" y="{by+102}" text-anchor="middle" font-size="{28 if len(pk) > 14 else 31}" font-weight="900" fill="#2F5737">{pk}</text>',
                 A.get("perk", 16) + i * 5, x, 1170)
    g += U + dv.baslik(p.get("baslik", "İHTİYACIN VARSA"), "#2F5737")
    return g, (540, 900, 1.0, 1.03)


def s_mimza(p):
    A = p.get("_a", {})
    g = '<rect width="1080" height="1920" fill="#2F5737"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#36633f"/>' for x, y, r in [(100, 760, 120), (1000, 1500, 200), (960, 300, 70)])
    g += '<rect x="0" y="1300" width="1080" height="620" fill="#264a2e"/>'
    g += ('<circle cx="540" cy="330" r="112" fill="#F7F1E3" stroke="#E2B654" stroke-width="8" filter="url(#golge)"/><image href="LOGO" x="440" y="230" width="200" height="200"/>'
          '<text x="540" y="535" text-anchor="middle" font-size="92" font-weight="900" fill="#fff" letter-spacing="3">YÜKSEL TARIM</text>'
          '<text x="540" y="590" text-anchor="middle" font-size="36" font-weight="800" fill="#E2B654" letter-spacing="3">NE LAZIMSA BURADA</text>')
    for i, (e, ad) in enumerate(GRUPLAR):
        x, y = 200 + (i % 3) * 340, 680 + (i // 3) * 104
        g += pop(f'<rect x="{x-160}" y="{y-42}" width="320" height="84" rx="42" fill="#fff" filter="url(#golge)"/>' + emo(x - 112, y + 15, e, 38)
                 + f'<text x="{x+18}" y="{y+12}" text-anchor="middle" font-size="{30 if len(ad) > 10 else 34}" font-weight="900" fill="#2F5737">{ad}</text>',
                 A.get("g0", 6) + i * 4, x, y)
    g += pop('<text x="540" y="928" text-anchor="middle" font-size="42" font-weight="900" fill="#FFD54F">🚚 Denizli\'den tüm Türkiye\'ye gönderim</text>', A.get("tr", 40), 540, 915)
    g += pop(f'<rect x="90" y="975" width="900" height="96" rx="48" fill="#14281A" stroke="#E2B654" stroke-width="5"/>'
             f'<text x="540" y="1038" text-anchor="middle" font-size="46" font-weight="900" fill="#fff">📞 {TELEFON}</text>', A.get("tel", 50), 540, 1023)
    g += f'<text x="540" y="1122" text-anchor="middle" font-size="38" font-weight="800" fill="#E2B654">🌐 {SITE}</text>'
    g += pop('<text x="540" y="1215" text-anchor="middle" font-size="40" font-weight="900" fill="#fff">Traktör Galericiler Sitesi · Denizli 📍</text>', A.get("tel", 50) + 8, 540, 1200)
    return g, (540, 900, 1.0, 1.02)


dv.SAHNELER.update({"mbayi": s_mbayi, "mkopru": s_mkopru, "mimza": s_mimza})
dv.ANIM_EK.update({
    "mbayi": lambda p, kt, n: {"turkiye": _kt(kt, "türkiye", 30) - 3},
    "mkopru": lambda p, kt, n: {"var": 4, "fiyat": 8, "perk": _kt(kt, "kredi", 16) - 2},
    "mimza": lambda p, kt, n: {"g0": 4, "tr": _kt(kt, "denizli", 40) - 3, "tel": _kt(kt, "ara", 60) - 3, "tap": _kt(kt, "takip", n - 40)},
})
dv.JS_EK += r"""
Object.assign(SAHNE,{
 mbayi(el,t){ clouds(el,t); sallan(el,t); poplar(el,t); },
 mkopru(el,t){ pipf(el,t); bslk(el,t); poplar(el,t); },
 mimza(el,t){ poplar(el,t); },
});
"""

def s_mvitrin(p):
    """Ürün çeşitliliği vitrini: sol sütun SIFIR, sağ sütun 2. EL; gerçek site fotoğrafları + kısa etiket.
    p: baslik, alt (üst küçük satır), sifir [[foto, etiket]x3], ikinci [[foto, etiket]x3], perk (alt satır)."""
    A = p.get("_a", {})
    g = '<rect width="1080" height="1920" fill="#F7F1E3"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#efe5cc"/>' for x, y, r in [(120, 1320, 90), (980, 1300, 140)])
    if p.get("alt"):
        g += f'<text x="540" y="368" text-anchor="middle" font-size="34" font-weight="800" fill="#6d5c3c">{p["alt"]}</text>'
    for k, (cx, ad, renk, liste) in enumerate([(275, "SIFIR", "#2F5737", p.get("sifir", [])), (805, "2. EL", "#c26a1b", p.get("ikinci", []))]):
        g += pop(hap(cx, 408, ad, renk, "#fff", 36, 240), A.get("bas", 4) + k * 6, cx, 408)
        for i, (foto, et) in enumerate(liste[:3]):
            y = 462 + i * 238
            cid = f"vt{k}{i}"
            kartg = (f'<defs><clipPath id="{cid}"><rect x="{cx-235}" y="{y}" width="470" height="168" rx="18"/></clipPath></defs>'
                     + kart(cx - 245, y - 10, 490, 228, "#fff", 26)
                     + f'<g clip-path="url(#{cid})"><image href="{_uri(foto)}" x="{cx-235}" y="{y}" width="470" height="168" preserveAspectRatio="xMidYMid slice"/></g>'
                     + f'<text x="{cx}" y="{y+205}" text-anchor="middle" font-size="{30 if len(et) > 22 else 34}" font-weight="900" fill="{renk}">{et}</text>')
            g += pop(kartg, A.get("k0", 10) + (k * 3 + i) * 5, cx, y + 110)
    if p.get("perk"):
        g += pop(hap(540, 1222, p["perk"], "#14281A", "#FFD54F", 32), A.get("perk", 40), 540, 1222)
    g += U + dv.baslik(p.get("baslik", "YEM KARMA ÇEŞİTLERİ"), "#2F5737")
    return g, (540, 900, 1.0, 1.03)


dv.SAHNELER["mvitrin"] = s_mvitrin
dv.ANIM_EK["mvitrin"] = lambda p, kt, n: {"bas": 4, "k0": 10, "perk": _kt(kt, "kredi", 60) - 3}
dv.JS_EK += r"""
Object.assign(SAHNE,{ mvitrin(el,t){ bslk(el,t); poplar(el,t); } });
"""

def s_molcu(p):
    """Ölçü yelpazesi: büyüyen yem karma çizimleri + en küçük/en büyük ölçü (yalnız kullanıcının verdiği uçlar yazılır).
    p: ust, kucuk, buyuk, alt, not_"""
    A = p.get("_a", {})
    g = '<rect width="1080" height="1920" fill="#2F5737"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#36633f"/>' for x, y, r in [(100, 760, 120), (1000, 1500, 200), (960, 300, 70)])
    g += '<rect x="0" y="1300" width="1080" height="620" fill="#264a2e"/>'
    g += pop(hap(540, 400, p.get("ust", "SIFIR İZELMAK"), "#E2B654", "#14281A", 46), A.get("ust", 4), 540, 400)
    g += pop(f'<text x="540" y="585" text-anchor="middle" font-size="120" font-weight="900" fill="#fff">{p.get("kucuk","2,5 m³")} <tspan fill="#FFD54F">➜</tspan> {p.get("buyuk","20 m³")}</text>', A.get("aralik", 12), 540, 545)
    # büyüyen kazanlar (taban çizgisi y=1060)
    for i, sc in enumerate([.16, .22, .29, .37]):
        x = 170 + i * 245 - (i * 10)
        dolu = "".join(f'<circle cx="{-210+(k*53)%420}" cy="{70+(k*41)%330}" r="{14+k%3*4}" fill="{["#e8c547","#7cb342","#8d5a2b"][k%3]}"/>' for k in range(70))
        hel = "".join(f'<path d="M0 {60+j*52} Q{90 if j%2 else -90} {86+j*52} 0 {112+j*52}" stroke="#455a64" stroke-width="16" fill="none" stroke-linecap="round"/>' for j in range(7))
        kz = karma_kazan(0, 0, 1.0).replace("YEM KARMA", "").replace('<g class="yemler"></g>', dolu).replace('<g class="helezon"></g>', hel)
        g += pop(f'<g transform="translate({x} {1060 - 560*sc}) scale({sc})">{kz}</g>', A.get("k0", 20) + i * 6, x, 1000)
    g += '<path d="M90 1085 H990" stroke="#E2B654" stroke-width="6" stroke-dasharray="4 14" stroke-linecap="round"/>'
    g += f'<text x="170" y="1132" text-anchor="middle" font-size="40" font-weight="900" fill="#FFD54F">{p.get("kucuk","2,5 m³")}</text>'
    g += f'<text x="890" y="1132" text-anchor="middle" font-size="40" font-weight="900" fill="#FFD54F">{p.get("buyuk","20 m³")}</text>'
    if p.get("tel"):
        g += pop(f'<text x="540" y="1258" text-anchor="middle" font-size="32" font-weight="900" fill="#fff">📞 {TELEFON}</text>', A.get("not", 60) + 6, 540, 1250)
    if p.get("alt"):
        g += pop(f'<text x="540" y="700" text-anchor="middle" font-size="46" font-weight="900" fill="#E2B654">{p["alt"]}</text>', A.get("alt", 30), 540, 690)
    if p.get("not_"):
        g += pop(hap(540, 1192, p["not_"], "#14281A", "#FFD54F", 34), A.get("not", 60), 540, 1192)
    return g, (540, 900, 1.0, 1.03)


dv.SAHNELER["molcu"] = s_molcu
dv.ANIM_EK["molcu"] = lambda p, kt, n: {"ust": 4, "aralik": 10, "k0": 18, "alt": _kt(kt, "her", 40) - 3, "not": _kt(kt, "sürünüze", 80) - 3}
dv.JS_EK += r"""
Object.assign(SAHNE,{ molcu(el,t){ poplar(el,t); } });
"""

def s_mmarka(p):
    """Marka vitrini: üstte büyük kahraman kart (ör. dönerli), altta iki küçük kart (ör. standart modeller).
    p: baslik, alt, buyuk [foto, etiket, rozet], kucuk [[foto, etiket, rozet] x2], perk, fiyat_not (ops.)"""
    A = p.get("_a", {})
    g = '<rect width="1080" height="1920" fill="#F7F1E3"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#efe5cc"/>' for x, y, r in [(120, 1320, 90), (980, 1300, 140)])
    if p.get("alt"):
        g += f'<text x="540" y="368" text-anchor="middle" font-size="34" font-weight="800" fill="#6d5c3c">{p["alt"]}</text>'
    b = p.get("buyuk")
    if b and p.get("tek"):
        # tek büyük kart (küçük kart yok), beyaz zeminli ürün fotoğrafı kırpılmadan sığdırılır (07.12.2026, Fortis Ares Mini)
        foto, et, roz = (b + ["", ""])[:3]
        kg = kart(80, 395, 920, 770, "#fff", 32) + f'<text x="540" y="1120" text-anchor="middle" font-size="46" font-weight="900" fill="#c62828">{et}</text>'
        sl = p.get("slaytlar")  # [[foto, rozet, "meet"|"slice", bas_sn], ...] sırayla geçen fotoğraflar (07.12.2026)
        if not sl:
            sl = [[foto, roz, "meet", 0]]
        kg += '<defs><clipPath id="mmt"><rect x="100" y="415" width="880" height="640" rx="22"/></clipPath></defs>'
        for i, s_ in enumerate(sl):
            f_, r_, fit, bas = (list(s_) + ["", "meet", 0])[:4]
            son = sl[i + 1][3] if i + 1 < len(sl) else 999
            ic = f'<g clip-path="url(#mmt)"><image href="{_uri(f_)}" x="100" y="415" width="880" height="640" preserveAspectRatio="xMidYMid {fit}"/></g>'
            if r_:
                ic += hap(540, 448, r_, "#c62828", "#fff", 32)
            kg += f'<g class="sly" data-a="{round(bas*30)}" data-b="{round(son*30)}" opacity="{1 if i == 0 else 0}">{ic}</g>'
        g += pop(kg, A.get("b", 8), 540, 780)
        b = None
    if b:
        foto, et, roz = (b + ["", ""])[:3]
        kg = ('<defs><clipPath id="mmb"><rect x="90" y="410" width="900" height="420" rx="24"/></clipPath></defs>' + kart(80, 395, 920, 495, "#fff", 32)
              + f'<g clip-path="url(#mmb)"><image href="{_uri(foto)}" x="90" y="410" width="900" height="420" preserveAspectRatio="xMidYMid slice"/></g>'
              + f'<text x="540" y="872" text-anchor="middle" font-size="46" font-weight="900" fill="#c62828">{et}</text>')
        if roz:
            kg += hap(860, 448, roz, "#c62828", "#fff", 30)
        g += pop(kg, A.get("b", 8), 540, 650)
    for i, k in enumerate(p.get("kucuk", [])[:2]):
        foto, et, roz = (k + ["", ""])[:3]
        cx = 300 + i * 480
        cid = f"mmk{i}"
        kg = (f'<defs><clipPath id="{cid}"><rect x="{cx-215}" y="930" width="430" height="190" rx="18"/></clipPath></defs>' + kart(cx - 225, 920, 450, 255, "#fff", 26)
              + f'<g clip-path="url(#{cid})"><image href="{_uri(foto)}" x="{cx-215}" y="930" width="430" height="190" preserveAspectRatio="xMidYMid slice"/></g>'
              + f'<text x="{cx}" y="1158" text-anchor="middle" font-size="32" font-weight="900" fill="#1565c0">{et}</text>')
        if roz:
            kg += hap(cx + 120, 962, roz, "#1565c0", "#fff", 26)
        g += pop(kg, A.get("k", 30) + i * 6, cx, 1060)
    if p.get("perk"):
        g += pop(hap(540, 1238, p["perk"], "#14281A", "#FFD54F", 32), A.get("perk", 50), 540, 1238)
    g += U + dv.baslik(p.get("baslik", "VİTRİN"), "#2F5737", fs=p.get("baslik_fs", 58))
    return g, (540, 900, 1.0, 1.03)


dv.SAHNELER["mmarka"] = s_mmarka
dv.ANIM_EK["mmarka"] = lambda p, kt, n: {"b": 8, "k": _kt(kt, p.get("k_kelime", "standart"), 40) - 3, "perk": _kt(kt, "kredi", 70) - 3}
dv.JS_EK += r"""
Object.assign(SAHNE,{ mmarka(el,t){ bslk(el,t); poplar(el,t); $$('.sly',el).forEach((g,i)=>{ const a=+g.dataset.a, b=+g.dataset.b; let o=i===0?1:Math.min(1,Math.max(0,(t-a)/8)); if(t>=b+8) o=0; g.setAttribute('opacity',o.toFixed(2)); }); } });
"""
