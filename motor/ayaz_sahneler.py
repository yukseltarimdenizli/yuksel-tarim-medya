"""Dayı Soruyor #23 — Kar yağmadı, buğdayın tehlikede mi? (karsız ayaz; kullanıcı onayı 18.12.2026, storyboard).
Ürün reklamı YOK, yalnız imza.
  azdayi   ayazlı, karsız tarla (kırağı, soğuk ton), titreyen dayı, termometre -12; kanca + balon
  azsoru   usta: buğday dayanıklı ama 4 şeye bakalım; 4 ikon (4.: sağlamı ölü sanma)
  azkar    1. KAR YORGANDIR: kesit; hava -17 / kar üstü -15 / toprak yüzü -1,6 (52 cm kar); 8-10 cm yeter; kar yoksa ayaz iner
  azderece 2. KAÇ DERECEYE DAYANIR: termometre; -10 normal şartlarda; kışa alışmış: -15'e 5-6 gün, -18'e 1 gün (deneme)
  azrisk   2. (devam) ani değişim grafiği; erken ekilip fazla gelişen; fazla azot ↓, fosfor+potas ↑
  azkabar  3. DON KABARMASI: gündüz çözülür/gece donar; buz büyür (%9), toprak kalkar, kök kopar; don kabarması / don kesmesi
  azbogum  4. SARARDI DİYE SÜRME: kahverengi yaprak ≠ ölü, yeşil ≠ canlı; kardeş boğumu: beyaz/açık yeşil sağlam, kahverengi-yumuşak ölü
  aztest   4. (devam) sök → saksı → sula → eve; 3 günde sürgün ✓, 6 günde büyümeyen ✗; ilçe tarıma göster
  azkapanis usta + "Sizin tarlada kar var mı, ayaz mı?" + "Yarın: Don vurdu, sigortan ödemedi mi?" + takip
Kapak: kapak_ayaz (buz mavisi zemin, karsız kırağılı buğday, dev termometre -12°C, büyük üşüyen Hasan Dayı).
Kaynaklar: Bahri Dağdaş Uluslararası Tarımsal Araştırma Enstitüsü dergisi 2005/2 (52 cm kar: hava -17, kar üstü -15, toprak yüzeyi -1,6 °C;
tarlada 8-10 cm kar yeterli; laboratuvarda soğuğa dayanıklı kışlık buğday 3-4 yapraklı dönemde -15'e 5-6 gün, -18'e 24 saat;
don kabarması / don kesmesi; donan suyun hacmi %9 artar; erken ekilen aşırı gelişen daha duyarlı; fazla azot direnci azaltır, fosfor ve potasyum artırır);
Tekirdağ İl Tarım ve Orman Müd. (normal koşullarda -10 °C'ye dayanabilir; ani sıcaklık değişimlerine duyarlı);
Nebraska/UNL EC132 + CropWatch (sağlıklı taç sıkı, açık yeşil, kökler beyaz; ölü kahverengi, yumuşak; bitkiyi toprağıyla sök, saksıya koy,
sula, eve getir; canlıysa 3 gün içinde yeni büyüme; 6 günde büyümeyen ölü sayılır); UMN (taç beyaz/sarı-açık yeşil sağlıklı; kahverengi-yumuşak büyük ihtimalle ölü);
Manitoba/Bayer (kahverengi yaprak kış zararı demek değil, yeşil yaprak da sağ kaldı demek değil). Sahne içeriği y <= 1270.
"""
import dayi_video as dv
import dayi
import arka
import soguk_sahneler as ss
from toprak_sahneler import pop, hap, zemin_krem, _kt
from kardes_sahneler import fide, kok, yaprak

U = "<!--UST-->"
YESIL, KIRMIZI, KOYU, ALTIN, MAVI, BUZ = "#2F5737", "#c62828", "#14281A", "#E2B654", "#1565c0", "#0d47a1"


# ------------------------------------------------------------------ çizimler
def termometre(x, y, s=1.0, deger=-12, cls="", koyu=False):
    """Dikey termometre; (x,y) hazne merkezi. deger: -20..+10 aralığında cıva seviyesi."""
    top_y, alt_y = -560, -60  # +10 .. -20
    lv = alt_y + (deger + 20) / 30 * (top_y - alt_y)
    g = (f'<g class="{cls}" transform="translate({x} {y}) scale({s})">'
         f'<rect x="-46" y="{top_y-50}" width="92" height="{-top_y+60}" rx="46" fill="#fff" stroke="#14281A" stroke-width="8" filter="url(#golge)"/>'
         f'<rect class="civa" x="-20" y="{lv:.0f}" width="40" height="{-lv+10:.0f}" rx="20" fill="#1e88e5"/>'
         '<circle cx="0" cy="20" r="80" fill="#1e88e5" stroke="#14281A" stroke-width="8"/>'
         '<circle cx="-22" cy="-2" r="18" fill="#fff" opacity=".45"/>')
    for d in range(-20, 11, 10):
        yy = alt_y + (d + 20) / 30 * (top_y - alt_y)
        g += (f'<path d="M46 {yy:.0f} h26" stroke="#14281A" stroke-width="6"/>'
              f'<text x="84" y="{yy+12:.0f}" font-size="34" font-weight="900" fill="{'#14281A' if koyu else '#fff'}" stroke="{'none' if koyu else '#14281A'}" stroke-width="6" paint-order="stroke">{(str(d) if d<=0 else '+'+str(d))}</text>')
    return g + '</g>'


def kar_tanesi(x, y, r=22, op=.9):
    g = f'<g transform="translate({x} {y})" stroke="#fff" stroke-width="{max(3, r/6):.0f}" stroke-linecap="round" opacity="{op}">'
    for a in range(0, 180, 60):
        g += f'<path d="M0 {-r} V{r}" transform="rotate({a})"/><path d="M-{r*.35:.0f} {-r*.7:.0f} L0 {-r*.45:.0f} L{r*.35:.0f} {-r*.7:.0f}" fill="none" transform="rotate({a})"/>'
    return g + '</g>'


def kiragi(x0, y0, w, h, n=90, tohum=7):
    import random
    r = random.Random(tohum)
    return "".join(f'<circle cx="{x0 + r.random()*w:.0f}" cy="{y0 + r.random()*h:.0f}" r="{1.5 + r.random()*3.5:.1f}" fill="#fff" opacity="{.5 + r.random()*.5:.2f}"/>' for _ in range(n))


def soguk_zemin():
    """Karsız ayaz: soluk gök, güneşsiz manzara + mavi soğuk ton + tarlada kırağı."""
    g = arka.manzara(gunes=False)
    g += '<rect width="1080" height="1920" fill="#5c8fc7" opacity=".28"/>'
    g += kiragi(0, 1180, 1080, 740, 220)
    return g


def nefes(x, y, cls="nefes"):
    return f'<g class="{cls}" data-x="{x}" data-y="{y}">' + "".join(f'<circle cx="{x + k*22}" cy="{y - k*10}" r="{16 + k*6}" fill="#fff" opacity="{.55 - k*.12:.2f}"/>' for k in range(4)) + '</g>'


def bugday_kesit(x, yer, s=1.0, renk_kok="#e8dcc0", kardes=2, L=150, solgun=False):
    """Toprak yüzeyi yer'de fide + kökler."""
    g = f'<g transform="translate({x} {yer})">' + kok(0, 6, 1.2 * s) + '</g>'
    g += fide(x, yer, s, kardes, False, L)
    if solgun:
        g = g.replace("#6aa84f", "#b59a4a").replace("#4e8a3a", "#9b7f3a")
    return g


def bogum_ciz(x, y, saglam=True, s=1.0):
    """Kardeş boğumu (taç) yakın çekim: kesilmiş sap tabanı + kökler."""
    govde = "#e8f5c8" if saglam else "#7a5a35"
    kenar = "#7cb342" if saglam else "#4e3420"
    kokr = "#d8cfb8" if saglam else "#8d6e4a"
    g = f'<g transform="translate({x} {y}) scale({s})">'
    for dx, a in [(-40, -14), (-14, -4), (12, 6), (38, 16)]:
        g += f'<path d="M{dx} 60 Q{dx+a*3} 150 {dx+a*6} 230" stroke="{kokr}" stroke-width="9" fill="none" stroke-linecap="round"/>'
    g += (f'<path d="M-70 60 Q-80 -10 -40 -60 L-20 -200 H20 L40 -60 Q80 -10 70 60 Q0 90 -70 60 Z" fill="{govde}" stroke="{kenar}" stroke-width="8"/>'
          f'<ellipse cx="0" cy="-200" rx="22" ry="8" fill="{kenar}"/>')
    if saglam:
        g += '<path d="M-30 -20 Q0 -40 30 -20" stroke="#9ccc65" stroke-width="6" fill="none"/>'
    else:
        g += ('<path d="M-36 -10 q12 8 4 22 M14 -30 q10 12 -2 26" stroke="#3e2716" stroke-width="6" fill="none"/>'
              '<ellipse cx="10" cy="20" rx="26" ry="14" fill="#5d4022" opacity=".7"/>')
    return g + '</g>'


def tik_daire(cx, cy, ok=True, r=40):
    if ok:
        return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#2F5737" stroke="#fff" stroke-width="6"/>'
                f'<path d="M{cx-r*.45:.0f} {cy} l{r*.32:.0f} {r*.38:.0f} l{r*.62:.0f} -{r*.72:.0f}" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round"/>')
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#c62828" stroke="#fff" stroke-width="6"/>'
            f'<path d="M{cx-r*.4:.0f} {cy-r*.4:.0f} l{r*.8:.0f} {r*.8:.0f} M{cx+r*.4:.0f} {cy-r*.4:.0f} l-{r*.8:.0f} {r*.8:.0f}" stroke="#fff" stroke-width="9" stroke-linecap="round"/>')


def etiket(x, y, emo, metin, deger, renk, fs=40):
    w = 120 + len(metin) * fs * .52 + len(deger) * fs * .62
    return (f'<g><rect x="{x - w/2:.0f}" y="{y-42}" width="{w:.0f}" height="84" rx="42" fill="#fff" stroke="{renk}" stroke-width="6" filter="url(#golge)"/>'
            f'<text x="{x - w/2 + 22:.0f}" y="{y+15}" font-size="{fs}">{emo}</text>'
            f'<text x="{x - w/2 + 82:.0f}" y="{y+14}" font-size="{fs*.82:.0f}" font-weight="900" fill="#14281A">{metin} <tspan fill="{renk}" font-size="{fs*1.05:.0f}">{deger}</tspan></text></g>')


DORT = [("❄️", "Kar yorgan"), ("🌡️", "Kaç derece?"), ("🧊", "Don kabarması"), ("🌱", "Ölü mü, diri mi?")]


def yarin_karti(p, A, s1, s2):
    """Kapanışta bir sonraki bölümün büyük tanıtım kartı (kullanıcı uyarısı 18.12.2026: küçük hap zayıf kalıyordu)."""
    return pop('<g><rect x="90" y="595" width="900" height="210" rx="34" fill="#0d47a1" stroke="#FFD54F" stroke-width="7" filter="url(#golge)"/>'
               '<text x="540" y="650" text-anchor="middle" font-size="34" font-weight="900" fill="#FFD54F">📺 YARINKİ BÖLÜMDE</text>'
               f'<text x="540" y="714" text-anchor="middle" font-size="48" font-weight="900" fill="#fff">{p.get("yarin1", s1)}</text>'
               f'<text x="540" y="774" text-anchor="middle" font-size="48" font-weight="900" fill="#fff">{p.get("yarin2", s2)}</text></g>', A.get("yarin", 9999), 540, 720)


# ------------------------------------------------------------------ sahneler
def s_azdayi(p):
    A = p.get("_a", {})
    g = soguk_zemin()
    g += termometre(860, 1180, .9, -12)
    g += pop(hap(860, 1290, "−12°C", BUZ, "#fff", 44), 10, 860, 1290)
    g += dv.kisi(300, 2050, 1.42, "kasketli_palto", "bel", "endise", "kisi-dayi")
    g += nefes(470, 1270)
    g += U
    if p.get("kanca"):
        g += pop(hap(540, 196, p["kanca"], KIRMIZI, "#fff", 34), A.get("kanca", 6), 540, 196)
    g += '<g class="balon" data-x="540" data-y="420">' + dayi.balon(70, 250, 940, 300, p.get("balon", ["?"]), 300, 640, 52) + '</g>'
    return g, (400, 900, 1.0, 1.08)


def s_azsoru(p):
    A = p.get("_a", {})
    g = soguk_zemin()
    g += dv.kisi(150, 1960, .92, "kasketli_palto", "bel", "endise", "kisi-dayi")
    g += dv.kisi(915, 1980, .98, "genc_mont", "isaret", "mutlu", "kisi-usta")
    g += U + pop('<g><rect x="90" y="430" width="900" height="130" rx="65" fill="#fff" stroke="#2F5737" stroke-width="7" filter="url(#golge)"/>'
                 '<text x="540" y="516" text-anchor="middle" font-size="48" font-weight="900" fill="#2F5737">🌾 Buğday sandığından dayanıklı!</text></g>', A.get("cek", 9999), 540, 495)
    for i, (e, ad) in enumerate(DORT):
        x = 165 + i * 250
        son = i == 3
        g += pop(f'<g><circle cx="{x}" cy="690" r="74" fill="{KIRMIZI if son else BUZ}" stroke="{ALTIN}" stroke-width="6" filter="url(#golge)"/>'
                 f'<text x="{x}" y="714" text-anchor="middle" font-size="64">{e}</text>'
                 f'<text x="{x}" y="806" text-anchor="middle" font-size="{30 if len(ad) < 14 else 27}" font-weight="900" fill="#14281A" stroke="#fff" stroke-width="6" paint-order="stroke">{ad}</text></g>', A.get("dort", 9999) + i * 6, x, 690)
    g += pop(hap(540, 890, "⭐ 4.: Sağlam buğdayı ölü sanma!", KOYU, "#FFD54F", 38), A.get("bilen", 9999), 540, 890)
    return g, (540, 900, 1.0, 1.05)


def s_azkar(p):
    A = p.get("_a", {})
    g = zemin_krem()
    X0, W, Y0 = 90, 900, 450
    SKY, KAR, TOP = 450, 640, 900   # gök başı, kar üstü, toprak yüzü
    g += (f'<defs><clipPath id="azk"><rect x="{X0}" y="{Y0}" width="{W}" height="700" rx="30"/></clipPath></defs><g clip-path="url(#azk)">'
          f'<rect x="{X0}" y="{SKY}" width="{W}" height="{KAR-SKY}" fill="#bcd6ee"/>'
          f'<rect x="{X0}" y="{TOP}" width="{W}" height="{Y0+700-TOP}" fill="#7a5233"/>' + dv.doku(X0, TOP, W, Y0 + 700 - TOP, .7)
          + f'<path d="M{X0} {TOP} H{X0+W}" stroke="#4a301c" stroke-width="8"/>')
    for k in range(5):
        x = X0 + 110 + k * 170
        g += bugday_kesit(x, TOP, .55, kardes=2, L=170)
    g += (f'<g class="azkarlayer" data-t="{A.get("yoksa", 9999)}"><rect x="{X0}" y="{KAR}" width="{W}" height="{TOP-KAR}" fill="#f4f9ff" opacity=".82"/>'
          + "".join(f'<circle cx="{X0 + (k*83) % W}" cy="{KAR + 20 + (k*47) % (TOP-KAR-30)}" r="{3 + k % 3*2}" fill="#d6e6f5"/>' for k in range(40))
          + f'<path d="M{X0} {KAR} Q{X0+W*.25} {KAR-16} {X0+W*.5} {KAR} T{X0+W} {KAR}" stroke="#d6e6f5" stroke-width="10" fill="none"/></g>')
    # karsız durumda ayaz okları
    g += (f'<g class="azayaz" data-t="{A.get("yoksa", 9999)}" opacity="0">'
          + "".join(f'<g transform="translate({X0 + 120 + k*170} {KAR+40})"><path d="M0 0 V170" stroke="{BUZ}" stroke-width="12" stroke-linecap="round"/><path d="M-26 140 L0 190 L26 140 Z" fill="{BUZ}"/></g>' for k in range(5))
          + kiragi(X0, TOP - 30, W, 40, 60) + '</g>')
    g += '</g>' + f'<rect x="{X0}" y="{Y0}" width="{W}" height="700" rx="30" fill="none" stroke="#5d4630" stroke-width="6"/>'
    g += '<g class="azkarlbl">' + pop(hap(X0 + W - 150, KAR + 40, "52 cm kar", "#78909c", "#fff", 30), A.get("elli", 9999), X0 + W - 150, KAR + 40) + '</g>'
    g += pop(etiket(330, 540, "🌬️", "Hava", "−17°C", BUZ), A.get("hava", 9999), 330, 540)
    g += '<g class="azkarlbl">' + pop(etiket(330, KAR + 120, "❄️", "Karın üstü", "−15°C", BUZ), A.get("ustu", 9999), 330, KAR + 120) + '</g>'
    g += pop(etiket(540, TOP + 110, "🌱", "Toprağın yüzü", "−1,6°C", YESIL), A.get("yuzu", 9999), 540, TOP + 110)
    g += pop(hap(540, 1215, "✅ Tarlada 8–10 cm kar yeter", YESIL, "#fff", 36), A.get("yeter", 9999), 540, 1215)
    g += pop(hap(540, 1215, "❌ Kar yoksa ayaz doğrudan buğdaya iner", KIRMIZI, "#fff", 34), A.get("yoksa", 9999) + 6, 540, 1215)
    g += U + ss.rozet(1, 4, BUZ) + dv.baslik("1. KAR, BUĞDAYIN YORGANI", BUZ)
    return g, (540, 860, 1.0, 1.02)


def s_azderece(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += f'<g class="azterm" data-t0="{A.get("normal", 9999)}" data-t1="{A.get("onbes", 9999)}" data-t2="{A.get("onsekiz", 9999)}">' + termometre(200, 1150, 1.08, 5, koyu=True) + '</g>'
    kart = lambda y, renk, d, s1, s2: (f'<g><rect x="420" y="{y}" width="580" height="190" rx="30" fill="#fff" stroke="{renk}" stroke-width="7" filter="url(#golge)"/>'
                                       f'<text x="450" y="{y+112}" font-size="78" font-weight="900" fill="{renk}">{d}</text>'
                                       f'<text x="{675}" y="{y+82}" font-size="33" font-weight="900" fill="#14281A">{s1}</text>'
                                       f'<text x="{675}" y="{y+136}" font-size="31" font-weight="800" fill="#455a64">{s2}</text></g>')
    g += pop(kart(470, YESIL, "−10°", "Normal şartlarda", "dayanabilir"), A.get("normal", 9999), 710, 565)
    g += pop(hap(700, 720, "❄️ Kışa alışmış buğday · denemede", BUZ, "#fff", 28), A.get("alis", 9999), 700, 720)
    g += pop(kart(780, MAVI, "−15°", "5–6 gün", "dayanmış"), A.get("onbes", 9999), 710, 875)
    g += pop(kart(1000, "#6a1b9a", "−18°", "1 gün", "dayanmış"), A.get("onsekiz", 9999), 710, 1095)
    g += U + ss.rozet(2, 4, MAVI) + dv.baslik("2. KAÇ DERECEYE DAYANIR?", MAVI)
    return g, (540, 860, 1.0, 1.02)


def s_azrisk(p):
    A = p.get("_a", {})
    g = zemin_krem()
    # ani değişim grafiği
    g += pop('<g><rect x="90" y="450" width="900" height="380" rx="30" fill="#fff" stroke="#c62828" stroke-width="7" filter="url(#golge)"/>'
             '<text x="540" y="512" text-anchor="middle" font-size="40" font-weight="900" fill="#c62828">⚠️ Asıl tehlike: ani değişim</text>'
             '<line x1="150" y1="680" x2="930" y2="680" stroke="#b0bec5" stroke-width="4" stroke-dasharray="14 10"/>'
             '<text x="150" y="712" font-size="26" font-weight="800" fill="#78909c">0°C</text>'
             '<path class="azcizgi" d="M150 650 C240 600 300 590 380 600 S520 570 600 580 Q660 585 690 640 L760 790 Q780 800 930 790" stroke="#c62828" stroke-width="10" fill="none" stroke-linecap="round" stroke-dasharray="1100" stroke-dashoffset="1100"/>'
             '<text x="330" y="566" text-anchor="middle" font-size="34" font-weight="900" fill="#e65100">☀️ ılık günler</text>'
             '<text x="820" y="760" text-anchor="middle" font-size="34" font-weight="900" fill="#0d47a1">🥶 sert ayaz</text></g>', A.get("ani", 9999), 540, 640)
    g += pop('<g><rect x="90" y="870" width="900" height="150" rx="30" fill="#fff" stroke="#e65100" stroke-width="7" filter="url(#golge)"/>'
             '<text x="140" y="968" font-size="62">🌱</text>'
             '<text x="230" y="936" font-size="38" font-weight="900" fill="#14281A">Erken ekilip fazla gelişen</text>'
             '<text x="230" y="990" font-size="38" font-weight="900" fill="#e65100">buğday daha çok üşür</text></g>', A.get("erken", 9999), 540, 945)
    g += pop('<g><rect x="90" y="1060" width="436" height="190" rx="30" fill="#fff" stroke="#c62828" stroke-width="7" filter="url(#golge)"/>'
             '<text x="308" y="1130" text-anchor="middle" font-size="38" font-weight="900" fill="#14281A">🧪 Fazla azot</text>'
             '<text x="308" y="1200" text-anchor="middle" font-size="40" font-weight="900" fill="#c62828">⬇ direnç</text></g>', A.get("azot", 9999), 308, 1155)
    g += pop('<g><rect x="554" y="1060" width="436" height="190" rx="30" fill="#fff" stroke="#2F5737" stroke-width="7" filter="url(#golge)"/>'
             '<text x="772" y="1130" text-anchor="middle" font-size="38" font-weight="900" fill="#14281A">🧪 Fosfor + potas</text>'
             '<text x="772" y="1200" text-anchor="middle" font-size="40" font-weight="900" fill="#2F5737">⬆ direnç</text></g>', A.get("fosfor", 9999), 772, 1155)
    g += U + ss.rozet(2, 4, MAVI) + dv.baslik("2. KAÇ DERECEYE DAYANIR?", MAVI)
    return g, (540, 860, 1.0, 1.02)


def s_azkabar(p):
    A = p.get("_a", {})
    g = zemin_krem()
    X0, W, Y0, H, TOP = 90, 900, 450, 640, 700
    g += (f'<defs><clipPath id="azkb"><rect x="{X0}" y="{Y0}" width="{W}" height="{H}" rx="30"/></clipPath></defs><g clip-path="url(#azkb)">'
          f'<rect class="azgok" x="{X0}" y="{Y0}" width="{W}" height="{TOP-Y0}" fill="#bcd6ee"/>'
          f'<g class="azgunes"><circle cx="{X0+120}" cy="{Y0+110}" r="56" fill="#FFD54F"/><text x="{X0+190}" y="{Y0+126}" font-size="40" font-weight="900" fill="#e65100">Gündüz çözülür</text></g>'
          f'<g class="azay" opacity="0"><circle cx="{X0+120}" cy="{Y0+110}" r="52" fill="#eceff1"/><circle cx="{X0+142}" cy="{Y0+96}" r="46" fill="#1a237e"/><text x="{X0+190}" y="{Y0+126}" font-size="40" font-weight="900" fill="#fff">Gece donar</text></g>'
          f'<g class="azkalk" data-t="{A.get("kalk", 9999)}">'
          f'<rect x="{X0}" y="{TOP}" width="{W}" height="{Y0+H-TOP+80}" fill="#7a5233"/>' + dv.doku(X0, TOP, W, H, .7)
          + f'<path d="M{X0} {TOP} H{X0+W}" stroke="#4a301c" stroke-width="8"/>'
          + fide(760, TOP, .9, 2, False, 190)
          + f'<g class="azbuz" opacity="0">' + "".join(f'<rect x="{X0 + 60 + (k*137) % (W-120)}" y="{TOP + 70 + (k*61) % 200}" width="{70 + k%3*30}" height="18" rx="9" fill="#90caf9" stroke="#e3f2fd" stroke-width="3"/>' for k in range(12)) + '</g>'
          + '</g>')
    # kök: üst parça kalkar, alt parça yerinde kalır
    g += (f'<g class="azkokust" data-t="{A.get("kalk", 9999)}" stroke="#e8dcc0" stroke-width="6" fill="none" stroke-linecap="round">'
          f'<path d="M760 {TOP+6} Q740 {TOP+70} 720 {TOP+120}"/><path d="M760 {TOP+6} Q780 {TOP+70} 810 {TOP+116}"/><path d="M760 {TOP+6} V{TOP+128}"/></g>'
          f'<g stroke="#e8dcc0" stroke-width="6" fill="none" stroke-linecap="round" opacity=".9"><path d="M718 {TOP+124} Q700 {TOP+220} 670 {TOP+300}"/><path d="M812 {TOP+120} Q840 {TOP+210} 870 {TOP+290}"/><path d="M760 {TOP+132} V{TOP+320}"/></g>')
    g += pop(f'<g><text x="850" y="{TOP+150}" font-size="58">✂️</text></g>', A.get("kopar", 9999), 870, TOP + 140)
    g += '</g>' + f'<rect x="{X0}" y="{Y0}" width="{W}" height="{H}" rx="30" fill="none" stroke="#5d4630" stroke-width="6"/>'
    g += pop(hap(330, TOP + 40, "💧→🧊 Buz olunca %9 büyür", BUZ, "#fff", 30), A.get("buz", 9999), 330, TOP + 40)
    g += pop(hap(330, 1150, "⬆️ Don kabarması", MAVI, "#fff", 38), A.get("kabarma", 9999), 330, 1150)
    g += pop(hap(760, 1150, "✂️ Don kesmesi", KIRMIZI, "#fff", 38), A.get("kesme", 9999), 760, 1150)
    g += pop(hap(540, 1250, "Toprak kalkar, kök kopar", KOYU, "#FFD54F", 34), A.get("kopar", 9999) + 8, 540, 1250)
    g += U + ss.rozet(3, 4, "#6a1b9a") + dv.baslik("3. GÖRÜNMEYEN TEHLİKE", "#6a1b9a")
    return g, (540, 860, 1.0, 1.02)


def s_azbogum(p):
    A = p.get("_a", {})
    g = zemin_krem()
    # yapraklar: kahverengi ≠ ölü, yeşil ≠ canlı
    for i, (x, renk, s1, s2) in enumerate([(300, "#8d6e4a", "Kahverengi yaprak", "≠ öldü"), (780, "#6aa84f", "Yeşil yaprak", "≠ yaşıyor")]):
        g += pop(f'<g><rect x="{x-220}" y="450" width="440" height="300" rx="30" fill="#fff" stroke="#90a4ae" stroke-width="6" filter="url(#golge)"/>'
                 f'<g transform="translate({x} 640)">' + yaprak(-30, 150, 34, renk) + yaprak(40, 130, 30, renk) + '</g>'
                 f'<text x="{x}" y="682" text-anchor="middle" font-size="34" font-weight="900" fill="#14281A">{s1}</text>'
                 f'<text x="{x}" y="730" text-anchor="middle" font-size="40" font-weight="900" fill="#c62828">{s2}</text></g>',
                 A.get("kahve" if i == 0 else "yesil", 9999), x, 600)
    g += pop(hap(540, 810, "🔍 Asıl bakılacak yer: kardeş boğumu", KOYU, "#FFD54F", 36), A.get("bogum", 9999), 540, 810)
    for i, (x, ok, s1, s2) in enumerate([(300, True, "Beyaz / açık yeşil", "sağlam"), (780, False, "Kahverengi, yumuşak", "kışı atlatamamış")]):
        g += pop(f'<g><rect x="{x-220}" y="870" width="440" height="390" rx="30" fill="#fff" stroke="{YESIL if ok else KIRMIZI}" stroke-width="7" filter="url(#golge)"/>'
                 + bogum_ciz(x, 1060, ok, .5)
                 + f'<text x="{x}" y="1200" text-anchor="middle" font-size="32" font-weight="900" fill="#14281A">{s1}</text>'
                 f'<text x="{x}" y="1242" text-anchor="middle" font-size="34" font-weight="900" fill="{YESIL if ok else KIRMIZI}">{s2}</text>'
                 + tik_daire(x + 170, 920, ok, 34) + '</g>', A.get("beyaz" if ok else "kahverengi", 9999), x, 1065)
    g += U + ss.rozet(4, 4, KIRMIZI) + dv.baslik("4. SARARDI DİYE SÜRME!", KIRMIZI)
    return g, (540, 860, 1.0, 1.02)


ADIM = [("🪏", "Toprağıyla sök", "sok"), ("🪴", "Saksıya koy", "saksi"), ("💧", "Sula", "sula"), ("🏠", "Eve getir", "eve")]


def s_aztest(p):
    A = p.get("_a", {})
    g = zemin_krem()
    for i, (e, t, k) in enumerate(ADIM):
        x = 180 + i * 240
        g += pop(f'<g><circle cx="{x}" cy="560" r="92" fill="#fff" stroke="{YESIL}" stroke-width="7" filter="url(#golge)"/>'
                 f'<text x="{x}" y="590" text-anchor="middle" font-size="84">{e}</text>'
                 f'<circle cx="{x-66}" cy="490" r="26" fill="{ALTIN}"/><text x="{x-66}" y="500" text-anchor="middle" font-size="30" font-weight="900" fill="#14281A">{i+1}</text>'
                 f'<text x="{x}" y="696" text-anchor="middle" font-size="31" font-weight="900" fill="#14281A">{t}</text></g>', A.get(k, 9999), x, 560)
        if i < 3:
            g += pop(f'<path d="M{x+100} 560 h36 m-14 -14 l14 14 l-14 14" stroke="#90a4ae" stroke-width="7" fill="none" stroke-linecap="round"/>', A.get(ADIM[i+1][2], 9999), x + 118, 560)
    g += pop('<g><rect x="90" y="760" width="900" height="170" rx="30" fill="#fff" stroke="#2F5737" stroke-width="7" filter="url(#golge)"/>'
             '<text x="150" y="866" font-size="64">🌱</text><text x="250" y="836" font-size="40" font-weight="900" fill="#14281A">3 gün içinde yeni sürgün</text>'
             '<text x="250" y="892" font-size="38" font-weight="900" fill="#2F5737">→ canlı</text>' + tik_daire(920, 845, True, 40) + '</g>', A.get("uc", 9999), 540, 845)
    g += pop('<g><rect x="90" y="960" width="900" height="170" rx="30" fill="#fff" stroke="#c62828" stroke-width="7" filter="url(#golge)"/>'
             '<text x="150" y="1066" font-size="64">⏳</text><text x="250" y="1036" font-size="40" font-weight="900" fill="#14281A">6 günde büyümüyorsa</text>'
             '<text x="250" y="1092" font-size="38" font-weight="900" fill="#c62828">→ ölü sayılır</text>' + tik_daire(920, 1045, False, 40) + '</g>', A.get("alti", 9999), 540, 1045)
    g += pop(hap(540, 1215, "👨‍🌾 Karar vermeden ilçe tarıma göster", KOYU, "#FFD54F", 34), A.get("karar", 9999), 540, 1215)
    g += U + ss.rozet(4, 4, KIRMIZI) + dv.baslik("4. BİR AVUÇ BUĞDAYI EVE GETİR", KIRMIZI, fs=52)
    return g, (540, 860, 1.0, 1.02)


def s_azkapanis(p):
    A = p.get("_a", {})
    g = '<rect width="1080" height="1920" fill="#2F5737"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#36633f"/>' for x, y, r in [(100, 700, 120), (1000, 1500, 200), (960, 300, 70)])
    g += '<rect x="0" y="1300" width="1080" height="620" fill="#264a2e"/>'
    g += ('<text x="540" y="400" text-anchor="middle" font-size="58" font-weight="900" fill="#fff">Sizin tarlada kar var mı,</text>'
          '<text x="540" y="480" text-anchor="middle" font-size="58" font-weight="900" fill="#FFD54F">ayaz mı? 🥶</text>'
          '<text x="540" y="568" text-anchor="middle" font-size="44" font-weight="800" fill="#fff">Yorumlara yazın 💬</text>')
    g += yarin_karti(p, A, "Don vurdu,", "sigortan neden ödemedi? 🤔")
    g += dv.kisi(300, 1860, .95, "genc_mont", "salla", "mutlu", "kisi-usta")
    g += ('<g class="takip" transform="translate(600 880)"><rect class="btn" width="400" height="110" rx="55" fill="#FE2C55" filter="url(#golge)"/>'
          '<text class="btnyazi" x="200" y="74" text-anchor="middle" font-size="50" font-weight="900" fill="#fff">+ Takip et</text><text class="el" x="230" y="200" font-size="110">👆</text></g>')
    return g, (540, 1100, 1.0, 1.03)


def s_aztepki(p):
    g = soguk_zemin()
    g += dv.kisi(820, 1420, .8, "genc_mont", "basparmak", "mutlu", "kisi-usta")
    g += dv.kisi(300, 1700, 1.1, "kasketli_palto", "basparmak", "mutlu", "kisi-dayi")
    g += nefes(420, 760)
    g += U + '<g class="balon" data-x="540" data-y="380">' + dayi.balon(60, 230, 960, 280, p.get("balon", ["?"]), 280, 600, 62) + '</g>'
    return g, (540, 1100, 1.1, 1.0)


def kapak_ayaz(p):
    """Konuya özel kapak: buz mavisi zemin; karsız, kırağılı buğday sırası; dev termometre -12°C; büyük üşüyen Hasan Dayı."""
    g = ('<defs><linearGradient id="ka_z" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#06213f"/><stop offset=".6" stop-color="#1c5d93"/><stop offset="1" stop-color="#5d9ed1"/></linearGradient></defs>'
         '<rect width="1080" height="1920" fill="url(#ka_z)"/>'
         + "".join(kar_tanesi(x, y, r, .35) for x, y, r in [(120, 760, 34), (980, 820, 28), (200, 1060, 22), (900, 1120, 40), (560, 900, 18)]))
    g += '<path d="M0 1250 Q540 1210 1080 1250 V1340 H0 Z" fill="#6d4c33"/><path d="M0 1250 Q540 1210 1080 1250" stroke="#e3f2fd" stroke-width="10" fill="none"/>'
    for k, x in enumerate([90, 230, 370, 510]):
        g += fide(x, 1240 - (k % 2) * 6, 1.0, 2, False, 170)
    g += kiragi(0, 1080, 640, 180, 120, 3)
    g += termometre(600, 1230, 1.0, -12)
    g += ('<g transform="translate(300 1000)"><rect x="-120" y="-56" width="240" height="112" rx="30" fill="#c62828" stroke="#fff" stroke-width="8"/>'
          '<text y="28" text-anchor="middle" font-size="76" font-weight="900" fill="#fff">−12°C</text></g>')
    g += dv.kisi(850, 2000, .95, "kasketli_palto", "bel", "endise", "kisi-dayi")
    return g


dv.KAPAK_GORSEL["ayaz"] = kapak_ayaz

dv.SAHNELER.update({"azdayi": s_azdayi, "azsoru": s_azsoru, "azkar": s_azkar, "azderece": s_azderece, "azrisk": s_azrisk,
                    "azkabar": s_azkabar, "aztepki": s_aztepki, "azbogum": s_azbogum, "aztest": s_aztest, "azkapanis": s_azkapanis})
dv.ANIM_EK.update({
    "azdayi": lambda p, kt, n: {"kanca": 6},
    "azsoru": lambda p, kt, n: {"cek": 4, "dort": _kt(kt, "dört", 60) - 3, "bilen": _kt(kt, "dördüncüsünü", 100) - 3},
    "azkar": lambda p, kt, n: {"elli": _kt(kt, "elli", 40) - 3, "hava": _kt(kt, "hava", 70) - 3, "ustu": _kt(kt, "üstü", 110) - 3,
                               "yuzu": _kt(kt, "toprağın", 140) - 3, "yeter": _kt(kt, "sekiz", 180) - 3, "yoksa": _kt(kt, "yoksa", 230) - 3},
    "azderece": lambda p, kt, n: {"normal": _kt(kt, "normal", 20) - 3, "alis": _kt(kt, "kışa", 80) - 3,
                                  "onbes": _kt(kt, "beşe", 120) - 3, "onsekiz": _kt(kt, "sekize", 160) - 3},
    "azrisk": lambda p, kt, n: {"ani": _kt(kt, "asıl", 10) - 3, "erken": _kt(kt, "erken", 80) - 3,
                                "azot": _kt(kt, "fazla", 130) - 3, "fosfor": _kt(kt, "fosfor", 170) - 3},
    "azkabar": lambda p, kt, n: {"gece": _kt(kt, "gece", 60) - 3, "buz": _kt(kt, "buz", 100) - 3, "kalk": _kt(kt, "kalkar", 120) - 6,
                                 "kopar": _kt(kt, "kopar", 140) - 3, "kabarma": _kt(kt, "buna", 170) - 3, "kesme": _kt(kt, "kökün", 200) - 3},
    "azbogum": lambda p, kt, n: {"kahve": _kt(kt, "kahverengi", 30) - 3, "yesil": _kt(kt, "yeşil", 80) - 3, "bogum": _kt(kt, "asıl", 120) - 3,
                                 "beyaz": _kt(kt, "beyaz", 160) - 3, "kahverengi": _kt(kt, "yumuşaksa", 200) - 8},
    "aztest": lambda p, kt, n: {"sok": _kt(kt, "sök", 20) - 3, "saksi": _kt(kt, "saksıya", 40) - 3, "sula": _kt(kt, "sula", 60) - 3,
                                "eve": _kt(kt, "eve", 80) - 3, "uc": _kt(kt, "üç", 110) - 3, "alti": _kt(kt, "altı", 150) - 3, "karar": _kt(kt, "karar", 200) - 3},
    "azkapanis": lambda p, kt, n: {"yarin": _kt(kt, "yarınki", 60) - 3, "tap": _kt(kt, "takip", n - 40)},
})
dv.JS_EK += r"""
function sallan2(el,t){ $$('.kisi-usta',el).forEach(g=>{ const x=+g.dataset.x,y=+g.dataset.y,s=+g.dataset.s; g.setAttribute('transform',`translate(${x} ${(y+Math.sin(t*0.08)*4*s).toFixed(1)}) scale(${s})`); }); }
function titre(el,t,zip){ $$('.kisi-dayi',el).forEach(g=>{ const x=+g.dataset.x,y=+g.dataset.y,s=+g.dataset.s; const j=(Math.sin(t*3.1)*3.2+Math.sin(t*5.7)*1.6)*s, z=zip?Math.abs(Math.sin(t*0.5))*-10:0;
   g.setAttribute('transform',`translate(${(x+j).toFixed(1)} ${(y+z).toFixed(1)}) rotate(${(Math.sin(t*4.3)*0.6).toFixed(2)} 0 0) scale(${s})`); }); }
function nefesA(el,t){ const n=$('.nefes',el); if(n){ const q=(t%45)/45; n.setAttribute('opacity',(Math.sin(q*Math.PI)).toFixed(2)); n.setAttribute('transform',`translate(${q*30} ${-q*40})`); } }
Object.assign(SAHNE,{
 aztepki(el,t){ clouds(el,t); balon(el,t); titre(el,t,true); nefesA(el,t); },
 azdayi(el,t){ clouds(el,t); balon(el,t); poplar(el,t); titre(el,t,false);
   const n=$('.nefes',el); if(n){ const q=(t%45)/45; n.setAttribute('opacity',(Math.sin(q*Math.PI)).toFixed(2)); n.setAttribute('transform',`translate(${q*30} ${-q*40})`); } },
 azsoru(el,t){ clouds(el,t); poplar(el,t); titre(el,t,false); sallan2(el,t); },
 azkar(el,t){ bslk(el,t); poplar(el,t); const k=$('.azkarlayer',el), a=$('.azayaz',el); if(k){ const T=+k.dataset.t; const q=Math.max(0,Math.min(1,(t-T)/14)); k.setAttribute('opacity',(1-q).toFixed(2)); $$('.azkarlbl',el).forEach(l=>l.setAttribute('opacity',(1-q).toFixed(2))); if(a){ a.setAttribute('opacity',q.toFixed(2)); a.setAttribute('transform',`translate(0 ${((t-T)%20)*1.5*q})`); } } },
 azderece(el,t){ bslk(el,t); poplar(el,t); const g=$('.azterm',el); if(g){ const c=$('.civa',g); const T0=+g.dataset.t0, T1=+g.dataset.t1, T2=+g.dataset.t2;
   let d=5; const ad=(a,b,T)=>{ const q=Math.max(0,Math.min(1,(t-T)/16)); return a+(b-a)*(1-Math.pow(1-q,3)); };
   if(t>=T0) d=ad(5,-10,T0); if(t>=T1) d=ad(-10,-15,T1); if(t>=T2) d=ad(-15,-18,T2);
   const lv=-60+(d+20)/30*(-500); c.setAttribute('y',lv.toFixed(0)); c.setAttribute('height',(-lv+10).toFixed(0)); } },
 azrisk(el,t){ bslk(el,t); poplar(el,t); const c=$('.azcizgi',el); if(c){ const A=JSON.parse(el.dataset.a||'{}'), T=A.ani??0; const q=Math.max(0,Math.min(1,(t-T-6)/40)); c.setAttribute('stroke-dashoffset',(1100*(1-q)).toFixed(0)); } },
 azkabar(el,t){ bslk(el,t); poplar(el,t); const A=JSON.parse(el.dataset.a||'{}'), G=A.gece??9999, K=A.kalk??9999;
   const gece = t>=G ? (Math.floor((t-G)/36)%2===0) : false; const gg=$('.azgok',el); if(gg) gg.setAttribute('fill', gece?'#1a237e':'#bcd6ee');
   const gu=$('.azgunes',el), ay=$('.azay',el); if(gu) gu.setAttribute('opacity', gece?0:1); if(ay) ay.setAttribute('opacity', gece?1:0);
   const bz=$('.azbuz',el); if(bz){ const qb=Math.max(0,Math.min(1,(t-(A.buz??9999))/12)); bz.setAttribute('opacity',qb.toFixed(2)); }
   const q=Math.max(0,Math.min(1,(t-K)/18)); const dy=-34*(1-Math.pow(1-q,3)); $$('.azkalk, .azkokust',el).forEach(g=>g.setAttribute('transform',`translate(0 ${dy.toFixed(1)})`)); },
 azbogum(el,t){ bslk(el,t); poplar(el,t); },
 aztest(el,t){ bslk(el,t); poplar(el,t); },
 azkapanis(el,t){ SAHNE.mkapanis(el,t); poplar(el,t); },
});
"""
