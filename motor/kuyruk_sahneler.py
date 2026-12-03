"""Dayı Soruyor #10 — kuyruk mili (PTO) sahneleri.
  qdayi   dayı titreyen traktör + rotavatörün önünde; kanca + balon
  qdevir  1. DEVİR: 540 / 1000 ibresi, dönen mil ucu (saniyede 9 tur), makine etiketi, 2 kat hız uyarısı
  qdis    2. DİŞLER: 6 dişli (540) ve 21 dişli (1000) mil ucu; "ara parçayla zorlama"
  qgaz    3. GAZ: motor devir göstergesi, kuyruk mili işareti, kılavuz; "zorlama"
  qcatal  4. KARDAN ÇATALLARI: aynı hiza ✅ / ters ❌ (titreme), güvenlik muhafazası
Sahne içeriği y <= 1270.
"""
import math
import dayi_video as dv
import dayi
import arka
import soguk_sahneler as ss
from toprak_sahneler import pop, hap, emo, zemin_krem, _kt
from cizim import traktor, disli

U = "<!--UST-->"
YESIL, KIRMIZI = "#2F5737", "#c62828"


def mil_ucu(r, dis, renk="#90a4ae"):
    """Kuyruk mili uç kesiti: dişli (spline) daire. (0,0) merkez."""
    pts = []
    for k in range(dis * 2):
        a = math.pi * k / dis
        rr = r if k % 2 == 0 else r * (.86 if dis > 10 else .78)
        for d in (-math.pi / dis / 2.4, math.pi / dis / 2.4):
            pts.append(f"{math.cos(a+d)*rr:.1f},{math.sin(a+d)*rr:.1f}")
    return (f'<circle r="{r*1.18:.0f}" fill="#37474f"/><polygon points="{" ".join(pts)}" fill="{renk}" stroke="#455a64" stroke-width="3"/>'
            f'<circle r="{r*.32:.0f}" fill="#546e7a"/><rect x="-6" y="{-r*1.1:.0f}" width="12" height="{r*.35:.0f}" rx="4" fill="#FFD54F"/>')


def s_qdayi(p):
    A = p.get("_a", {})
    g = arka.manzara()
    g += (f'<g class="titre" transform="translate(700 1150) scale(.5)">{traktor("endise")}'
          f'<g transform="translate(-235 -120)">{dayi.rotavator(1.0)}</g></g>')
    for k, (x, y) in enumerate([(430, 1010), (900, 930), (560, 880)]):
        g += f'<text class="titrek" x="{x}" y="{y}" font-size="54" font-weight="900" fill="#c62828" opacity=".85">{"~" * 3}</text>'
    g += dv.kisi(260, 2050, 1.42, "kasketli", "bel", "endise", "kisi-dayi")
    g += U
    if p.get("kanca"):
        g += pop(hap(540, 196, p["kanca"], KIRMIZI, "#fff", 40), A.get("kanca", 6), 540, 196)
    g += '<g class="balon" data-x="540" data-y="420">' + dayi.balon(70, 250, 940, 300, p.get("balon", ["?"]), 300, 640, 52) + '</g>'
    return g, (340, 860, 1.0, 1.12)


def s_qdevir(p):
    A = p.get("_a", {})
    g = zemin_krem()
    cx, cy, r = 540, 860, 290
    g += f'<path d="M{cx-r-30} {cy+20} A{r+30} {r+30} 0 0 1 {cx+r+30} {cy+20} Z" fill="#263238" filter="url(#golge)"/>'
    g += f'<path d="M{cx-r} {cy+10} A{r} {r} 0 0 1 {cx+r} {cy+10} Z" fill="#fdfaf2"/>'
    for v in range(0, 1201, 100):
        a = math.radians(-90 + v / 1200 * 180); big = v in (540, 1000)
        r1 = r * (.72 if big else .86)
        g += f'<path d="M{cx+math.sin(a)*r1:.1f} {cy-math.cos(a)*r1:.1f} L{cx+math.sin(a)*r*.95:.1f} {cy-math.cos(a)*r*.95:.1f}" stroke="#455a64" stroke-width="4"/>'
    for v, c in ((540, YESIL), (1000, KIRMIZI)):
        a = math.radians(-90 + v / 1200 * 180)
        g += f'<path d="M{cx+math.sin(a)*r*.70:.1f} {cy-math.cos(a)*r*.70:.1f} L{cx+math.sin(a)*r*.97:.1f} {cy-math.cos(a)*r*.97:.1f}" stroke="{c}" stroke-width="16" stroke-linecap="round"/>'
        lx, ly = cx + math.sin(a) * (r + 95), cy - math.cos(a) * (r + 95)
        g += (f'<rect x="{lx-80:.0f}" y="{ly-40:.0f}" width="160" height="80" rx="40" fill="{c}"/>'
              f'<text x="{lx:.0f}" y="{ly+16:.0f}" text-anchor="middle" font-size="48" font-weight="900" fill="#fff">{v}</text>')
    g += f'<text x="{cx}" y="{cy-60}" text-anchor="middle" font-size="32" font-weight="800" fill="#78909c">devir / dakika</text>'
    g += (f'<g class="ibre" transform="translate({cx} {cy})"><path d="M-14 0 L-4 {-r*.9:.0f} L4 {-r*.9:.0f} L14 0 Z" fill="#d32f2f"/></g>'
          f'<circle cx="{cx}" cy="{cy}" r="30" fill="#263238"/>')
    # dönen mil ucu + sayaç
    g += f'<g transform="translate(240 1050)"><g class="mil">{mil_ucu(70, 6)}</g></g>'
    g += pop(f'<text x="350" y="1040" font-size="58" font-weight="900" fill="{YESIL}">540 = saniyede</text>'
             f'<text x="350" y="1105" font-size="58" font-weight="900" fill="{YESIL}">9 tur 🔄</text>', A.get("tur", 9999), 500, 1060)
    g += pop(hap(540, 1215, "Makinenin etiketindeki devri kullan 🏷️", "#14281A", "#FFD54F", 36), A.get("etiket", 9999), 540, 1215)
    g += (f'<g class="uyari" opacity="0"><rect x="70" y="970" width="940" height="180" rx="30" fill="#fff3f0" stroke="{KIRMIZI}" stroke-width="6"/>'
          f'<g transform="translate(180 1055) scale(.85)">{disli(70, 12, True)}</g>'
          f'<text x="290" y="1035" font-size="46" font-weight="900" fill="{KIRMIZI}">540\'lık makine 1000\'de</text>'
          f'<text x="290" y="1100" font-size="46" font-weight="900" fill="{KIRMIZI}">= 2 kat hız ⚠️</text></g>')
    g += U + ss.rozet(1, 4, KIRMIZI) + dv.baslik("1. DEVİR", YESIL)
    return g, (540, 860, 1.0, 1.03)


def s_qdis(p):
    A = p.get("_a", {})
    g = zemin_krem()
    for k, (x, v, dis, c) in enumerate([(285, "540", 6, YESIL), (795, "1000", 21, KIRMIZI)]):
        g += pop(hap(x, 560, f"{v} devir", c, "#fff", 44, 300), A.get(f"b{k}", 6 + k * 10), x, 560)
        g += f'<g transform="translate({x} 820)"><g class="mil{k}">{mil_ucu(150, dis)}</g></g>'
        g += pop(f'<text x="{x}" y="1080" text-anchor="middle" font-size="64" font-weight="900" fill="{c}">{dis} diş</text>', A.get(f"d{k}", 20 + k * 10), x, 1060)
    g += pop(hap(540, 1205, "Uymuyorsa ara parçayla zorlama ⛔", KIRMIZI, "#fff", 38), A.get("ara", 9999), 540, 1205)
    g += U + ss.rozet(2, 4, KIRMIZI) + dv.baslik("2. MİLİN DİŞLERİ", YESIL)
    return g, (540, 860, 1.0, 1.03)


def s_qgaz(p):
    A = p.get("_a", {})
    g = zemin_krem()
    cx, cy, r = 540, 790, 260
    g += f'<circle cx="{cx}" cy="{cy}" r="{r+30}" fill="#263238" filter="url(#golge)"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="#11181c"/>'
    for v in range(0, 31):
        a = math.radians(-135 + v / 30 * 270); big = v % 5 == 0
        r1 = r * (.80 if big else .87)
        g += f'<path d="M{cx+math.sin(a)*r1:.1f} {cy-math.cos(a)*r1:.1f} L{cx+math.sin(a)*r*.94:.1f} {cy-math.cos(a)*r*.94:.1f}" stroke="#eceff1" stroke-width="{6 if big else 2}"/>'
        if big:
            g += f'<text x="{cx+math.sin(a)*r*.66:.1f}" y="{cy-math.cos(a)*r*.66+14:.1f}" text-anchor="middle" font-size="40" font-weight="800" fill="#eceff1">{v}</text>'
    g += f'<text x="{cx}" y="{cy+120}" text-anchor="middle" font-size="30" font-weight="700" fill="#90a4ae">x100 d/d</text>'
    # kuyruk mili işareti (genel; değeri traktöre göre değişir)
    a1, a2 = math.radians(-135 + 19 / 30 * 270), math.radians(-135 + 21 / 30 * 270)
    g += (f'<g class="isaret" opacity="0"><path d="M{cx+math.sin(a1)*r*.97:.1f} {cy-math.cos(a1)*r*.97:.1f} A{r*.97:.0f} {r*.97:.0f} 0 0 1 {cx+math.sin(a2)*r*.97:.1f} {cy-math.cos(a2)*r*.97:.1f}" stroke="#FFD54F" stroke-width="22" fill="none"/>'
          f'<g transform="translate({cx+math.sin(math.radians(-135+20/30*270))*r*1.28:.1f} {cy-math.cos(math.radians(-135+20/30*270))*r*1.28:.1f})"><circle r="56" fill="#FFD54F"/><text y="16" text-anchor="middle" font-size="44">⚙️</text></g></g>')
    g += (f'<g class="ibre" transform="translate({cx} {cy})"><path d="M-12 0 L-3 {-r*.86:.0f} L3 {-r*.86:.0f} L12 0 Z" fill="#ff5252"/></g>'
          f'<circle cx="{cx}" cy="{cy}" r="30" fill="#455a64"/>')
    g += pop(hap(540, 1150, "İşaret yoksa: kullanım kılavuzu 📘", "#14281A", "#FFD54F", 36), A.get("kilavuz", 9999), 540, 1150)
    g += pop(hap(540, 1232, "Gazı az verip makineyi zorlama ⚠️", KIRMIZI, "#fff", 36), A.get("zorla", 9999), 540, 1232)
    g += U + ss.rozet(3, 4, KIRMIZI) + dv.baslik("3. GAZ", YESIL)
    return g, (540, 860, 1.0, 1.03)


def catal(x, y, acik=True, sag=False):
    """Kardan mafsalı çatalı (yandan). acik=True: U açıklığı görünür; False: 90° dönük (ince)."""
    yon = -1 if sag else 1
    if acik:
        return (f'<path d="M{x} {y-70} H{x+yon*70} Q{x+yon*110} {y-70} {x+yon*110} {y-30} M{x} {y+70} H{x+yon*70} Q{x+yon*110} {y+70} {x+yon*110} {y+30}" '
                f'stroke="#455a64" stroke-width="28" fill="none" stroke-linecap="round"/><rect x="{min(x, x+yon*40)}" y="{y-80}" width="40" height="160" rx="10" fill="#546e7a"/>')
    return (f'<rect x="{min(x, x+yon*40)}" y="{y-80}" width="40" height="160" rx="10" fill="#546e7a"/>'
            f'<rect x="{min(x+yon*30, x+yon*110)}" y="{y-22}" width="80" height="44" rx="12" fill="#455a64"/>')


def s_qcatal(p):
    A = p.get("_a", {})
    g = zemin_krem()
    y = 820
    g += f'<rect x="40" y="{y-170}" width="130" height="340" rx="20" fill="#1f5fa8"/><text x="105" y="{y+225}" text-anchor="middle" font-size="30" font-weight="800" fill="#455a64">Traktör</text>'
    g += f'<rect x="910" y="{y-170}" width="130" height="340" rx="20" fill="#e65100"/><text x="975" y="{y+225}" text-anchor="middle" font-size="30" font-weight="800" fill="#455a64">Makine</text>'
    g += '<g class="milgrup" transform="translate(540 820) scale(1 1.5) translate(-540 -820)">'
    g += f'<rect x="330" y="{y-26}" width="420" height="52" rx="18" fill="#78909c"/>'
    g += f'<g class="sol">{catal(170, y)}{catal(330, y, True, True)}</g>'
    g += f'<g class="sagdogru">{catal(750, y)}{catal(910, y, True, True)}</g>'
    g += f'<g class="sagters" opacity="0">{catal(750, y, False)}{catal(910, y, True, True)}</g>'
    g += f'<rect class="muhafaza" x="300" y="{y-70}" width="480" height="140" rx="40" fill="#FFD54F" opacity="0" stroke="#f9a825" stroke-width="6"/>'
    g += '</g>'
    g += f'<g class="dogru" opacity="0"><rect x="300" y="{y-290}" width="480" height="80" rx="40" fill="{YESIL}"/><text x="540" y="{y-236}" text-anchor="middle" font-size="40" font-weight="900" fill="#fff">Çatallar aynı hizada ✅</text></g>'
    g += f'<g class="ters" opacity="0"><rect x="250" y="{y-290}" width="580" height="80" rx="40" fill="{KIRMIZI}"/><text x="540" y="{y-236}" text-anchor="middle" font-size="40" font-weight="900" fill="#fff">Ters hiza = titreme ❌</text></g>'
    g += pop(hap(540, 1130, "Dönerken yanına yaklaşma ⚠️", KIRMIZI, "#fff", 40), A.get("guven", 9999), 540, 1130)
    g += pop(hap(540, 1215, "Muhafazasız mil kullanma 🛡️", "#14281A", "#FFD54F", 38), A.get("muhafaza", 9999), 540, 1215)
    g += U + ss.rozet(4, 4, "#b8860b") + dv.baslik("4. KARDAN ÇATALLARI", YESIL)
    return g, (540, 860, 1.0, 1.02)


def kapak_kuyruk(p):
    """Konuya özel kapak: lacivert zemin, dev devir ibresi 1000'e dayanmış, dönen mil, köşede şaşkın Hasan Dayı."""
    g = ('<defs><linearGradient id="kq_z" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d1b2a"/><stop offset="1" stop-color="#1c3d63"/></linearGradient>'
         '<radialGradient id="kq_g" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ff5252" stop-opacity=".55"/><stop offset="1" stop-color="#ff5252" stop-opacity="0"/></radialGradient></defs>'
         '<rect width="1080" height="1920" fill="url(#kq_z)"/>')
    cx, cy, r = 540, 1240, 390
    g += f'<circle cx="{cx+260}" cy="{cy-330}" r="300" fill="url(#kq_g)"/>'
    g += f'<path d="M{cx-r-40} {cy+20} A{r+40} {r+40} 0 0 1 {cx+r+40} {cy+20} Z" fill="#263238" stroke="#90a4ae" stroke-width="6"/>'
    g += f'<path d="M{cx-r} {cy+10} A{r} {r} 0 0 1 {cx+r} {cy+10} Z" fill="#fdfaf2"/>'
    a0, a1 = math.radians(-90 + 900 / 1200 * 180), math.radians(90)
    g += f'<path d="M{cx+math.sin(a0)*r*.9:.1f} {cy-math.cos(a0)*r*.9:.1f} A{r*.9:.0f} {r*.9:.0f} 0 0 1 {cx+math.sin(a1)*r*.9:.1f} {cy-math.cos(a1)*r*.9:.1f}" stroke="#e53935" stroke-width="34" fill="none"/>'
    for v in range(0, 1201, 100):
        a = math.radians(-90 + v / 1200 * 180)
        g += f'<path d="M{cx+math.sin(a)*r*.80:.1f} {cy-math.cos(a)*r*.80:.1f} L{cx+math.sin(a)*r*.96:.1f} {cy-math.cos(a)*r*.96:.1f}" stroke="#455a64" stroke-width="6"/>'
    for v, c in ((540, YESIL), (1000, KIRMIZI)):
        a = math.radians(-90 + v / 1200 * 180)
        lx, ly = cx + math.sin(a) * r * .58, cy - math.cos(a) * r * .58
        g += (f'<rect x="{lx-95:.0f}" y="{ly-48:.0f}" width="190" height="96" rx="48" fill="{c}"/>'
              f'<text x="{lx:.0f}" y="{ly+20:.0f}" text-anchor="middle" font-size="60" font-weight="900" fill="#fff">{v}</text>')
    a = -90 + 1150 / 1200 * 180
    g += (f'<g transform="translate({cx} {cy}) rotate({a:.1f})"><path d="M-20 0 L-6 {-r*.95:.0f} L6 {-r*.95:.0f} L20 0 Z" fill="#d32f2f"/></g>'
          f'<circle cx="{cx}" cy="{cy}" r="44" fill="#263238"/>')
    for k, (x, y, rr) in enumerate([(870, 870, 26), (950, 980, 18), (800, 800, 14)]):
        g += f'<text x="{x}" y="{y}" font-size="{rr*3}" text-anchor="middle">⚡</text>'
    g += (f'<g transform="translate(185 1330)">'
          + "".join(f'<path d="M{math.cos(math.radians(d))*175:.0f} {math.sin(math.radians(d))*175:.0f} A175 175 0 0 1 {math.cos(math.radians(d+50))*175:.0f} {math.sin(math.radians(d+50))*175:.0f}" stroke="#FFD54F" stroke-width="10" fill="none" stroke-linecap="round" opacity=".8"/>' for d in (200, 20))
          + f'<g transform="rotate(18)">{mil_ucu(130, 6)}</g></g>')
    g += dv.kisi(900, 1960, .8, "kasketli", "bel", "endise", "kisi-dayi")
    return g


dv.KAPAK_GORSEL["kuyruk"] = kapak_kuyruk

dv.SAHNELER.update({"qdayi": s_qdayi, "qdevir": s_qdevir, "qdis": s_qdis, "qgaz": s_qgaz, "qcatal": s_qcatal})
dv.ANIM_EK.update({
    "qdayi": lambda p, kt, n: {"kanca": 6},
    "qdevir": lambda p, kt, n: {"ibre": _kt(kt, "kuyruk", 6), "tur": _kt(kt, "saniyede", 90) - 3, "etiket": _kt(kt, "etiketinde", 140) - 3, "iki": _kt(kt, "iki", 220) - 3},
    "qdis": lambda p, kt, n: {"b0": 4, "b1": _kt(kt, "binlik", 60) - 3, "d0": _kt(kt, "altı", 40) - 3, "d1": _kt(kt, "fazladır", 80) - 3, "ara": _kt(kt, "uymuyorsa", 120) - 3},
    "qgaz": lambda p, kt, n: {"isaret": _kt(kt, "işaret", 60) - 3, "kilavuz": _kt(kt, "kılavuzuna", 110) - 3, "zorla": _kt(kt, "gazı", 160) - 3},
    "qcatal": lambda p, kt, n: {"dogru": _kt(kt, "çatallar", 30) - 3, "ters": _kt(kt, "ters", 120) - 3, "guven": _kt(kt, "güvenlik", 220) - 3, "muhafaza": _kt(kt, "muhafazasız", 280) - 3},
})
dv.JS_EK += r"""
Object.assign(SAHNE,{
 qdayi(el,t){ clouds(el,t); sallan(el,t); balon(el,t); poplar(el,t);
   const j=Math.sin(t*2.3)*4, k=Math.cos(t*3.1)*3; const g=$('.titre',el); if(g) g.setAttribute('transform',`translate(${700+j} ${1150+k}) scale(.5)`);
   $$('.titrek',el).forEach((e,i)=>{ e.setAttribute('opacity', 0.4+0.5*Math.abs(Math.sin(t*0.5+i))); }); },
 qdevir(el,t){ pipf(el,t); bslk(el,t); poplar(el,t); const A=JSON.parse(el.dataset.a||'{}'), I=A.iki??220;
   const v = t<I ? 540*ease((t-(A.ibre??6))/24) : 540+460*ease((t-I)/18);
   const a = -90 + v/1200*180 + (t>=I? Math.sin(t*1.7)*2 : Math.sin(t*0.9)*0.6);
   $('.ibre',el).setAttribute('transform',`translate(540 860) rotate(${a})`);
   const sp = t<I ? 16 : 32; $('.mil',el).setAttribute('transform',`rotate(${t*sp})`);
   const u=$('.uyari',el); u.setAttribute('opacity', Math.min(1,Math.max(0,(t-I)/8))); },
 qdis(el,t){ bslk(el,t); poplar(el,t); $('.mil0',el).setAttribute('transform',`rotate(${t*1.5})`); $('.mil1',el).setAttribute('transform',`rotate(${t*1.5})`); },
 qgaz(el,t){ pipf(el,t); bslk(el,t); poplar(el,t); const A=JSON.parse(el.dataset.a||'{}'), S=A.isaret??60, Z=A.zorla??160;
   let v = 8 + 12*ease((t-S)/30); if(t>=Z) v = 20 - 7*ease((t-Z)/20);
   $('.ibre',el).setAttribute('transform',`translate(540 790) rotate(${-135+v/30*270})`);
   $('.isaret',el).setAttribute('opacity', Math.min(1,Math.max(0,(t-S)/10)));
   },
 qcatal(el,t){ bslk(el,t); poplar(el,t); const A=JSON.parse(el.dataset.a||'{}'), D=A.dogru??30, T=A.ters??120, G=A.guven??220;
   const ters = t>=T && t<G;
   $('.dogru',el).setAttribute('opacity', (t>=D && !ters) ? Math.min(1,(t-D)/8) : 0);
   $('.ters',el).setAttribute('opacity', ters ? Math.min(1,(t-T)/8) : 0);
   $('.sagdogru',el).setAttribute('opacity', ters ? 0 : 1); $('.sagters',el).setAttribute('opacity', ters ? 1 : 0);
   const w = ters ? Math.sin(t*2.6)*9 : 0; $('.milgrup',el).setAttribute('transform',`translate(0 ${w}) translate(540 820) scale(1 1.5) translate(-540 -820)`);
   $('.muhafaza',el).setAttribute('opacity', t>=G ? Math.min(.85,(t-G)/10) : 0); },
});
"""
