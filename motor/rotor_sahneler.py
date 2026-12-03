"""Dayı Soruyor #11 — rotavatör bıçakları sahneleri.
  rdayi   dayı + zıplayan traktör/rotavatör; kanca + balon
  ryon    1. BIÇAĞIN YÖNÜ: iki tambur yan yana (doğru ✅ / ters ❌), dönen bıçaklar
  rdizi   2. DİZİLİM: üstten tambur, sağ-sol helezon dizilim, sırayla toprağa giren bıçak; telefonla fotoğraf
  rasinma 3. AŞINMA: yeni bıçak / körelmiş bıçak, mazot ↑, takım halinde değiştir, cıvata kontrol
  run     4. UN GİBİ YAPMA: ufalanmış ✅ / toz ❌, yağmur → kaymak, çıkamayan filiz
Kapak: kapak_rotor (yeşil zemin, dev tambur + bıçaklar, uçuşan kesekler, köşede şaşkın Hasan Dayı).
Sahne içeriği y <= 1270.
"""
import math
import dayi_video as dv
import dayi
import arka
import soguk_sahneler as ss
from toprak_sahneler import pop, hap, zemin_krem, _kt
from cizim import traktor

U = "<!--UST-->"
YESIL, KIRMIZI, TURUNCU = "#2F5737", "#c62828", "#e65100"


def bicak(r0, r1, dogru=True, renk="#90a4ae"):
    """L bıçak (tambur merkezli, 0° yukarı). Keskin ağız (sarı) dönüş yönünde (saat yönü = +x) olursa doğru."""
    yon = 1 if dogru else -1
    w = 34
    g = (f'<path d="M-9 {-r0} L-9 {-r1+18} Q-9 {-r1} {9*yon} {-r1} L{(w+30)*yon} {-r1} L{(w+30)*yon} {-r1+18} L9 {-r1+18} L9 {-r0} Z" '
         f'fill="{renk}" stroke="#455a64" stroke-width="4" stroke-linejoin="round"/>')
    g += f'<path d="M{(w+30)*yon} {-r1-2} L{(w+30)*yon} {-r1+20}" stroke="#FFD54F" stroke-width="9" stroke-linecap="round"/>'
    return g


def tambur(r, n=8, dogru=True, uzun=1.0):
    g = f'<circle r="{r*.32:.0f}" fill="#e65100" stroke="#8a3000" stroke-width="5"/><circle r="{r*.12:.0f}" fill="#37474f"/>'
    for k in range(n):
        g += f'<g transform="rotate({k*360/n:.1f})">{bicak(r*.3, r*uzun, dogru)}</g>'
    return g


def s_rdayi(p):
    A = p.get("_a", {})
    g = arka.manzara()
    g += (f'<g class="zipla" transform="translate(745 1150) scale(.46)">{traktor("endise")}'
          f'<g transform="translate(-235 -120)">{dayi.rotavator(1.0)}</g></g>')
    g += '<g class="kesek"></g>'
    g += dv.kisi(215, 2050, 1.42, "kasketli", "bel", "endise", "kisi-dayi")
    g += U
    if p.get("kanca"):
        g += pop(hap(540, 196, p["kanca"], KIRMIZI, "#fff", 36), A.get("kanca", 6), 540, 196)
    g += '<g class="balon" data-x="540" data-y="420">' + dayi.balon(70, 250, 940, 300, p.get("balon", ["?"]), 300, 640, 52) + '</g>'
    return g, (340, 860, 1.0, 1.12)


def toprak_bandi(y0, h=220):
    return (f'<rect x="60" y="{y0}" width="960" height="{h}" rx="22" fill="#7a5233"/>'
            f'<rect x="60" y="{y0}" width="960" height="{h}" rx="22" filter="url(#a_doku)" opacity=".5"/>')


def s_ryon(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += toprak_bandi(930, 260)
    for k, (x, dogru, c, ad) in enumerate([(290, True, YESIL, "DOĞRU ✅"), (790, False, KIRMIZI, "TERS ❌")]):
        g += pop(hap(x, 500, ad, c, "#fff", 44, 330), A.get(f"b{k}", 6 if dogru else 9999), x, 500)
        g += f'<g transform="translate({x} 860)"><g class="tam{k}">{tambur(200, 6, dogru)}</g></g>'
    g += '<g class="parca"></g>'
    g += pop(hap(790, 1235, "Kesmez, döver 💥", KIRMIZI, "#fff", 36), A.get("dover", 9999), 790, 1235)
    g += pop(hap(290, 1235, "Keskin ağız önde ✂️", YESIL, "#fff", 36), A.get("keskin", 9999), 290, 1235)
    g += U + ss.rozet(1, 4, KIRMIZI) + dv.baslik("1. BIÇAĞIN YÖNÜ", YESIL)
    return g, (540, 860, 1.0, 1.03)


def s_rdizi(p):
    A = p.get("_a", {})
    g = zemin_krem()
    y = 820
    g += f'<rect x="90" y="{y-22}" width="900" height="44" rx="18" fill="#e65100" stroke="#8a3000" stroke-width="4"/>'
    for i in range(8):
        x = 150 + i * 112
        g += f'<rect x="{x-10}" y="{y-70}" width="20" height="140" rx="6" fill="#455a64"/>'
        yukari = i % 2 == 0
        yy = y - 170 if yukari else y + 40
        g += (f'<g class="db" data-i="{i}"><rect x="{x-14}" y="{yy}" width="28" height="130" rx="8" fill="#90a4ae" stroke="#455a64" stroke-width="4"/>'
              f'<rect x="{x-14 + (14 if i % 4 < 2 else -40)}" y="{yy + (0 if yukari else 102)}" width="54" height="28" rx="6" fill="#90a4ae" stroke="#455a64" stroke-width="4"/></g>')
    g += f'<path class="helezon" d="M150 {y-110} ' + " ".join(f"Q{150+i*112+56} {y+(140 if i%2==0 else -140)} {150+(i+1)*112} {y+(110 if i%2==0 else -110)}" for i in range(7)) + '" stroke="#FFD54F" stroke-width="8" fill="none" stroke-dasharray="18 12" opacity="0"/>'
    g += pop(hap(540, 1080, "Sağ - sol sırayla, helezon gibi 🌀", YESIL, "#fff", 38), A.get("helezon", 9999), 540, 1080)
    g += pop('<g><rect x="380" y="1135" width="320" height="120" rx="26" fill="#14281A"/><text x="540" y="1213" text-anchor="middle" font-size="54">📱📸</text></g>', A.get("foto", 9999), 540, 1195)
    g += pop(hap(540, 1080, "Sökmeden önce fotoğrafını çek", "#14281A", "#FFD54F", 38), A.get("foto", 9999), 540, 1080)
    g += U + ss.rozet(2, 4, KIRMIZI) + dv.baslik("2. DİZİLİM", YESIL)
    return g, (540, 860, 1.0, 1.03)


def s_rasinma(p):
    A = p.get("_a", {})
    g = zemin_krem()
    for k, (x, uz, ad, c) in enumerate([(300, 1.0, "YENİ", YESIL), (780, .7, "KÖRELMİŞ", KIRMIZI)]):
        g += pop(hap(x, 480, ad, c, "#fff", 42, 300), A.get(f"b{k}", 6 + k * 14), x, 480)
        r1 = 430 * uz
        renk = "#b0bec5" if k == 0 else "#8d6e63"
        uc = 130 if k == 0 else 62
        if k == 0:  # yeni: düz, keskin uç + sarı keskin ağız
            yol = f'M-28 0 L-28 {-r1+46} Q-28 {-r1} 22 {-r1} L{uc} {-r1} L{uc+26} {-r1+24} L{uc} {-r1+50} L28 {-r1+50} L28 0 Z'
            ek = f'<path d="M22 {-r1} L{uc} {-r1} L{uc+26} {-r1+24}" stroke="#FFD54F" stroke-width="9" fill="none" stroke-linecap="round"/>'
        else:  # körelmiş: kısa, yuvarlanmış, çentikli uç
            yol = f'M-28 0 L-28 {-r1+46} Q-28 {-r1} 22 {-r1} L{uc-14} {-r1+4} Q{uc+6} {-r1+26} {uc-12} {-r1+50} L28 {-r1+50} L28 0 Z'
            ek = f'<path d="M-28 {-r1*0.55} l14 8 l-14 10" stroke="#5d4037" stroke-width="5" fill="none"/>'
        g += (f'<g transform="translate({x} 1060)"><path d="{yol}" fill="{renk}" stroke="#455a64" stroke-width="6" stroke-linejoin="round"/>{ek}'
              f'<circle cy="-44" r="13" fill="#37474f"/><circle cy="-110" r="13" fill="#37474f"/></g>')
    g += pop(hap(780, 1130, "⛽ Mazot artar", KIRMIZI, "#fff", 36), A.get("mazot", 9999), 780, 1130)
    g += pop(hap(540, 1215, "Takım halinde değiştir · cıvatayı kontrol et 🔧", "#14281A", "#FFD54F", 32), A.get("takim", 9999), 540, 1215)
    g += U + ss.rozet(3, 4, KIRMIZI) + dv.baslik("3. AŞINMA", YESIL)
    return g, (540, 860, 1.0, 1.03)


def kesekler(x0, x1, y0, iri=True, n=40):
    g = ""
    for i in range(n):
        x = x0 + (i * 53) % (x1 - x0); y = y0 + (i * 37) % 120
        r = (14 + (i * 7) % 12) if iri else 4 + (i % 3)
        g += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{"#6d4c41" if i%2 else "#5d4037"}"/>'
    return g


def s_run(p):
    A = p.get("_a", {})
    g = zemin_krem()
    for k, (x, iri, ad, c) in enumerate([(300, True, "UFALANMIŞ ✅", YESIL), (780, False, "TOZ ❌", KIRMIZI)]):
        g += pop(hap(x, 500, ad, c, "#fff", 40, 380), A.get(f"b{k}", 6 + k * 14), x, 500)
        g += f'<rect x="{x-210}" y="700" width="420" height="360" rx="24" fill="#8d6e4a"/>'
        g += f'<g>{kesekler(x-190, x+190, 720, iri, 46 if iri else 160)}</g>'
    g += '<g class="yagmur" opacity="0">' + "".join(f'<path d="M{570+i*45} {560+(i*37)%90} l-10 40" stroke="#42a5f5" stroke-width="6" stroke-linecap="round"/>' for i in range(10)) + '</g>'
    g += '<g class="kaymak" opacity="0"><rect x="570" y="700" width="420" height="40" rx="12" fill="#4e342e"/><path d="M780 760 q-10 -30 0 -52" stroke="#7cb342" stroke-width="8" fill="none"/><text x="880" y="688" text-anchor="end" font-size="34" font-weight="900" fill="#c62828">kaymak!</text></g>'
    g += '<g class="filiz" opacity="0"><path d="M300 700 q-6 -60 0 -110" stroke="#43a047" stroke-width="10" fill="none"/><path d="M300 620 q40 -20 60 -10 q-30 30 -60 20" fill="#66bb6a"/></g>'
    g += pop(hap(540, 1130, "Hızlı rotor + yavaş gidiş + kapalı kapak = toz", KIRMIZI, "#fff", 32), A.get("hizli", 9999), 540, 1130)
    g += pop(hap(540, 1215, "Ufalansın ama toz olmasın 🌱", YESIL, "#fff", 38), A.get("ufal", 9999), 540, 1215)
    g += U + ss.rozet(4, 4, "#b8860b") + dv.baslik("4. TOPRAĞI UN GİBİ YAPMA", YESIL)
    return g, (540, 860, 1.0, 1.02)


def kapak_rotor(p):
    """Konuya özel kapak: koyu yeşil zemin, dev dönen tambur + bıçaklar, uçuşan kesekler, köşede şaşkın Hasan Dayı."""
    g = ('<defs><linearGradient id="kr_z" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0f2e14"/><stop offset="1" stop-color="#2e5a1c"/></linearGradient></defs>'
         '<rect width="1080" height="1920" fill="url(#kr_z)"/>')
    g += '<rect x="0" y="1480" width="1080" height="440" fill="#5d4037"/><rect x="0" y="1480" width="1080" height="440" filter="url(#a_doku)" opacity=".5"/>'
    cx, cy = 520, 1180
    for i in range(26):
        a = math.radians(200 + i * 6); d = 360 + (i * 37) % 160
        g += f'<circle cx="{cx+math.cos(a)*d:.0f}" cy="{cy+math.sin(a)*d*0.8:.0f}" r="{10+(i*7)%18}" fill="{"#8d6e63" if i%2 else "#6d4c41"}"/>'
    g += (f'<g transform="translate({cx} {cy})">'
          + "".join(f'<path d="M{math.cos(math.radians(d))*330:.0f} {math.sin(math.radians(d))*330:.0f} A330 330 0 0 1 {math.cos(math.radians(d+40))*330:.0f} {math.sin(math.radians(d+40))*330:.0f}" stroke="#FFD54F" stroke-width="12" fill="none" stroke-linecap="round" opacity=".85"/>' for d in (180, 300, 60))
          + f'<g transform="rotate(14)">{tambur(300, 8, True)}</g></g>')
    g += (f'<g transform="translate(830 1000) rotate(-12)"><rect x="-120" y="-60" width="240" height="120" rx="20" fill="#c62828" stroke="#fff" stroke-width="6"/>'
          f'<text y="22" text-anchor="middle" font-size="64" font-weight="900" fill="#fff">TERS?</text></g>')
    g += dv.kisi(900, 1960, .8, "kasketli", "bel", "endise", "kisi-dayi")
    return g


dv.KAPAK_GORSEL["rotor"] = kapak_rotor

dv.SAHNELER.update({"rdayi": s_rdayi, "ryon": s_ryon, "rdizi": s_rdizi, "rasinma": s_rasinma, "run": s_run})
dv.ANIM_EK.update({
    "rdayi": lambda p, kt, n: {"kanca": 6},
    "ryon": lambda p, kt, n: {"b0": 4, "keskin": _kt(kt, "keskin", 40) - 3, "b1": _kt(kt, "ters", 100) - 3, "dover": _kt(kt, "döver", 130) - 3},
    "rdizi": lambda p, kt, n: {"helezon": _kt(kt, "helezon", 60) - 3, "foto": _kt(kt, "sökmeden", 150) - 3},
    "rasinma": lambda p, kt, n: {"b0": 4, "b1": _kt(kt, "körelmiş", 30) - 3, "mazot": _kt(kt, "mazotu", 80) - 3, "takim": _kt(kt, "takım", 120) - 3},
    "run": lambda p, kt, n: {"b0": 4, "b1": _kt(kt, "un", 20) - 3, "hizli": _kt(kt, "hızlı", 60) - 3, "yagmur": _kt(kt, "yağmurda", 120) - 3, "ufal": _kt(kt, "ufalansın", 200) - 3},
})
dv.JS_EK += r"""
Object.assign(SAHNE,{
 rdayi(el,t){ clouds(el,t); sallan(el,t); balon(el,t); poplar(el,t);
   const j=Math.abs(Math.sin(t*0.9))*-26; const g=$('.zipla',el); if(g) g.setAttribute('transform',`translate(745 ${1150+j}) scale(.46) rotate(${Math.sin(t*0.9)*2})`);
   let s=''; for(let i=0;i<10;i++){ const p=((t*1.2+i*8)%30)/30; s+=`<circle cx="${625-p*150+i*6}" cy="${1215-Math.sin(p*Math.PI)*90}" r="${6+i%3*3}" fill="#6d4c41" opacity="${(1-p).toFixed(2)}"/>`; } $('.kesek',el).innerHTML=s; },
 ryon(el,t){ bslk(el,t); poplar(el,t); const A=JSON.parse(el.dataset.a||'{}'), T=A.b1??100;
   $('.tam0',el).setAttribute('transform',`rotate(${t*4})`);
   const jit = t>=T ? Math.sin(t*2.2)*10 : 0; $('.tam1',el).setAttribute('transform',`translate(0 ${jit}) rotate(${t*4})`);
   let s=''; for(let i=0;i<8;i++){ const p=((t*1.4+i*6)%24)/24; s+=`<rect x="${120+p*110+i*4}" y="${1000-Math.sin(p*Math.PI)*70}" width="${18-i%3*3}" height="10" rx="3" fill="#8d6e4a" opacity="${(1-p).toFixed(2)}" transform="rotate(${p*90} ${130+p*110} 1000)"/>`; }
   if(t>=T){ for(let i=0;i<6;i++){ const p=((t*1.1+i*7)%20)/20; s+=`<text x="${700+i*30}" y="${960-p*90}" font-size="40" opacity="${(1-p).toFixed(2)}">💥</text>`; } }
   $('.parca',el).innerHTML=s; },
 rdizi(el,t){ bslk(el,t); poplar(el,t); const A=JSON.parse(el.dataset.a||'{}'), H=A.helezon??60;
   const aktif = Math.floor(t/6)%8; $$('.db',el).forEach((b,i)=>{ const on = t>=8 && i===aktif; b.setAttribute('opacity', on?1:0.55); b.setAttribute('transform', on?`translate(0 ${i%2?8:-8})`:''); });
   $('.helezon',el).setAttribute('opacity', Math.min(1,Math.max(0,(t-H)/10))); },
 rasinma(el,t){ pipf(el,t); bslk(el,t); poplar(el,t); },
 run(el,t){ bslk(el,t); poplar(el,t); const A=JSON.parse(el.dataset.a||'{}'), Y=A.yagmur??120;
   $('.yagmur',el).setAttribute('opacity', t>=Y-30 && t<Y+40 ? 1 : 0); $('.kaymak',el).setAttribute('opacity', Math.min(1,Math.max(0,(t-Y)/10)));
   $('.filiz',el).setAttribute('opacity', Math.min(1,Math.max(0,(t-Y-10)/10)));
   $$('.yagmur path',el).forEach((d,i)=>d.setAttribute('transform',`translate(${-((t*3+i*7)%20)} ${(t*14+i*30)%90})`)); },
});
"""
