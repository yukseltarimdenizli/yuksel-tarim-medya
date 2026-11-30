"""Dayı Soruyor #7 — buğdayda merdane sahneleri.
  mdayi     dayı kesekli tarlada; kanca hapı + balon
  m1        1. EKİMDEN SONRA: toprak kesiti, kesekli yüzey; merdane geçer, yüzey düzelir, tohum toprağa değer, filizler düzgün çıkar
  m2        2. KIŞTAN SONRA: don kabarması — üst katman kabarır, kökler kopar; baharda merdane geçer, kökler yeniden toprakta
  mkapanis  dayı el sallar, yorum sorusu + takip
Diğerleri: tepki (dayi_video), skaydet/smadde (soguk_sahneler), mbayi/mkopru/mimza (marka_sahneler).
Sahne içeriği y <= 1270.
"""
import random
import dayi_video as dv
import arka
import soguk_sahneler as ss
from cizim import etiket
from toprak_sahneler import pop, hap, emo, zemin_krem, _kt

U = "<!--UST-->"
TOP, ALT = 820, 1200          # kesitte yüzey ve alt sınır


def merdane(r=64):
    """Yandan merdane: dişli silindir + çeki kolu (sağa, traktöre doğru). (0,0) = silindir merkezi."""
    dis = "".join(f'<path d="M0 {-r} l-9 -14 l18 0 Z" transform="rotate({k*30})" fill="#37474f"/>' for k in range(12))
    return ('<g class="merdane">'
            f'<ellipse cx="0" cy="{r+6}" rx="{r+20}" ry="10" fill="#000" opacity=".2"/>'
            f'<path d="M0 0 L{r+150} {-r-40} L{r+230} {-r-40}" stroke="#c62828" stroke-width="18" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M0 0 L{r+120} {-r+10}" stroke="#a31f1f" stroke-width="14" stroke-linecap="round"/>'
            f'<g class="mdon">{dis}<circle r="{r}" fill="#546e7a" stroke="#263238" stroke-width="8"/>'
            f'<circle r="{r*.62:.0f}" fill="none" stroke="#90a4ae" stroke-width="6"/><path d="M{-r*.6:.0f} 0 H{r*.6:.0f} M0 {-r*.6:.0f} V{r*.6:.0f}" stroke="#90a4ae" stroke-width="6"/>'
            f'<circle r="12" fill="#E2B654"/></g></g>')


def _kesit_alt():
    g = (f'<rect x="0" y="{TOP}" width="1080" height="{ALT-TOP}" fill="#7a5233"/>'
         f'<rect x="0" y="{TOP}" width="1080" height="{ALT-TOP}" filter="url(#a_doku)" opacity=".6"/>'
         + "".join(f'<ellipse cx="{(k*97)%1080}" cy="{TOP+40+(k*53)%(ALT-TOP-50)}" rx="{8+k%4*5}" ry="{5+k%3*3}" fill="#5e3d22"/>' for k in range(40)))
    g += f'<rect x="0" y="{ALT}" width="1080" height="{1920-ALT}" fill="#4e3219"/><rect x="0" y="{ALT}" width="1080" height="{1920-ALT}" filter="url(#a_doku2)" opacity=".6"/>'
    return g


def _kesekler(rnd):
    g = ""
    for k in range(16):
        x = 20 + k * 68 + rnd.randint(-10, 10); w = rnd.randint(54, 86); h = rnd.randint(40, 70)
        g += (f'<path d="M{x} {TOP+6} q{w*.1:.0f} {-h} {w*.45:.0f} {-h*.95:.0f} q{w*.4:.0f} {-h*.05:.0f} {w*.55:.0f} {h*.9:.0f} Z" fill="#8d6040" stroke="#5e3d22" stroke-width="4"/>'
              f'<path d="M{x+w*.2:.0f} {TOP-h*.6:.0f} q{w*.15:.0f} -8 {w*.3:.0f} 0" stroke="#b08860" stroke-width="5" fill="none"/>')
    # hava boşlukları + boşlukta kalan tohumlar
    for k in range(7):
        x = 90 + k * 150
        g += f'<ellipse cx="{x}" cy="{TOP+60}" rx="44" ry="22" fill="#2b1a0e" opacity=".8"/><ellipse cx="{x}" cy="{TOP+62}" rx="14" ry="8" fill="#E2B654"/>'
    return g


def _duz():
    g = f'<rect x="0" y="{TOP-6}" width="1080" height="14" fill="#6a4529"/>'
    for k in range(7):
        x = 90 + k * 150
        g += (f'<ellipse cx="{x}" cy="{TOP+62}" rx="14" ry="8" fill="#E2B654"/>'
              f'<g class="filiz" data-x="{x}" data-y="{TOP}" opacity="0"><path d="M{x} {TOP+56} V{TOP-70}" stroke="#7cb342" stroke-width="9" stroke-linecap="round"/>'
              f'<path d="M{x} {TOP-20} q-26 -12 -40 -46" stroke="#8bc34a" stroke-width="8" fill="none" stroke-linecap="round"/></g>')
    return g


def s_mdayi(p):
    A = p.get("_a", {})
    rnd = random.Random(7)
    g = arka.manzara()
    for k in range(40):   # ön planda kesekler
        x = rnd.randint(-20, 1100); y = 1230 + (k * 37) % 220; w = rnd.randint(40, 90)
        g += f'<path d="M{x} {y} q{w*.2:.0f} {-w*.55:.0f} {w*.5:.0f} {-w*.5:.0f} q{w*.35:.0f} 0 {w*.5:.0f} {w*.5:.0f} Z" fill="#8d6040" stroke="#5e3d22" stroke-width="3"/>'
    g += dv.kisi(330, 2050, 1.42, "kasketli", "bel", "endise", "kisi-dayi")
    g += U
    if p.get("kanca"):
        g += pop(hap(540, 196, p["kanca"], "#c62828", "#fff", 38), A.get("kanca", 12), 540, 196)
    g += '<g class="balon" data-x="540" data-y="420">' + dv.dayi.balon(70, 250, 940, 300, p.get("balon", ["?"]), 300, 640, 52) + '</g>'
    return g, (340, 860, 1.0, 1.12)


def s_m1(p):
    A = p.get("_a", {})
    rnd = random.Random(3)
    g = '<rect width="1080" height="1920" fill="url(#a_gok)"/>' + arka._bulut(800, 560, .6)
    g += _kesit_alt()
    g += ('<defs><clipPath id="m1on"><rect class="onrect" x="0" y="600" width="1080" height="700"/></clipPath>'
          '<clipPath id="m1arka"><rect class="arkarect" x="0" y="600" width="0" height="700"/></clipPath></defs>')
    g += f'<g clip-path="url(#m1on)">{_kesekler(rnd)}</g><g clip-path="url(#m1arka)">{_duz()}</g>'
    g += f'<g class="mgec" transform="translate(-300 {TOP-64})">{merdane()}</g>'
    g += pop(hap(540, 1110, "Kuru + kesekli toprak → ÇEK ✅", "#2F5737", "#fff", 40), A.get("kuru", 20), 540, 1110)
    g += etiket(300, 1000, 240, TOP + 62, "Tohum toprağa değer", A.get("deger", 9999), "#2e7d32")
    g += etiket(500, 650, 560, TOP - 60, "Düzgün çıkış", A.get("cikis", 9999), "#2e7d32")
    g += U + ss.rozet(1, 3, "#2F5737") + dv.baslik("1. EKİMDEN SONRA", "#2F5737") + dv.pip(925, 460, 110)
    return g, (540, 900, 1.0, 1.03)


def s_m2(p):
    A = p.get("_a", {})
    Y0 = 880
    g = '<rect width="1080" height="1920" fill="url(#a_gok)"/>' + arka._bulut(220, 600, .55)
    g += (f'<rect x="0" y="{Y0}" width="1080" height="{ALT-Y0}" fill="#7a5233"/><rect x="0" y="{Y0}" width="1080" height="{ALT-Y0}" filter="url(#a_doku)" opacity=".6"/>'
          f'<rect x="0" y="{ALT}" width="1080" height="{1920-ALT}" fill="#4e3219"/><rect x="0" y="{ALT}" width="1080" height="{1920-ALT}" filter="url(#a_doku2)" opacity=".6"/>')
    g += '<g class="kokler"></g>'
    bitki = ""
    for x in (180, 420, 660, 900):
        bitki += (f'<path d="M{x} {Y0} V{Y0-120}" stroke="#7cb342" stroke-width="10" stroke-linecap="round"/>'
                  + "".join(f'<path d="M{x} {Y0-10} q{s*(30+k*8)} -{40+k*20} {s*(46+k*14)} -{100+k*30}" stroke="{c}" stroke-width="8" fill="none" stroke-linecap="round"/>'
                            for k, (s, c) in enumerate([(-1, "#8bc34a"), (1, "#7cb342"), (-1, "#689f38")])))
    g += (f'<g class="kabar"><rect x="0" y="{Y0}" width="1080" height="90" fill="#8d6040"/><rect x="0" y="{Y0}" width="1080" height="90" filter="url(#a_doku)" opacity=".7"/>'
          + "".join(f'<text class="buz" x="{60+k*125}" y="{Y0+70}" font-size="44" opacity="0">❄️</text>' for k in range(9))
          + bitki + '</g>')
    g += f'<g class="mgec" transform="translate(-300 {Y0-64})">{merdane()}</g>'
    g += '<g class="kopuk"></g>'
    g += pop(hap(540, 1110, "Donup çözülür → toprak kabarır", "#1565c0", "#fff", 38), A.get("don", 20), 540, 1110)
    g += pop(hap(540, 1110, "Sapa kalkmadan + toprak tavında ✅", "#2F5737", "#fff", 38), A.get("tav", 9999), 540, 1110, 'data-z="1"')
    g += U + ss.rozet(2, 3, "#1565c0") + dv.baslik("2. KIŞTAN SONRA", "#1565c0") + dv.pip(925, 460, 110)
    return g, (540, 900, 1.0, 1.03)


def s_mkapanis(p):
    A = p.get("_a", {})
    g = '<rect width="1080" height="1920" fill="#2F5737"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#36633f"/>' for x, y, r in [(100, 700, 120), (1000, 1500, 200), (960, 300, 70)])
    g += '<rect x="0" y="1300" width="1080" height="620" fill="#264a2e"/>'
    g += (f'<text x="540" y="420" text-anchor="middle" font-size="58" font-weight="900" fill="#fff">{p.get("soru1", "Siz merdaneyi")}</text>'
          f'<text x="540" y="500" text-anchor="middle" font-size="58" font-weight="900" fill="#FFD54F">{p.get("soru2", "ne zaman çekiyorsunuz?")}</text>'
          '<text x="540" y="590" text-anchor="middle" font-size="44" font-weight="800" fill="#fff">Yorumlara yazın 💬</text>')
    g += dv.kisi(300, 1770, .95, "kasketli", "salla", "mutlu", "kisi-dayi")
    g += ('<g class="takip" transform="translate(600 860)"><rect class="btn" width="400" height="110" rx="55" fill="#FE2C55" filter="url(#golge)"/>'
          '<text class="btnyazi" x="200" y="74" text-anchor="middle" font-size="50" font-weight="900" fill="#fff">+ Takip et</text><text class="el" x="230" y="200" font-size="110">👆</text></g>')
    return g, (540, 1100, 1.0, 1.03)


dv.SAHNELER.update({"mdayi": s_mdayi, "m1": s_m1, "m2": s_m2, "mkapanis": s_mkapanis})
dv.ANIM_EK.update({
    "mdayi": lambda p, kt, n: {"kanca": 12},
    "m1": lambda p, kt, n: {"kuru": _kt(kt, "kuru", 30) - 3, "gec": _kt(kt, "kabarık", 90) - 6, "deger": _kt(kt, "tohum", 120) - 2, "cikis": _kt(kt, "buğday", 160) - 2},
    "m2": lambda p, kt, n: {"don": _kt(kt, "donup", 20) - 3, "kop": _kt(kt, "kökleri", 60) - 2, "gec": _kt(kt, "merdane", 140) - 10, "tav": _kt(kt, "tavına", 110) - 3},
    "mkapanis": lambda p, kt, n: {"tap": _kt(kt, "takip", n - 40)},
})
dv.JS_EK += r"""
function mgecis(el,t,G,dur){ const x=-300+Math.max(0,Math.min(1,(t-G)/dur))*1600; const m=$('.mgec',el); const y=+m.getAttribute('transform').split(' ')[1].replace(')','');
  m.setAttribute('transform',`translate(${x} ${y})`); $$('.mdon',el).forEach(d=>d.setAttribute('transform',`rotate(${(x/64)*57.3})`)); return x; }
Object.assign(SAHNE,{
 mdayi(el,t){ clouds(el,t); sallan(el,t); balon(el,t); poplar(el,t); },
 m1(el,t){ clouds(el,t); pipf(el,t); bslk(el,t); poplar(el,t); etiketler(el,t); const A=JSON.parse(el.dataset.a||'{}'), G=A.gec??90;
   const x=mgecis(el,t,G,75); const kx=Math.max(0,Math.min(1080,x));
   $('.arkarect',el).setAttribute('width',kx); $('.onrect',el).setAttribute('x',kx); $('.onrect',el).setAttribute('width',1080-kx);
   const C=A.cikis??160; $$('.filiz',el).forEach((f,i)=>{ const e=ease((t-C-i*3)/16), fx=+f.dataset.x, fy=+f.dataset.y; f.setAttribute('opacity',e>0?1:0); f.setAttribute('transform',`translate(${fx} ${fy+56}) scale(1 ${Math.max(.001,e)}) translate(${-fx} ${-fy-56})`); }); },
 m2(el,t){ clouds(el,t); pipf(el,t); bslk(el,t); etiketler(el,t); const A=JSON.parse(el.dataset.a||'{}'), D=A.don??20, K=A.kop??60, G=A.gec??140, T=A.tav??9999;
   poplar(el,t); const ilk=$$('.pop',el)[0]; if(ilk && t>=T-2) ilk.setAttribute('opacity',Math.max(0,1-ease((t-T+2)/6)));
   const x=mgecis(el,t,G,70); const ger = Math.max(0,Math.min(1,(x-60)/900));
   const lift = 46*ease((t-D)/30)*(1-ger); $('.kabar',el).setAttribute('transform',`translate(0 ${-lift})`);
   $$('.buz',el).forEach((b,i)=>b.setAttribute('opacity', (ease((t-D-i*2)/10)*(1-ger)).toFixed(2)));
   let k=''; const kop = t>=K && lift>20; [180,420,660,900].forEach(px=>{ const y0=880-lift+80;
     if(kop){ k+=`<path d="M${px} ${y0} q-16 40 -10 ${70-lift*.4}" stroke="#f3e5c0" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M${px-40} 1060 q20 -40 22 -${30-lift*.2}" stroke="#f3e5c0" stroke-width="7" fill="none" stroke-linecap="round"/>`; }
     else { k+=`<path d="M${px} ${y0} Q${px-20} 1000 ${px-40} 1060 M${px} ${y0} Q${px+30} 1010 ${px+60} 1080 M${px} ${y0} Q${px} 1050 ${px+6} 1130" stroke="#f3e5c0" stroke-width="7" fill="none" stroke-linecap="round"/>`; } });
   $('.kokler',el).innerHTML=k;
   let z=''; if(kop){ [180,420,660,900].forEach(px=>{ z+=`<g transform="translate(${px-30} ${985-lift*.5})"><circle r="26" fill="#e53935" stroke="#fff" stroke-width="5"/><path d="M-10 -10 L10 10 M10 -10 L-10 10" stroke="#fff" stroke-width="6" stroke-linecap="round"/></g>`; }); }
   else if(ger>=1){ [180,420,660,900].forEach(px=>{ z+=`<g transform="translate(${px+40} 1000)"><circle r="24" fill="#43a047" stroke="#fff" stroke-width="5"/><path d="M-10 0 L-3 8 L11 -8" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round"/></g>`; }); }
   $('.kopuk',el).innerHTML=z; },
 mkapanis(el,t){ SAHNE.skapanis(el,t); },
});
"""
