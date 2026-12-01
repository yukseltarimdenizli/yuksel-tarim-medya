"""Dayı Soruyor #9 — pulluk ayarı sahneleri.
  pdayi    dayı dalgalı sürülmüş tarlada; kanca + balon
  pyatay   1. YATAYLIK: traktör arkadan, pulluk yana yatık → sağ kaldırma kolu ayarlanınca düzelir, gövde derinlikleri eşitlenir
  pparalel 2. ÖN-ARKA: traktör yandan, üst kol uzayıp kısalır, pulluk öne/arkaya eğik → düz
  pderin   3. DERİNLİK: toprak kesiti, gövde çizide; hidrolik kol, "2. çiziden sonra" + "normal hız" etiketleri
  pilk     4. İLK GÖVDE: üstten görünüş, ilk şerit dar (sürülmemiş şerit) → eşit; yakıt/aşınma rozetleri
  psecim   SEÇİM: standart (sırt + ölü karık) / dönerli (tek yöne devirme) + gövde sayısı ↔ traktör gücü
Sahne içeriği y <= 1270.
"""
import dayi_video as dv
import arka
import cizim
import soguk_sahneler as ss
from toprak_sahneler import pop, hap, kart, emo, zemin_krem, _kt
from cizim import etiket

U = "<!--UST-->"
KIRMIZI, KOYU = "#c62828", "#7f1010"


def govde_yan(x, y):
    """Yandan tek pulluk gövdesi; (x,y) payandanın çatıya bağlandığı nokta, uç demiri y+150'de."""
    return (f'<path d="M{x} {y} L{x-8} {y+120}" stroke="{KOYU}" stroke-width="16" stroke-linecap="round"/>'
            f'<path d="M{x-14} {y+70} C{x+40} {y+68} {x+66} {y+112} {x+58} {y+150} L{x-70} {y+150} Q{x-40} {y+118} {x-14} {y+70} Z" fill="{KIRMIZI}" stroke="{KOYU}" stroke-width="5"/>'
            f'<path d="M{x-70} {y+150} L{x+70} {y+150}" stroke="#9e9e9e" stroke-width="9" stroke-linecap="round"/>')


def pulluk_yan(n=4):
    """Yandan asılır pulluk; yerel (0,0) = alt bağlantı pimi, üst kol pimi (-27,-210). Sola uzanır."""
    g = (f'<path d="M0 0 L-27 -210 L-70 -10 Z" fill="none" stroke="{KOYU}" stroke-width="14" stroke-linejoin="round"/>'
         f'<path d="M-40 -20 L{-60-(n-1)*150-60} 20" stroke="{KIRMIZI}" stroke-width="30" stroke-linecap="round"/>')
    for i in range(n):
        x = -110 - i * 150
        y = -20 + (x + 40) * (-40 / (n * 150))
        g += govde_yan(x, y)
    return g


def s_pdayi(p):
    A = p.get("_a", {})
    g = arka.manzara()
    for k in range(9):   # dalgalı sürülmüş tarla
        y = 1180 + k * 40
        amp = 10 + k * 3
        g += f'<path d="M-20 {y} C200 {y-amp} 300 {y+amp} 540 {y} S880 {y-amp} 1100 {y+amp/2}" stroke="#6d4c2f" stroke-width="{6+k}" fill="none" opacity=".75"/>'
    g += dv.kisi(330, 2050, 1.42, "kasketli", "bel", "endise", "kisi-dayi")
    g += U
    if p.get("kanca"):
        g += pop(hap(540, 196, p["kanca"], "#c62828", "#fff", 38), A.get("kanca", 12), 540, 196)
    g += '<g class="balon" data-x="540" data-y="420">' + dv.dayi.balon(70, 250, 940, 300, p.get("balon", ["?"]), 300, 640, 52) + '</g>'
    return g, (340, 860, 1.0, 1.12)


def _teker_arka(cx, y, w=150, h=330):
    return (f'<rect x="{cx-w/2}" y="{y-h}" width="{w}" height="{h}" rx="40" fill="#2b2b2b"/>'
            + "".join(f'<path d="M{cx-w/2+8} {y-h+20+i*36} L{cx+w/2-8} {y-h+38+i*36}" stroke="#444" stroke-width="12"/>' for i in range(8))
            + f'<rect x="{cx-w/2+28}" y="{y-h/2-55}" width="{w-56}" height="110" rx="20" fill="#E2B654" opacity=".9"/>')


def s_pyatay(p):
    A = p.get("_a", {})
    g = '<rect width="1080" height="1920" fill="url(#a_gok)"/>' + arka._bulut(820, 560, .5)
    zemin = 1000
    g += f'<rect x="0" y="{zemin}" width="1080" height="{1920-zemin}" fill="#7a5233"/><rect x="0" y="{zemin}" width="1080" height="{1920-zemin}" filter="url(#a_doku)" opacity=".55"/>'
    # traktör arkadan
    g += _teker_arka(230, zemin + 10) + _teker_arka(850, zemin + 10)
    g += '<rect x="310" y="600" width="460" height="180" rx="26" fill="#1f5fa8"/><rect x="380" y="470" width="320" height="150" rx="20" fill="#163a66"/>'
    g += '<rect x="430" y="500" width="220" height="90" rx="10" fill="#a9d1ff" opacity=".8"/><rect x="340" y="770" width="400" height="50" rx="14" fill="#3d3d3d"/>'
    # kaldırma kolları + bağlantılar (JS ile çizilir)
    g += '<g class="aski"></g>'
    # pulluk arkadan: çatı + 4 gövde (grup .pyat döner, sol alt pim etrafında)
    gv = ""
    for i in range(4):
        x = 380 + i * 110
        gv += (f'<path d="M{x} 900 L{x} 1080" stroke="{KOYU}" stroke-width="18" stroke-linecap="round"/>'
               f'<path d="M{x-40} 1060 Q{x} 1035 {x+46} 1080 L{x+10} 1100 Z" fill="{KIRMIZI}" stroke="{KOYU}" stroke-width="4"/>')
    g += f'<g class="pyat"><rect x="340" y="880" width="420" height="34" rx="12" fill="{KIRMIZI}" stroke="{KOYU}" stroke-width="4"/>{gv}</g>'
    g += f'<path d="M0 {zemin} H1080" stroke="#4e3219" stroke-width="6"/>'
    g += '<g class="derinler"></g>'
    g += pop(hap(540, 1215, "Sağ kaldırma kolu: uzat / kısalt", "#14281A", "#FFD54F", 36), A.get("kol", 30), 540, 1215)
    g += U + ss.rozet(1, 4, KIRMIZI) + dv.baslik("1. YATAYLIK", "#2F5737") + dv.pip(925, 460, 110)
    return g, (540, 900, 1.0, 1.03)


def s_pparalel(p):
    A = p.get("_a", {})
    g = '<rect width="1080" height="1920" fill="url(#a_gok)"/>' + arka._bulut(220, 560, .5)
    zemin = 1010
    g += f'<rect x="0" y="{zemin}" width="1080" height="{1920-zemin}" fill="#7a5233"/><rect x="0" y="{zemin}" width="1080" height="{1920-zemin}" filter="url(#a_doku)" opacity=".55"/>'
    s = .62
    tx, ty = 700, zemin
    g += f'<g transform="translate({tx} {ty}) scale({s})">{cizim.traktor("normal")}</g>'
    hx, hy = tx - 235 * s, ty - 120 * s          # alt pim
    g += f'<g class="ppar" data-hx="{hx:.1f}" data-hy="{hy:.1f}"><g transform="translate({hx:.1f} {hy:.1f}) scale({s*1.25:.3f})">{pulluk_yan(4)}</g></g>'
    g += f'<path class="ustkol" d="" stroke="#263238" stroke-width="12" stroke-linecap="round" data-tx="{tx-262*s:.1f}" data-ty="{ty-330*s:.1f}"/>'
    g += f'<path d="M0 {zemin} H1080" stroke="#4e3219" stroke-width="6"/>'
    g += '<g class="parsonuc"></g>'
    g += pop(hap(540, 1215, "Üst kol: ön ve arka gövde aynı derinlikte", "#14281A", "#FFD54F", 34), A.get("kol", 30), 540, 1215)
    g += U + ss.rozet(2, 4, KIRMIZI) + dv.baslik("2. ÖN - ARKA AYARI", "#2F5737") + dv.pip(925, 460, 110)
    return g, (540, 900, 1.0, 1.03)


def s_pderin(p):
    A = p.get("_a", {})
    g = zemin_krem()
    zemin = 760
    g += f'<rect x="60" y="{zemin}" width="960" height="430" rx="26" fill="#7a5233"/><rect x="60" y="{zemin}" width="960" height="430" rx="26" filter="url(#a_doku)" opacity=".55"/>'
    g += f'<rect x="60" y="{zemin-12}" width="960" height="24" rx="10" fill="#8d6040"/>'
    # gövde kesitte (sağa ilerler)
    g += f'<g class="pdg" transform="translate(560 {zemin-120})">{govde_yan(0, 0)}<path d="M0 0 L0 -140" stroke="{KOYU}" stroke-width="16"/></g>'
    # cetvel
    g += '<g transform="translate(130 770)"><rect x="-26" y="0" width="52" height="360" rx="10" fill="#fff8e1" stroke="#8d6e63" stroke-width="4"/>' + "".join(
        f'<path d="M-26 {i*36} h{20 if i%2 else 34}" stroke="#5d4037" stroke-width="4"/>' for i in range(11)) + '</g>'
    g += '<path class="derinok" d="" stroke="#FFD54F" stroke-width="8" stroke-dasharray="14 10"/>'
    # hidrolik kol (sağ üst)
    g += ('<g transform="translate(180 600)"><rect x="-70" y="40" width="140" height="44" rx="14" fill="#455a64"/>'
          '<g class="hkol"><path d="M0 50 L0 -90" stroke="#263238" stroke-width="16" stroke-linecap="round"/><circle cx="0" cy="-96" r="26" fill="#c62828"/></g>'
          '<text x="0" y="128" text-anchor="middle" font-size="30" font-weight="900" fill="#263238">Hidrolik kol</text></g>')
    g += pop(hap(515, 600, "2. çiziden sonra ayarla", "#2F5737", "#fff", 33), A.get("ikinci", 9999), 515, 600)
    g += pop(hap(515, 680, "Normal sürüş hızında 🚜", "#14281A", "#FFD54F", 32), A.get("hiz", 9999), 515, 680)
    g += U + ss.rozet(3, 4, KIRMIZI) + dv.baslik("3. DERİNLİK", "#2F5737") + dv.pip(925, 460, 110)
    return g, (540, 900, 1.0, 1.03)


def s_pilk(p):
    A = p.get("_a", {})
    g = zemin_krem()
    # tarla şeritleri (üstten): sol taraf sürülmüş, ilk şerit + 3 şerit
    g += '<rect x="80" y="380" width="920" height="760" rx="24" fill="#a1887f"/>'
    g += '<g class="seritler"></g>'
    # traktör + pulluk üstten (grup .ust ileri gider)
    g += ('<g class="ustg"><rect x="-90" y="-140" width="180" height="280" rx="30" fill="#1f5fa8"/>'
          '<rect x="-130" y="-110" width="50" height="120" rx="14" fill="#2b2b2b"/><rect x="80" y="-110" width="50" height="120" rx="14" fill="#2b2b2b"/>'
          '<rect x="-115" y="90" width="40" height="70" rx="10" fill="#2b2b2b"/><rect x="75" y="90" width="40" height="70" rx="10" fill="#2b2b2b"/>'
          f'<path d="M0 -150 L-200 -380" stroke="{KIRMIZI}" stroke-width="22" stroke-linecap="round"/>'
          + "".join(f'<path d="M{-40-i*50} {-200-i*58} l70 -14" stroke="{KOYU}" stroke-width="16" stroke-linecap="round"/>' for i in range(4)) + '</g>')
    g += '<g class="yanok" opacity="0"><path d="M700 900 L860 900" stroke="#c62828" stroke-width="16" stroke-linecap="round"/><path d="M850 870 L890 900 L850 930" fill="#c62828"/>'\
         '<text x="780" y="860" text-anchor="middle" font-size="32" font-weight="900" fill="#c62828">yana çeker</text></g>'
    g += pop(hap(320, 1215, "⛽ Daha az yakıt", "#2F5737", "#fff", 36), A.get("yakit", 9999), 320, 1215)
    g += pop(hap(770, 1215, "🔧 Daha az aşınma", "#2F5737", "#fff", 36), A.get("asinma", 9999), 770, 1215)
    g += U + ss.rozet(4, 4, KIRMIZI) + dv.baslik("4. İLK GÖVDE", "#b8860b") + dv.pip(925, 460, 110)
    return g, (540, 900, 1.0, 1.02)


def s_psecim(p):
    A = p.get("_a", {})
    g = zemin_krem()
    for k, (ad, renk, x0, tip) in enumerate([("STANDART", "#1565c0", 70, "std"), ("DÖNERLİ", KIRMIZI, 560, "don")]):
        g += pop(hap(x0 + 225, 400, ad, renk, "#fff", 40, 300), A.get(f"b{k}", 6 + k * 8), x0 + 225, 400)
        g += f'<rect x="{x0}" y="450" width="450" height="520" rx="22" fill="#8d6040"/>'
        for i in range(7):
            y = 490 + i * 70
            if tip == "std":
                yon = 1 if i < 3 else -1
                g += f'<path d="M{x0+60} {y} L{x0+390} {y}" stroke="#5d4037" stroke-width="22" stroke-linecap="round"/>'
                g += pop(f'<text x="{x0+225}" y="{y+18}" text-anchor="middle" font-size="54" font-weight="900" fill="#FFD54F">{"➜" if yon > 0 else "⬅"}</text>', A.get(f"b{k}", 6) + 6 + i * 2, x0 + 225, y)
            else:
                g += f'<path d="M{x0+60} {y} L{x0+390} {y}" stroke="#5d4037" stroke-width="22" stroke-linecap="round"/>'
                g += pop(f'<text x="{x0+225}" y="{y+18}" text-anchor="middle" font-size="54" font-weight="900" fill="#FFD54F">➜</text>', A.get(f"b{k}", 14) + 6 + i * 2, x0 + 225, y)
        if tip == "std":
            g += pop(hap(x0 + 225, 1020, "⚠️ Sırt + ölü karık", "#c62828", "#fff", 32), A.get("olu", 9999), x0 + 225, 1020)
        else:
            g += pop(hap(x0 + 225, 1020, "✅ Düz tarla", "#2F5737", "#fff", 32), A.get("duz", 9999), x0 + 225, 1020)
    g += pop(hap(540, 1150, "Gövde sayısı ↔ traktör gücü 🚜", "#14281A", "#FFD54F", 38), A.get("guc", 9999), 540, 1150)
    g += U + dv.baslik("PULLUK SEÇERKEN", "#2F5737")
    return g, (540, 900, 1.0, 1.02)


dv.SAHNELER.update({"pdayi": s_pdayi, "pyatay": s_pyatay, "pparalel": s_pparalel, "pderin": s_pderin, "pilk": s_pilk, "psecim": s_psecim})
dv.ANIM_EK.update({
    "pdayi": lambda p, kt, n: {"kanca": 12},
    "pyatay": lambda p, kt, n: {"kol": _kt(kt, "sağ", 30) - 3, "duz": _kt(kt, "yatay", 90), "esit": _kt(kt, "bütün", 140) - 3},
    "pparalel": lambda p, kt, n: {"kol": _kt(kt, "üst", 30) - 3, "duz": _kt(kt, "aynı", 90), "dalga": _kt(kt, "biri", 150) - 3},
    "pderin": lambda p, kt, n: {"kol": _kt(kt, "hidrolik", 40) - 3, "ikinci": _kt(kt, "ikinci", 120) - 3, "hiz": _kt(kt, "normal", 160) - 3},
    "pilk": lambda p, kt, n: {"az": _kt(kt, "az", 70) - 3, "fazla": _kt(kt, "fazla", 120) - 3, "dogru": _kt(kt, "doğru", 190) - 3,
                              "yakit": _kt(kt, "yakıt", 220) - 3, "asinma": _kt(kt, "aşınır", 250) - 3},
    "psecim": lambda p, kt, n: {"b0": 6, "b1": _kt(kt, "dönerli", 20) - 3, "olu": _kt(kt, "sırt", 120) - 3, "duz": _kt(kt, "kalmaz", 150) - 3, "guc": _kt(kt, "gövde", 200) - 3},
})
dv.JS_EK += r"""
Object.assign(SAHNE,{
 pdayi(el,t){ clouds(el,t); sallan(el,t); balon(el,t); poplar(el,t); },
 pyatay(el,t){ clouds(el,t); pipf(el,t); bslk(el,t); poplar(el,t); const A=JSON.parse(el.dataset.a||'{}'), D=A.duz??90;
   const a = 11*(1-ease((t-D)/30));            // derece: sağ taraf aşağı
   $('.pyat',el).setAttribute('transform',`rotate(${a} 380 897)`);
   const rad=a*Math.PI/180, rx=380+380*Math.cos(rad), ry=897+380*Math.sin(rad);
   const glow = (t>=(A.kol??30)) ? (0.5+0.5*Math.sin(t*0.4)) : 0;
   $('.aski',el).innerHTML=`<path d="M380 897 L420 790" stroke="#263238" stroke-width="14" stroke-linecap="round"/><path d="M${rx.toFixed(1)} ${ry.toFixed(1)} L700 790" stroke="${glow>0?'#FFD54F':'#263238'}" stroke-width="${14+glow*10}" stroke-linecap="round"/><path d="M540 790 L540 880" stroke="#263238" stroke-width="12"/>`;
   let h=''; for(let i=0;i<4;i++){ const x=380+i*110, d=(x-380)*Math.sin(rad)+1100; const ok=a<0.6;
     h+=`<path d="M${x+48} 1000 L${x+48} ${d.toFixed(0)}" stroke="${ok?'#43a047':'#FFD54F'}" stroke-width="6" stroke-dasharray="8 6"/>`; }
   if(a>2) h+=`<g><rect x="620" y="1125" width="340" height="56" rx="28" fill="#c62828"/><text x="790" y="1163" text-anchor="middle" font-size="32" font-weight="900" fill="#fff">Bir taraf derin ⚠️</text></g>`;
   if(t>=(A.esit??140)) h+=`<g><rect x="360" y="1125" width="360" height="56" rx="28" fill="#2F5737"/><text x="540" y="1163" text-anchor="middle" font-size="32" font-weight="900" fill="#fff">Aynı derinlik ✅</text></g>`;
   $('.derinler',el).innerHTML=h; },
 pparalel(el,t){ clouds(el,t); pipf(el,t); bslk(el,t); poplar(el,t); const A=JSON.parse(el.dataset.a||'{}'), D=A.duz??90, DL=A.dalga??150;
   const g=$('.ppar',el), hx=+g.dataset.hx, hy=+g.dataset.hy; const a = -9*(1-ease((t-D)/30));
   g.setAttribute('transform',`rotate(${a} ${hx} ${hy})`);
   const k=$('.ustkol',el), tx=+k.dataset.tx, ty=+k.dataset.ty; const s=0.62*1.25, rad=a*Math.PI/180;
   const px=hx+(-27*s)*Math.cos(rad)-(-210*s)*Math.sin(rad), py=hy+(-27*s)*Math.sin(rad)+(-210*s)*Math.cos(rad);
   const glow = (t>=(A.kol??30)) ? (0.5+0.5*Math.sin(t*0.4)) : 0;
   k.setAttribute('d',`M${tx} ${ty} L${px.toFixed(1)} ${py.toFixed(1)}`); k.setAttribute('stroke', glow>0?'#FFD54F':'#263238'); k.setAttribute('stroke-width', 12+glow*8);
   let h=''; if(a<-0.5){ h+=`<text x="120" y="1100" font-size="32" font-weight="900" fill="#FFD54F">Arka sığ ↑</text><text x="430" y="1170" font-size="32" font-weight="900" fill="#FFD54F">Ön derin ↓</text>`; }
   else { h+=`<g><rect x="160" y="1080" width="420" height="56" rx="28" fill="#2F5737"/><text x="370" y="1118" text-anchor="middle" font-size="32" font-weight="900" fill="#fff">Ön = Arka ✅</text></g>`; }
   if(t>=DL) h+=`<path d="M620 1150 C700 1120 760 1180 840 1150 S980 1120 1040 1150" stroke="#e53935" stroke-width="8" fill="none"/><text x="830" y="1110" text-anchor="middle" font-size="30" font-weight="900" fill="#e53935">Ayarsız = dalga</text>`;
   $('.parsonuc',el).innerHTML=h; },
 pderin(el,t){ pipf(el,t); bslk(el,t); poplar(el,t); const A=JSON.parse(el.dataset.a||'{}'), K=A.kol??40;
   const d = 30 + 90*ease((t-K)/40);   // derinleşme
   $('.pdg',el).setAttribute('transform',`translate(${420+((t*3)%300)} ${640+d})`);
   $('.derinok',el).setAttribute('d',`M200 ${760} L200 ${760+d+60}`);
   $('.hkol',el).setAttribute('transform',`rotate(${-25*ease((t-K)/40)})`); },
 pilk(el,t){ pipf(el,t); bslk(el,t); poplar(el,t); const A=JSON.parse(el.dataset.a||'{}'), AZ=A.az??70, FZ=A.fazla??120, DG=A.dogru??190;
   let mod = t<AZ ? 0 : (t<FZ ? 1 : (t<DG ? 2 : 3));
   const w=[150,150,150,150]; if(mod===1) w[0]=90; if(mod===2) w[0]=200;
   let h='', x=120; const ilerle = Math.min(1,(t%120)/120);
   for(let i=0;i<4;i++){ h+=`<rect x="${x}" y="400" width="${w[i]-8}" height="720" rx="10" fill="${i%2?'#5d4037':'#6d4c41'}"/>`; x+=w[i]; }
   if(mod===1) h+=`<rect x="${120+90-8}" y="400" width="60" height="720" fill="#7cb342" opacity=".95"/><g><rect x="120" y="1040" width="360" height="56" rx="28" fill="#2e7d32"/><text x="300" y="1078" text-anchor="middle" font-size="32" font-weight="900" fill="#fff">Sürülmemiş şerit ⚠️</text></g>`;
   $('.seritler',el).innerHTML=h;
   $('.ustg',el).setAttribute('transform',`translate(${760} ${1050-ilerle*120})`);
   $('.yanok',el).setAttribute('opacity', mod===2?1:0); },
 psecim(el,t){ pipf(el,t); bslk(el,t); poplar(el,t); },
});
"""
