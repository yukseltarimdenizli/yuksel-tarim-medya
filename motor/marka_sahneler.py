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
          '<text x="610" y="660" text-anchor="middle" font-size="92" font-weight="900" fill="#fff" letter-spacing="3">YÜKSEL TARIM</text>'
          '<text x="610" y="728" text-anchor="middle" font-size="40" font-weight="800" fill="#E2B654" letter-spacing="4">TARIM MAKİNELERİ · DENİZLİ</text>')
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
    g += f'<text x="540" y="1000" text-anchor="middle" font-size="70" font-weight="900" fill="#14281A">{p.get("urun_ad", "")}</text>'
    if p.get("urun_alt"):
        g += f'<text x="540" y="1052" text-anchor="middle" font-size="36" font-weight="800" fill="#6d5c3c">{p["urun_alt"]}</text>'
    if p.get("fiyat"):
        f = f'{p["fiyat"]:,}'.replace(",", ".") + " TL"
        g += pop('<rect x="610" y="830" width="380" height="86" rx="43" fill="#E2B654" stroke="#fff" stroke-width="5" filter="url(#golge)"/>'
                 f'<text x="800" y="889" text-anchor="middle" font-size="52" font-weight="900" fill="#14281A">{f}</text>', A.get("fiyat", 10), 800, 873)
    perks = (["Kredi kartına taksit", "Takas imkânı"] if p.get("ikinci_el") else ["5 yıl kredi", "Kredi kartına taksit", "Takas imkânı"])
    ikon = {"5 yıl kredi": "🏦", "Kredi kartına taksit": "💳", "Takas imkânı": "🔄"}
    xs = [540] if len(perks) == 1 else ([330, 750] if len(perks) == 2 else [205, 540, 875])
    for i, (x, pk) in enumerate(zip(xs, perks)):
        w = 320
        g += pop(f'<rect x="{x-w/2+5}" y="1110" width="{w-10}" height="120" rx="26" fill="#fff" stroke="#2F5737" stroke-width="4" filter="url(#golge)"/>'
                 + emo(x, 1166, ikon[pk], 46) + f'<text x="{x}" y="1212" text-anchor="middle" font-size="{28 if len(pk) > 14 else 31}" font-weight="900" fill="#2F5737">{pk}</text>',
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
    g += ('<g class="takip" transform="translate(340 1150)"><rect class="btn" width="400" height="104" rx="52" fill="#FE2C55" filter="url(#golge)"/>'
          '<text class="btnyazi" x="200" y="70" text-anchor="middle" font-size="48" font-weight="900" fill="#fff">+ Takip et</text><text class="el" x="230" y="190" font-size="100">👆</text></g>')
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
 mimza(el,t){ poplar(el,t); const A=JSON.parse(el.dataset.a||'{}'), TP=A.tap??60, tap=t-TP, bas=tap>0&&tap<8, ya=tap>=4; const elx=$('.el',el);
   elx.setAttribute('transform',`translate(${(1-ease((t-TP+30)/22))*-160} ${(1-ease((t-TP+30)/22))*220 + (bas?-12:0)})`); elx.setAttribute('opacity', ease((t-TP+32)/6));
   $('.btn',el).setAttribute('fill', ya?'#43a047':'#FE2C55'); $('.btnyazi',el).textContent = ya?'✓ Takip edildi':'+ Takip et'; },
});
"""
