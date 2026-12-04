"""Dayı Soruyor #14 — kontağı hemen kapatırsan turbo yanar (kullanıcı onayı 04.12.2026, taslak).
  trbdayi    dayı + tarladan gelen traktör, egzozdan sıcak hava; kanca + balon
  trbsoru    usta soruya soruyla cevap: "hemen yatağa mı uzanırsın?"
  trbbes     5 konu ikonu
  trbneden   1. NEDEN YANAR: turbo kesiti, dönen çarklar, yağ akışı; kontak kapanınca yağ durur, mil ısınır, yağ kömürleşir
  trbrolanti 2. ÇÖZÜM: 2 dakika rölanti (devir göstergesi + geri sayım), turbo kırmızıdan griye soğur, "aletini toplarken çalışsın"
  trbsoguk   3. SOĞUKTA GAZA BOĞMA: kar, devir ibresi fırlar ❌, birkaç dakika ısıt
  trbfiltre  4. HAVA FİLTRESİ VE YAĞ: kirli/temiz filtre, toz kanatlara, kirli yağ
  trbbelirti 5. BELİRTİLER: mavi duman, güç düşer, yağ eksiltir → ustaya göster
Kapak: kapak_turbo (petrol yeşili zemin, kızarmış dev turbo, OFF konumunda kontak anahtarı, köşede şaşkın Hasan Dayı).
Kaynaklar: LS Tractor MT458/MT468 kullanım kılavuzu (ağır işten sonra ~2 dk düşük rölanti; turbo ve manifold soğusun; çalıştırınca ısıtma);
MAHLE turboşarj hasar broşürü (sıcak kapatma → yağ deliklerinde koklaşma; soğuk motorda yüksek devir → yağ filmi kopabilir; hava filtresi);
Volvo CE (sıcak kapatma, 2 dakika; belirtiler: mavi duman, basınç düşüşü, yağ tüketimi; 40.000+ devir). Sahne içeriği y <= 1270.
"""
import math
import dayi_video as dv
import dayi
import arka
import cizim
import soguk_sahneler as ss
from toprak_sahneler import pop, hap, zemin_krem, _kt

U = "<!--UST-->"
YESIL, KIRMIZI, MAVI, KOYU = "#2F5737", "#c62828", "#1565c0", "#14281A"


def cark(r, n=9, renk="#cfd8dc", cls=""):
    """Turbo çarkı (önden): göbek + kavisli kanatlar; cls ile döndürülür."""
    g = f'<g class="{cls}">'
    for k in range(n):
        a = k * 360 / n
        g += f'<path d="M0 0 Q{r*0.55:.0f} {-r*0.2:.0f} {r:.0f} {-r*0.05:.0f} L{r*0.95:.0f} {r*0.18:.0f} Q{r*0.5:.0f} {r*0.12:.0f} 0 0 Z" fill="{renk}" stroke="#455a64" stroke-width="3" transform="rotate({a:.0f})"/>'
    return g + f'<circle r="{r*0.22:.0f}" fill="#78909c" stroke="#37474f" stroke-width="4"/></g>'


def turbo(x, y, s=1.0, kesit=True):
    """Turbo (yandan kesit): solda kompresör (temiz hava), sağda türbin (egzoz), ortada yağlı yatak gövdesi + mil.
    Sınıflar: .ck (kompresör çarkı), .tk (türbin çarkı), .sicak (kızıllık), .yag (akan yağ), .kok (kömürleşme), .mil."""
    g = f'<g transform="translate({x} {y}) scale({s})">'
    # kompresör salyangozu
    g += ('<path d="M-200 -150 a150 150 0 1 0 150 150 L-50 -40 Z" fill="#b0bec5" stroke="#546e7a" stroke-width="8"/>'
          '<circle cx="-200" cy="0" r="120" fill="#eceff1" stroke="#546e7a" stroke-width="6"/>')
    g += f'<g transform="translate(-200 0)">{cark(100, 9, "#e0e0e0", "ck")}</g>'
    # türbin salyangozu (dökme, kızarabilir)
    g += ('<path d="M200 -150 a150 150 0 1 1 -150 150 L50 -40 Z" fill="#5d4037" stroke="#3e2723" stroke-width="8"/>'
          '<circle cx="200" cy="0" r="120" fill="#6d4c41" stroke="#3e2723" stroke-width="6"/>'
          '<circle class="sicak" cx="200" cy="0" r="150" fill="#ff5722" opacity="0"/>')
    g += f'<g transform="translate(200 0)">{cark(100, 11, "#a1887f", "tk")}</g>'
    # yatak gövdesi + mil
    g += ('<rect x="-80" y="-70" width="160" height="140" rx="18" fill="#90a4ae" stroke="#455a64" stroke-width="8"/>'
          '<rect class="mil" x="-200" y="-9" width="400" height="18" rx="9" fill="#607d8b"/>'
          '<rect x="-12" y="-170" width="24" height="100" fill="#8d6e3a" stroke="#5d4037" stroke-width="4"/>'
          '<g class="yag">' + "".join(f'<circle class="dam" data-i="{k}" cx="0" cy="{-160 + k*24}" r="8" fill="#ffb300"/>' for k in range(4)) + '</g>'
          '<g class="kok" opacity="0">' + "".join(f'<circle cx="{-60 + (k*29)%120}" cy="{-40 + (k*23)%80}" r="{5 + k%3*3}" fill="#1b1b1b"/>' for k in range(12)) + '</g>')
    return g + '</g>'


def devir(cx, cy, r, cls="dvibre"):
    """Devir göstergesi (x100 d/dk): 0-30; ibre .{cls}."""
    g = f'<g transform="translate({cx} {cy})" filter="url(#golge)"><circle r="{r+18}" fill="#263238"/><circle r="{r}" fill="#fafafa"/>'
    g += f'<path d="M{math.sin(math.radians(80))*r*.85:.0f} {-math.cos(math.radians(80))*r*.85:.0f} A{r*.85} {r*.85} 0 0 1 {math.sin(math.radians(130))*r*.85:.0f} {-math.cos(math.radians(130))*r*.85:.0f}" stroke="#e53935" stroke-width="{r*.1:.0f}" fill="none"/>'
    for v in range(0, 31, 5):
        a = math.radians(-130 + v / 30 * 260)
        g += (f'<path d="M{math.sin(a)*r*.72:.0f} {-math.cos(a)*r*.72:.0f} L{math.sin(a)*r*.9:.0f} {-math.cos(a)*r*.9:.0f}" stroke="#263238" stroke-width="7" stroke-linecap="round"/>'
              f'<text x="{math.sin(a)*r*.56:.0f}" y="{-math.cos(a)*r*.56+14:.0f}" text-anchor="middle" font-size="{r*.17:.0f}" font-weight="900" fill="#263238">{v}</text>')
    g += f'<text y="{r*.45:.0f}" text-anchor="middle" font-size="{r*.12:.0f}" font-weight="800" fill="#78909c">x100 d/dk</text>'
    g += f'<g class="{cls}"><path d="M-9 0 L-3 {-r*.82:.0f} L3 {-r*.82:.0f} L9 0 Z" fill="#d32f2f"/></g><circle r="{r*.1:.0f}" fill="#263238"/></g>'
    return g


def kar(n=26):
    return '<g class="kar">' + "".join(f'<circle data-i="{k}" cx="{(k*97)%1080}" cy="{(k*151)%1300}" r="{5+k%4*2}" fill="#fff" opacity=".9"/>' for k in range(n)) + '</g>'


# ------------------------------------------------------------------ sahneler
def s_trbdayi(p):
    A = p.get("_a", {})
    g = arka.manzara()
    g += f'<g transform="translate(800 1040) scale(.5)">{cizim.traktor("normal")}</g>'
    g += '<g class="isi">' + "".join(f'<path data-i="{k}" d="M{745 + k*18} 880 q-14 -30 0 -60 q14 -30 0 -60" stroke="#ff7043" stroke-width="7" fill="none" opacity=".6" stroke-linecap="round"/>' for k in range(3)) + '</g>'
    g += pop('<g><circle cx="640" cy="760" r="54" fill="#FFD54F" stroke="#14281A" stroke-width="6"/><text x="640" y="784" text-anchor="middle" font-size="64">🔑</text></g>', A.get("anahtar", 30), 640, 760)
    g += dv.kisi(215, 2050, 1.42, "kasketli", "bel", "mutlu", "kisi-dayi")
    g += U
    if p.get("kanca"):
        g += pop(hap(540, 196, p["kanca"], KIRMIZI, "#fff", 36), A.get("kanca", 6), 540, 196)
    g += '<g class="balon" data-x="540" data-y="420">' + dayi.balon(70, 250, 940, 300, p.get("balon", ["?"]), 300, 640, 52) + '</g>'
    return g, (380, 900, 1.0, 1.1)


def s_trbsoru(p):
    A = p.get("_a", {})
    g = arka.manzara()
    g += f'<g transform="translate(600 1080) scale(.42)">{cizim.traktor("normal")}</g>'
    g += dv.kisi(150, 1960, .92, "kasketli", "bel", "normal", "kisi-dayi")
    g += dv.kisi(915, 1980, .98, "genc", "isaret", "mutlu", "kisi-usta")
    g += U + pop('<g><rect x="190" y="470" width="700" height="120" rx="60" fill="#fff" stroke="#2F5737" stroke-width="6" filter="url(#golge)"/>'
                 '<text x="540" y="552" text-anchor="middle" font-size="50" font-weight="900" fill="#2F5737">🛏️ Hemen yatar mısın?</text></g>', A.get("yatak", 30), 540, 530)
    return g, (540, 900, 1.0, 1.05)


IKON = [("🔥", "Neden"), ("⏱️", "2 dakika"), ("❄️", "Soğukta"), ("🌬️", "Filtre"), ("💨", "Belirti")]


def s_trbbes(p):
    A = p.get("_a", {})
    g = arka.manzara()
    g += f'<g transform="translate(600 1080) scale(.42)">{cizim.traktor("normal")}</g>'
    g += dv.kisi(150, 1960, .92, "kasketli", "bel", "mutlu", "kisi-dayi")
    g += dv.kisi(915, 1980, .98, "genc", "isaret", "mutlu", "kisi-usta")
    g += U + pop(hap(540, 520, "Turbo da öyle: önce soluklanır 😌", YESIL, "#fff", 42), A.get("oyle", 6), 540, 520)
    for i, (e, ad) in enumerate(IKON):
        x = 140 + i * 200
        g += pop(f'<g><circle cx="{x}" cy="690" r="68" fill="#2F5737" stroke="#E2B654" stroke-width="6" filter="url(#golge)"/>'
                 f'<text x="{x}" y="712" text-anchor="middle" font-size="60">{e}</text>'
                 f'<text x="{x}" y="800" text-anchor="middle" font-size="30" font-weight="900" fill="#14281A">{ad}</text></g>', A.get("bes", 9999) + i * 5, x, 690)
    return g, (540, 900, 1.0, 1.05)


def s_trbneden(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += pop(hap(260, 500, "💨 Temiz hava", MAVI, "#fff", 32, 300), A.get("hava", 9999), 260, 500)
    g += pop(hap(820, 500, "🔥 Sıcak egzoz", KIRMIZI, "#fff", 32, 300), A.get("egzoz", 9999), 820, 500)
    g += turbo(540, 800, 1.2)
    g += pop(hap(540, 1060, "🌀 Dakikada on binlerce devir", "#14281A", "#FFD54F", 34), A.get("devir", 9999), 540, 1060)
    g += pop(hap(540, 1170, "🔑 Kontak kapanınca yağ durur → yağ pişer, kömürleşir", KIRMIZI, "#fff", 28), A.get("kontak", 9999), 540, 1170)
    g += pop(hap(540, 1255, "Yağ delikleri tıkanır, turbo yanar ❌", "#3e2723", "#fff", 32), A.get("tikar", 9999), 540, 1255)
    g += U + ss.rozet(1, 5, KIRMIZI) + dv.baslik("1. NEDEN YANAR?", YESIL)
    return g, (540, 860, 1.0, 1.02)


def s_trbrolanti(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += devir(300, 720, 190)
    g += ('<g transform="translate(790 720)"><circle r="190" fill="#2F5737" stroke="#E2B654" stroke-width="10" filter="url(#golge)"/>'
          '<path class="saatdolu" d="" fill="#E2B654" opacity=".35"/>'
          '<text class="saat" y="36" text-anchor="middle" font-size="110" font-weight="900" fill="#fff">2:00</text>'
          '<text y="110" text-anchor="middle" font-size="34" font-weight="800" fill="#FFD54F">RÖLANTİ</text></g>')
    g += f'<g class="mturbo">{turbo(540, 1035, .36)}</g>'
    g += pop(hap(540, 470, "📘 LS kılavuzu: ağır işten sonra ~2 dk rölanti", "#14281A", "#FFD54F", 30), A.get("ls", 9999), 540, 470)
    g += pop(hap(540, 1215, "🧰 Aletini toplarken çalışsın, 2 dakika geçer gider", YESIL, "#fff", 30), A.get("alet", 9999), 540, 1215)
    g += U + ss.rozet(2, 5, KIRMIZI) + dv.baslik("2. İKİ DAKİKA RÖLANTİ", YESIL)
    return g, (540, 860, 1.0, 1.02)


def s_trbsoguk(p):
    A = p.get("_a", {})
    g = '<rect width="1080" height="1920" fill="#dceefa"/>' + kar()
    g += devir(540, 760, 230, "sgibre")
    g += '<g class="xx" opacity="0"><circle cx="760" cy="560" r="70" fill="#c62828"/><text x="760" y="585" text-anchor="middle" font-size="70" font-weight="900" fill="#fff">✕</text></g>'
    g += pop(hap(540, 1060, "❄️ Soğuk motoru hemen gaza boğma", KIRMIZI, "#fff", 36), A.get("boğ", 9999), 540, 1060)
    g += pop(hap(540, 1150, "Turbodaki yağ filmi kopabilir", "#14281A", "#FFD54F", 34), A.get("film", 9999), 540, 1150)
    g += pop(hap(540, 1240, "🔥 Birkaç dakika ısıt · kışın biraz daha uzun", YESIL, "#fff", 32), A.get("isit", 9999), 540, 1240)
    g += U + ss.rozet(3, 5, KIRMIZI) + dv.baslik("3. SOĞUKTA GAZA BOĞMA", YESIL)
    return g, (540, 860, 1.0, 1.02)


def filtre(x, y, kirli=False):
    renk, cizgi = ("#8d6e63", "#5d4037") if kirli else ("#fff3c4", "#c9a74e")
    g = (f'<g transform="translate({x} {y})"><rect x="-110" y="-150" width="220" height="300" rx="26" fill="{renk}" stroke="#455a64" stroke-width="8"/>'
         + "".join(f'<path d="M{-90 + k*20} -130 V130" stroke="{cizgi}" stroke-width="6"/>' for k in range(10))
         + '<rect x="-120" y="-170" width="240" height="34" rx="12" fill="#37474f"/><rect x="-120" y="138" width="240" height="34" rx="12" fill="#37474f"/>')
    if kirli:
        g += "".join(f'<circle cx="{-80 + (k*37)%160}" cy="{-110 + (k*53)%220}" r="{6 + k%3*3}" fill="#4e342e"/>' for k in range(14))
    return g + '</g>'


def s_trbfiltre(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += pop(hap(270, 500, "TEMİZ ✅", YESIL, "#fff", 36, 260), A.get("f0", 4), 270, 500)
    g += pop(hap(810, 500, "KİRLİ ❌", KIRMIZI, "#fff", 36, 260), A.get("f1", 9999), 810, 500)
    g += pop(filtre(270, 730, False), A.get("f0", 4), 270, 730)
    g += pop(filtre(810, 730, True), A.get("f1", 9999), 810, 730)
    g += '<g class="toz" opacity="0">' + "".join(f'<circle data-i="{k}" cx="810" cy="900" r="{4 + k%3*2}" fill="#6d4c41"/>' for k in range(14)) + '</g>'
    g += f'<g transform="translate(540 1010)">{cark(70, 9, "#e0e0e0", "ck2")}</g>'
    g += pop(hap(540, 1110, "🌬️ Kaçan toz turbonun kanatlarını yer", KIRMIZI, "#fff", 32), A.get("toz", 9999), 540, 1110)
    g += pop(hap(540, 1185, "🛢️ Kirli yağ yatakları bozar", "#3e2723", "#fff", 32), A.get("yag", 9999), 540, 1185)
    g += pop(hap(540, 1260, "📘 Filtre ve yağı kılavuzdaki zamanda değiştir", "#14281A", "#FFD54F", 30), A.get("degis", 9999), 540, 1260)
    g += U + ss.rozet(4, 5, KIRMIZI) + dv.baslik("4. HAVA FİLTRESİ VE YAĞ", YESIL)
    return g, (540, 860, 1.0, 1.02)


def s_trbbelirti(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += f'<g transform="translate(560 1000) scale(.62)">{cizim.traktor("endise")}</g>'
    g += '<g class="mvduman" opacity="0">' + "".join(f'<circle data-i="{k}" cx="757" cy="630" r="{30 + k*7}" fill="#64b5f6" opacity=".55"/>' for k in range(6)) + '</g>'
    for i, (x, metin, anah) in enumerate([(210, "💨 Mavi duman", "duman"), (540, "📉 Güç düşer", "guc"), (870, "🛢️ Yağ eksiltir", "yag")]):
        g += pop(hap(x, 500, metin, "#14281A", "#FFD54F", 32, 300), A.get(anah, 9999), x, 500)
    g += pop(hap(540, 1215, "Birini görürsen bekleme, ustana göster 🔧", KIRMIZI, "#fff", 32), A.get("usta", 9999), 540, 1215)
    g += U + ss.rozet(5, 5, "#b8860b") + dv.baslik("5. BELİRTİLER", YESIL)
    return g, (540, 860, 1.0, 1.02)


def kapak_turbo(p):
    """Konuya özel kapak: petrol yeşili zemin, kızarmış dev turbo, OFF'taki kontak anahtarı, köşede şaşkın Hasan Dayı."""
    g = ('<defs><linearGradient id="kt_z" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#03201f"/><stop offset="1" stop-color="#0e5450"/></linearGradient>'
         '<radialGradient id="kt_kor" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffcc80"/><stop offset=".45" stop-color="#ff5722"/><stop offset="1" stop-color="#ff5722" stop-opacity="0"/></radialGradient></defs>'
         '<rect width="1080" height="1920" fill="url(#kt_z)"/>')
    g += '<circle cx="600" cy="880" r="300" fill="url(#kt_kor)" opacity=".75"/>'
    g += turbo(470, 880, 1.05)
    g += '<g transform="translate(790 880)"><circle r="95" fill="url(#kt_kor)"/></g>'
    g += ''.join(f'<path d="M{640 + k*55} 690 q-16 -36 0 -72 q16 -36 0 -72" stroke="#ffab91" stroke-width="10" fill="none" opacity=".7" stroke-linecap="round"/>' for k in range(4))
    g += ('<g transform="translate(200 1190) scale(.8)"><circle r="110" fill="#263238" stroke="#fff" stroke-width="8"/><circle r="70" fill="#37474f"/>'
          '<rect x="-14" y="-90" width="28" height="80" rx="10" fill="#E2B654" transform="rotate(-40)"/>'
          '<text x="0" y="12" text-anchor="middle" font-size="40" font-weight="900" fill="#ff5252" transform="translate(175 0)">OFF</text></g>')
    g += dv.kisi(850, 2000, .95, "kasketli", "bel", "endise", "kisi-dayi")
    return g


dv.KAPAK_GORSEL["turbo"] = kapak_turbo

dv.SAHNELER.update({"trbdayi": s_trbdayi, "trbsoru": s_trbsoru, "trbbes": s_trbbes, "trbneden": s_trbneden, "trbrolanti": s_trbrolanti,
                    "trbsoguk": s_trbsoguk, "trbfiltre": s_trbfiltre, "trbbelirti": s_trbbelirti})
dv.ANIM_EK.update({
    "trbdayi": lambda p, kt, n: {"kanca": 6, "anahtar": _kt(kt, "kontağı", 40) - 3},
    "trbsoru": lambda p, kt, n: {"yatak": _kt(kt, "yatağa", 30) - 3},
    "trbbes": lambda p, kt, n: {"oyle": 6, "bes": _kt(kt, "beş", 60) - 3},
    "trbneden": lambda p, kt, n: {"hava": 8, "egzoz": _kt(kt, "egzozla", 30) - 3, "devir": _kt(kt, "devir", 80) - 3,
                                  "kontak": _kt(kt, "kontağı", 140) - 3, "dur": _kt(kt, "durur", 160), "tikar": _kt(kt, "tıkar", 260) - 3},
    "trbrolanti": lambda p, kt, n: {"rol": _kt(kt, "rölantide", 60), "ls": _kt(kt, "ls'in", 150) - 3, "alet": _kt(kt, "aletini", 250) - 3},
    "trbsoguk": lambda p, kt, n: {"boğ": _kt(kt, "gaza", 30) - 3, "yuksek": _kt(kt, "yüksek", 80), "film": _kt(kt, "yağ", 120) - 3, "isit": _kt(kt, "ısıt", 170) - 3},
    "trbfiltre": lambda p, kt, n: {"f0": 4, "f1": _kt(kt, "filtreden", 40) - 3, "toz": _kt(kt, "toz", 60) - 3, "yag": _kt(kt, "kirli", 110) - 3,
                                   "degis": _kt(kt, "değiştir", 200) - 3},
    "trbbelirti": lambda p, kt, n: {"duman": _kt(kt, "mavi", 50) - 3, "guc": _kt(kt, "güç", 80) - 3, "yag": _kt(kt, "yağ", 110) - 3,
                                    "usta": _kt(kt, "bekleme", 170) - 3},
})
dv.JS_EK += r"""
function trbDon(el,t,hiz){ const c=$('.ck',el), k=$('.tk',el); if(c) c.setAttribute('transform',`rotate(${t*hiz})`); if(k) k.setAttribute('transform',`rotate(${-t*hiz*1.2})`); }
Object.assign(SAHNE,{
 trbdayi(el,t){ clouds(el,t); sallan(el,t); balon(el,t); poplar(el,t);
   $$('.isi path',el).forEach((p,i)=>p.setAttribute('transform',`translate(0 ${-((t*2+i*20)%60)})`)); },
 trbsoru(el,t){ clouds(el,t); poplar(el,t); },
 trbbes(el,t){ clouds(el,t); poplar(el,t); },
 trbneden(el,t){ bslk(el,t); poplar(el,t); const A=JSON.parse(el.dataset.a||'{}'), D=A.dur??160, K=A.tikar??260;
   const hiz = t<D ? 22 : Math.max(0, 22 - (t-D)*0.4); trbDon(el,t,hiz);
   $('.sicak',el).setAttribute('opacity', (0.25+0.2*Math.min(1,t/60) + (t>=D?0.25:0)).toFixed(2));
   $$('.dam',el).forEach((d,i)=>{ d.setAttribute('cy', (-160 + ((t*3+i*24)%96)).toFixed(0)); d.setAttribute('opacity', t<D ? 1 : 0); });
   $('.mil',el).setAttribute('fill', t>=D ? '#ff7043' : '#607d8b'); $('.kok',el).setAttribute('opacity', Math.min(1,Math.max(0,(t-D-20)/40))); },
 trbrolanti(el,t){ bslk(el,t); poplar(el,t); const A=JSON.parse(el.dataset.a||'{}'), R=A.rol??60;
   const ib=$('.dvibre',el); const v = t<R ? 22-14*Math.min(1,t/R) : 8+0.4*Math.sin(t*0.6); ib.setAttribute('transform',`rotate(${-130+v/30*260})`);
   const sure=Math.max(0,120-Math.max(0,(t-R))*0.5); const m=Math.floor(sure/60), s=Math.floor(sure%60);
   $('.saat',el).textContent = `${m}:${String(s).padStart(2,'0')}`;
   const f=1-sure/120, a=f*2*Math.PI; $('.saatdolu',el).setAttribute('d', f<=0?'':`M0 0 L0 -190 A190 190 0 ${a>Math.PI?1:0} 1 ${(Math.sin(a)*190).toFixed(1)} ${(-Math.cos(a)*190).toFixed(1)} Z`);
   $('.sicak',el).setAttribute('opacity', (0.7*(1-f)).toFixed(2)); trbDon(el,t,8); },
 trbsoguk(el,t){ bslk(el,t); poplar(el,t); const A=JSON.parse(el.dataset.a||'{}'), Y=A.yuksek??80, I=A.isit??170;
   const v = t<Y ? 6 : (t<I ? 28+Math.sin(t*1.3) : 9+0.4*Math.sin(t*0.5)); $('.sgibre',el).setAttribute('transform',`rotate(${-130+v/30*260})`);
   $('.xx',el).setAttribute('opacity', t>=Y && t<I ? 1 : 0);
   $$('.kar circle',el).forEach((c,i)=>c.setAttribute('transform',`translate(${Math.sin(t*0.05+i)*20} ${(t*2+i*40)%400})`)); },
 trbfiltre(el,t){ bslk(el,t); poplar(el,t); const A=JSON.parse(el.dataset.a||'{}'), Z=A.toz??60;
   const c=$('.ck2',el); if(c) c.setAttribute('transform',`rotate(${t*14})`);
   const g=$('.toz',el); g.setAttribute('opacity', t>=Z ? 1 : 0);
   $$('.toz circle',el).forEach((d,i)=>{ const q=((t*1.5+i*7)%60)/60; d.setAttribute('cx',(810-q*270+Math.sin(i)*20).toFixed(0)); d.setAttribute('cy',(900+q*110).toFixed(0)); }); },
 trbbelirti(el,t){ bslk(el,t); poplar(el,t); const A=JSON.parse(el.dataset.a||'{}'), D=A.duman??50;
   const g=$('.mvduman',el); g.setAttribute('opacity', t>=D ? 1 : 0);
   $$('.mvduman circle',el).forEach((c,i)=>{ const q=((t*1.2+i*10)%60)/60; c.setAttribute('cy',(630-q*200).toFixed(0)); c.setAttribute('cx',(757-q*90).toFixed(0)); c.setAttribute('opacity',(0.6*(1-q)).toFixed(2)); }); },
});
"""
