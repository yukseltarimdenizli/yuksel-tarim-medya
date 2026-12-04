"""Dayı Soruyor #15 — pulluk taşa takılıp kırılıyor: emniyet cıvatası (kullanıcı onayı 04.12.2026).
  edayi    dayı + traktör ve pulluk, tarlada taş; "kalın cıvata taktım" ; kanca + balon
  esoru    usta: "Dayı, dur! sigortayı iptal etmişsin" — 🔩 = ⚡ pulluğun sigortası
  ebes     5 konu ikonu
  ecivata  1. SİGORTA: kesit — taş gelir, emniyet cıvatası kopar, gövde yukarı kaçar ✅
  ekalin   2. EN PAHALI HATA: kalın/sert cıvata kopmaz → gövde eğilir, şase çatlar 💥; üreticinin cıvatası + doğru sıkma
  edegis   3. CIVATA KOPUNCA: kaldır → yerine al → yeni cıvata; yedek cıvata + anahtar traktörde
  eyay     4. TAŞLI TARLA: yaylı / hidrolik emniyet — gövde kalkar, taşı geçince yerine döner (tekrarlı)
  eguven   5. CAN KURTARAN: kaldırılmış pulluğun altına girme; motoru durdur, indir/destekle, eldiven
Kapak: kapak_emniyet (zeytin-hardal zemin, taşa çarpmış dev pulluk gövdesi, ❌'li kalın cıvata, büyük Hasan Dayı).
Kaynaklar: Ankara Ü. açık ders (pulluk emniyet düzenleri: yay, emniyet cıvatası); Amazone (cıvata önceden belirlenmiş noktadan kopar,
gövde yukarı döner, kaldırılıp yeni cıvata takılır); AMTEC (yanlış sınıf/ölçü cıvata kopmaz → pahalı hasar; üretici cıvatası + tork);
Rabe Kormoran kılavuzu (orijinal emniyet cıvatası; eldiven; altında çalışma); Kverneland (yaprak yaylı / hidrolik emniyet, taşlı toprak).
Sahne içeriği y <= 1270.
"""
import dayi_video as dv
import dayi
import arka
import cizim
import soguk_sahneler as ss
from toprak_sahneler import pop, hap, zemin_krem, _kt

U = "<!--UST-->"
YESIL, KIRMIZI, MAVI, KOYU = "#2F5737", "#c62828", "#1565c0", "#14281A"
TOP, TOP2 = "#7a5233", "#5d4037"


def tas(cx, cy, r, cls="tas"):
    return (f'<g class="{cls}"><g transform="translate({cx} {cy})">'
            f'<path d="M{-r} {r*.2:.0f} Q{-r*.9:.0f} {-r*.7:.0f} {-r*.1:.0f} {-r*.85:.0f} Q{r*.8:.0f} {-r*.9:.0f} {r} {-r*.1:.0f} Q{r*1.05:.0f} {r*.75:.0f} {r*.1:.0f} {r*.8:.0f} Q{-r*.8:.0f} {r*.85:.0f} {-r} {r*.2:.0f} Z" fill="#9e9e9e" stroke="#616161" stroke-width="6"/>'
            f'<path d="M{-r*.5:.0f} {-r*.45:.0f} Q{-r*.1:.0f} {-r*.65:.0f} {r*.35:.0f} {-r*.5:.0f}" stroke="#e0e0e0" stroke-width="7" fill="none" stroke-linecap="round" opacity=".8"/>'
            f'<circle cx="{r*.3:.0f}" cy="{r*.25:.0f}" r="{r*.12:.0f}" fill="#757575"/></g></g>')


def civata(x, y, r=15, renk="#ffca28", cls="", kalin=False):
    """Kirişin üstünden görünen cıvata başı (altıgen) + pul. kalin=True: iri, koyu (yanlış cıvata)."""
    if kalin:
        r, renk = r * 1.7, "#455a64"
    pts = " ".join(f"{x + r*__import__('math').cos(__import__('math').radians(a)):.1f},{y + r*__import__('math').sin(__import__('math').radians(a)):.1f}" for a in range(0, 360, 60))
    return (f'<g class="{cls}"><circle cx="{x}" cy="{y}" r="{r*1.35:.0f}" fill="#cfd8dc" stroke="#546e7a" stroke-width="3"/>'
            f'<polygon points="{pts}" fill="{renk}" stroke="#5d4037" stroke-width="3"/><circle cx="{x}" cy="{y}" r="{r*.35:.0f}" fill="#8d6e63"/></g>')


def emniyetli(x, y, s=1.0, tip="civata", kol="kol", tas_cls="tas", toprak=True, tas_x=-520):
    """Kesitte tek pulluk gövdesi: (x,y) mafsal pimi; kiriş yatay, kol (.kol) mafsal etrafında döner.
    tip: civata (emniyet cıvatası, .kop1/.kop2 parçaları) | kalin (kalın cıvata, .catlak) | yay (yaylı, .yay).
    Taş (.tas) toprakta solda başlar; JS translate ile sağa kaydırır (traktör sola gidiyor)."""
    g = f'<g transform="translate({x} {y}) scale({s})">'
    if toprak:
        g += ('<rect x="-560" y="120" width="1000" height="230" rx="18" fill="#7a5233"/>'
              '<rect x="-560" y="120" width="1000" height="230" rx="18" filter="url(#a_doku)" opacity=".45"/>'
              '<rect x="-560" y="112" width="1000" height="18" rx="8" fill="#5d4037"/>'
              + "".join(f'<circle class="kesek" data-i="{k}" cx="{-540 + (k*83)%960}" cy="{150 + (k*47)%180}" r="{4+k%3*3}" fill="#4f3520"/>' for k in range(16)))
        g += tas(tas_x, 238, 56, tas_cls)
    # kiriş (şase)
    g += ('<g class="kiris"><rect x="-300" y="-28" width="560" height="56" rx="12" fill="#c62828" stroke="#7f1010" stroke-width="6"/>'
          '<path d="M-286 -14 H240" stroke="#ff8a80" stroke-width="6" opacity=".6" stroke-linecap="round"/></g>')
    if tip == "kalin":
        g += ('<g class="catlak" opacity="0"><path d="M30 -30 l14 18 l-12 10 l16 16 l-10 14" stroke="#1b1b1b" stroke-width="7" fill="none" stroke-linejoin="round"/>'
              '<path d="M150 -30 l-10 20 l14 8 l-8 26" stroke="#1b1b1b" stroke-width="6" fill="none" stroke-linejoin="round"/></g>')
    if tip == "yay":
        g += ('<g class="yay">' + '<path class="yaypath" d="" stroke="#263238" stroke-width="10" fill="none" stroke-linejoin="round"/></g>'
              '<rect x="150" y="-58" width="30" height="34" rx="6" fill="#7f1010"/>')
    # kol: mafsaldan aşağı, altta gövde
    g += f'<g class="{kol}">'
    g += ('<rect x="-26" y="-22" width="140" height="44" rx="10" fill="#8e1c1c" stroke="#5c0f0f" stroke-width="5"/>'
          '<path d="M0 0 C 0 70 30 130 70 175" stroke="#5c0f0f" stroke-width="54" fill="none" stroke-linecap="round"/>'
          '<path d="M0 0 C 0 70 30 130 70 175" stroke="#c62828" stroke-width="38" fill="none" stroke-linecap="round"/>')
    g += f'<g transform="translate(20 250) scale(.78)">{govde()}</g>'
    if tip == "yay":
        g += '<rect x="150" y="18" width="30" height="34" rx="6" fill="#7f1010" transform="translate(0 -26)"/>'
    g += '</g>'
    g += '<circle cx="0" cy="0" r="20" fill="#263238"/><circle cx="0" cy="0" r="8" fill="#b0bec5"/>'
    if tip == "civata":
        g += ('<g class="kop1">' + civata(90, 0, 16) + '</g>'
              '<g class="kop2" opacity="0"><rect x="78" y="-6" width="24" height="12" rx="3" fill="#ffca28" stroke="#5d4037" stroke-width="3"/></g>')
    elif tip == "kalin":
        g += civata(90, 0, 16, kalin=True)
    return g + '</g>'


def govde():
    """Yalın kulak + uç demiri (uç (0,0), gövde sağa-yukarı)."""
    return ('<path d="M40 -6 L250 -6 L250 8 L60 8 Z" fill="#78909c"/>'
            '<path d="M0 0 L120 0 C 190 -10 250 -80 270 -200 C 200 -190 120 -150 70 -90 C 40 -54 20 -26 0 0 Z" fill="#cfd8dc" stroke="#546e7a" stroke-width="6" stroke-linejoin="round"/>'
            '<path d="M60 -40 C 120 -70 190 -110 240 -170" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round" opacity=".8"/>'
            '<path d="M-40 6 L120 6 L110 -22 L10 -18 Z" fill="#37474f"/>')


ADIM = [("⬆️", "Pulluğu kaldır"), ("🔧", "Gövdeyi yerine al"), ("🔩", "Yeni cıvatayı tak, devam")]


# ------------------------------------------------------------------ sahneler
def s_edayi(p):
    A = p.get("_a", {})
    g = arka.manzara()
    g += f'<g transform="translate(830 1040) scale(.5)">{cizim.traktor("normal")}</g>'
    g += f'<g transform="translate(700 1060)">{cizim.pulluk(3, .55)}</g>'
    g += tas(330, 1135, 48, "tas0")
    g += pop('<g><circle cx="560" cy="790" r="62" fill="#FFD54F" stroke="#14281A" stroke-width="6"/><text x="560" y="815" text-anchor="middle" font-size="70">🔩</text></g>', A.get("civata", 30), 560, 790)
    g += dv.kisi(215, 2050, 1.42, "kasketli", "bel", "mutlu", "kisi-dayi")
    g += U
    if p.get("kanca"):
        g += pop(hap(540, 196, p["kanca"], KIRMIZI, "#fff", 36), A.get("kanca", 6), 540, 196)
    g += '<g class="balon" data-x="540" data-y="420">' + dayi.balon(70, 250, 940, 300, p.get("balon", ["?"]), 300, 640, 52) + '</g>'
    return g, (380, 900, 1.0, 1.1)


def s_esoru(p):
    A = p.get("_a", {})
    g = arka.manzara()
    g += f'<g transform="translate(640 1080) scale(.42)">{cizim.traktor("normal")}</g>'
    g += dv.kisi(150, 1960, .92, "kasketli", "bel", "endise", "kisi-dayi")
    g += dv.kisi(915, 1980, .98, "genc", "salla", "endise", "kisi-usta")
    g += U + pop('<g><rect x="150" y="460" width="780" height="150" rx="75" fill="#fff" stroke="#c62828" stroke-width="7" filter="url(#golge)"/>'
                 '<text x="540" y="556" text-anchor="middle" font-size="56" font-weight="900" fill="#c62828">🔩 = ⚡ Pulluğun sigortası</text></g>', A.get("sigorta", 30), 540, 535)
    g += pop(hap(540, 690, "Kalın cıvata = sigortayı iptal ❌", "#14281A", "#FFD54F", 40), A.get("iptal", 60), 540, 690)
    return g, (540, 900, 1.0, 1.05)


IKON = [("🔩", "Sigorta"), ("💸", "Pahalı hata"), ("🔧", "Değişim"), ("🌀", "Yaylı"), ("⛑️", "Can")]


def s_ebes(p):
    A = p.get("_a", {})
    g = arka.manzara()
    g += f'<g transform="translate(640 1080) scale(.42)">{cizim.traktor("normal")}</g>'
    g += dv.kisi(150, 1960, .92, "kasketli", "bel", "normal", "kisi-dayi")
    g += dv.kisi(915, 1980, .98, "genc", "isaret", "mutlu", "kisi-usta")
    g += U + pop(hap(540, 520, "Olur dayı, hem de en önemlisi 😉", YESIL, "#fff", 42), A.get("olur", 6), 540, 520)
    for i, (e, ad) in enumerate(IKON):
        x = 140 + i * 200
        g += pop(f'<g><circle cx="{x}" cy="690" r="68" fill="#2F5737" stroke="#E2B654" stroke-width="6" filter="url(#golge)"/>'
                 f'<text x="{x}" y="712" text-anchor="middle" font-size="60">{e}</text>'
                 f'<text x="{x}" y="800" text-anchor="middle" font-size="30" font-weight="900" fill="#14281A">{ad}</text></g>', A.get("bes", 9999) + i * 5, x, 690)
    return g, (540, 900, 1.0, 1.05)


def s_ecivata(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += pop(hap(540, 500, "🔩 Emniyet cıvatası = pulluğun sigortası", "#14281A", "#FFD54F", 34), A.get("sig", 4), 540, 500)
    g += emniyetli(600, 640, 1.0, "civata")
    g += pop(hap(320, 1010, "💥 Bilerek kopar", KIRMIZI, "#fff", 34, 360), A.get("kopar", 9999), 320, 1010)
    g += pop(hap(770, 1010, "⬆️ Gövde yukarı kaçar", YESIL, "#fff", 34, 420), A.get("kacar", 9999), 770, 1010)
    g += pop(hap(540, 1110, "✅ Pulluk da kurtulur, traktör de", YESIL, "#fff", 36), A.get("kurtul", 9999), 540, 1110)
    g += U + ss.rozet(1, 5, KIRMIZI) + dv.baslik("1. PULLUĞUN SİGORTASI", YESIL)
    return g, (540, 860, 1.0, 1.02)


def s_ekalin(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += pop(hap(540, 500, "❌ Kalın ya da sert cıvata takmak", KIRMIZI, "#fff", 36), A.get("kalin", 4), 540, 500)
    g += emniyetli(600, 640, 1.0, "kalin")
    g += '<g class="patla" opacity="0"><text x="660" y="640" text-anchor="middle" font-size="96">💥</text></g>'
    g += pop(hap(540, 1010, "O kopmaz → gövde eğilir, şase çatlar 💸", "#3e2723", "#fff", 34), A.get("egilir", 9999), 540, 1010)
    g += pop(hap(540, 1110, "✅ Üreticinin cıvatası, doğru sıkma ayarı", YESIL, "#fff", 34), A.get("uretici", 9999), 540, 1110)
    g += U + ss.rozet(2, 5, KIRMIZI) + dv.baslik("2. EN PAHALI HATA", YESIL)
    return g, (540, 860, 1.0, 1.02)


def s_edegis(p):
    A = p.get("_a", {})
    g = zemin_krem()
    for i, (e, metin) in enumerate(ADIM):
        y = 590 + i * 175
        g += pop(f'<g><rect x="110" y="{y-70}" width="860" height="140" rx="32" fill="#fff" stroke="#2F5737" stroke-width="6" filter="url(#golge)"/>'
                 f'<circle cx="200" cy="{y}" r="50" fill="#2F5737"/><text x="200" y="{y+18}" text-anchor="middle" font-size="50" font-weight="900" fill="#fff">{i+1}</text>'
                 f'<text x="300" y="{y+20}" font-size="56">{e}</text>'
                 f'<text x="380" y="{y+18}" font-size="44" font-weight="900" fill="#14281A">{metin}</text></g>', A.get(f"a{i}", 9999), 540, y)
    g += pop('<g><rect x="110" y="1090" width="860" height="160" rx="36" fill="#14281A" filter="url(#golge)"/>'
             '<text x="540" y="1158" text-anchor="middle" font-size="44" font-weight="900" fill="#FFD54F">🧰 Yedek cıvata + anahtar</text>'
             '<text x="540" y="1218" text-anchor="middle" font-size="40" font-weight="900" fill="#fff">hep traktörde dursun</text></g>', A.get("yedek", 9999), 540, 1170)
    g += U + ss.rozet(3, 5, KIRMIZI) + dv.baslik("3. CIVATA KOPUNCA", YESIL)
    return g, (540, 860, 1.0, 1.02)


def s_eyay(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += pop(hap(540, 500, "🌀 Yaylı ya da hidrolik emniyetli pulluk", "#14281A", "#FFD54F", 34), A.get("yayli", 4), 540, 500)
    g += emniyetli(600, 640, 1.0, "yay")
    g += pop(hap(320, 1010, "⬆️ Taşa çarpınca kalkar", KIRMIZI, "#fff", 32, 400), A.get("kalkar", 9999), 320, 1010)
    g += pop(hap(780, 1010, "🔄 Kendi yerine döner", YESIL, "#fff", 32, 400), A.get("doner", 9999), 780, 1010)
    g += pop(hap(540, 1110, "🚜 Durmadan sürersin", YESIL, "#fff", 38), A.get("durmadan", 9999), 540, 1110)
    g += U + ss.rozet(4, 5, KIRMIZI) + dv.baslik("4. TAŞLI TARLADA", YESIL)
    return g, (540, 860, 1.0, 1.02)


def s_eguven(p):
    A = p.get("_a", {})
    g = zemin_krem()
    # kaldırılmış pulluk + altında kişi silüeti, ⛔
    g += f'<g transform="translate(740 700)">{cizim.pulluk(3, .8)}</g>'
    g += ('<g transform="translate(400 900)" opacity=".9"><circle cx="0" cy="-70" r="34" fill="#546e7a"/>'
          '<path d="M-40 -30 Q0 -44 40 -30 L60 40 L20 40 L0 0 L-20 40 L-60 40 Z" fill="#546e7a"/></g>')
    g += '<rect x="80" y="960" width="920" height="14" rx="7" fill="#8d6e63"/>'
    g += pop('<g><circle cx="400" cy="860" r="120" fill="none" stroke="#c62828" stroke-width="22"/><path d="M315 945 L485 775" stroke="#c62828" stroke-width="22" stroke-linecap="round"/></g>', A.get("girme", 9999), 400, 860)
    g += pop(hap(540, 500, "⛔ Kaldırılmış pulluğun altına girme", KIRMIZI, "#fff", 36), A.get("girme", 9999), 540, 500)
    for i, (x, metin, k) in enumerate([(540, "🛑 Motoru durdur", "motor"), (540, "⬇️ Pulluğu indir ya da sağlam destekle", "indir"), (540, "🧤 Eldiven tak", "eldiven")]):
        g += pop(hap(x, 1050 + i * 85, metin, YESIL if i != 1 else "#14281A", "#fff" if i != 1 else "#FFD54F", 34), A.get(k, 9999), x, 1050 + i * 85)
    g += U + ss.rozet(5, 5, "#b8860b") + dv.baslik("5. CAN KURTARAN", YESIL)
    return g, (540, 860, 1.0, 1.02)


def kapak_emniyet(p):
    """Konuya özel kapak: zeytin-hardal zemin, taşa çarpmış dev pulluk gövdesi, ❌'li kalın cıvata, büyük Hasan Dayı (sağ alt)."""
    g = ('<defs><linearGradient id="ke_z" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b2a06"/><stop offset="1" stop-color="#6b6214"/></linearGradient></defs>'
         '<rect width="1080" height="1920" fill="url(#ke_z)"/>')
    g += '<circle cx="520" cy="900" r="330" fill="#a39322" opacity=".35"/>'
    g += emniyetli(560, 800, 1.05, "kalin", "kol0", "tas_k", True, -40)
    g += '<text x="500" y="1060" text-anchor="middle" font-size="120">💥</text>'
    g += ('<g transform="translate(880 690)"><circle r="76" fill="#c62828" stroke="#fff" stroke-width="8"/>'
          '<path d="M-34 -34 L34 34 M34 -34 L-34 34" stroke="#fff" stroke-width="18" stroke-linecap="round"/></g>'
          '<path d="M815 730 L690 790" stroke="#fff" stroke-width="8" stroke-linecap="round"/>')
    g += dv.kisi(850, 2000, .95, "kasketli", "bel", "endise", "kisi-dayi")
    return g


dv.KAPAK_GORSEL["emniyet"] = kapak_emniyet

dv.SAHNELER.update({"edayi": s_edayi, "esoru": s_esoru, "ebes": s_ebes, "ecivata": s_ecivata, "ekalin": s_ekalin,
                    "edegis": s_edegis, "eyay": s_eyay, "eguven": s_eguven})
dv.ANIM_EK.update({
    "edayi": lambda p, kt, n: {"kanca": 6, "civata": _kt(kt, "kalın", 90) - 3},
    "esoru": lambda p, kt, n: {"sigorta": _kt(kt, "sigortasını", 40) - 3, "iptal": _kt(kt, "iptal", 70) - 3},
    "ebes": lambda p, kt, n: {"olur": 6, "bes": _kt(kt, "beş", 30) - 3},
    "ecivata": lambda p, kt, n: {"sig": 4, "carp": _kt(kt, "takılınca", 90), "kopar": _kt(kt, "kopar", 110) - 3,
                                 "kacar": _kt(kt, "yukarı", 140) - 3, "kurtul": _kt(kt, "böylece", 200) - 3},
    "ekalin": lambda p, kt, n: {"kalin": 4, "carp": _kt(kt, "o", 120), "egilir": _kt(kt, "eğilir", 150) - 3, "uretici": _kt(kt, "üreticinin", 220) - 3},
    "edegis": lambda p, kt, n: {"a0": _kt(kt, "kaldır", 40) - 3, "a1": _kt(kt, "gövdeyi", 70) - 3, "a2": _kt(kt, "yeni", 100) - 3, "yedek": _kt(kt, "yedek", 160) - 3},
    "eyay": lambda p, kt, n: {"yayli": 4, "carp": _kt(kt, "gövde", 120), "kalkar": _kt(kt, "kalkar", 140) - 3, "doner": _kt(kt, "döner", 180) - 3,
                              "durmadan": _kt(kt, "durmadan", 210) - 3},
    "eguven": lambda p, kt, n: {"girme": _kt(kt, "altına", 40) - 3, "motor": _kt(kt, "motoru", 120) - 3, "indir": _kt(kt, "indir", 150) - 3,
                                "eldiven": _kt(kt, "eldiven", 200) - 3},
})
dv.JS_EK += r"""
function emTas(el,x){ const t=$('.tas',el); if(t) t.setAttribute('transform',`translate(${x} 0)`); }
function emKesek(el,t){ $$('.kesek',el).forEach((c,i)=>c.setAttribute('transform',`translate(${((t*6+i*60)%960)} 0)`)); }
function emYay(el,a){ const p=$('.yaypath',el); if(!p) return; // kiriş (165,-40) → kol üzerindeki (165,-8) döndürülmüş
  const r=a*Math.PI/180, x2=165*Math.cos(r)-(-8)*Math.sin(r), y2=165*Math.sin(r)+(-8)*Math.cos(r); let d=`M165 -42`;
  const n=7; for(let k=1;k<=n;k++){ const q=k/n, x=165+(x2-165)*q + (k%2?18:-18), y=-42+(y2+42)*q; d+=` L${x.toFixed(1)} ${y.toFixed(1)}`; }
  p.setAttribute('d', d+` L${x2.toFixed(1)} ${y2.toFixed(1)}`); }
Object.assign(SAHNE,{
 edayi(el,t){ clouds(el,t); sallan(el,t); balon(el,t); poplar(el,t); },
 esoru(el,t){ clouds(el,t); poplar(el,t); },
 ebes(el,t){ clouds(el,t); poplar(el,t); },
 ecivata(el,t){ bslk(el,t); poplar(el,t); const A=JSON.parse(el.dataset.a||'{}'), C=A.carp??90; emKesek(el,t);
   const yol = t<C ? -520+ (Math.min(1,(t-(C-60))/60))*480 : -40 + (t-C)*8;  // taş gövde ucuna (~-40) gelir, sonra geçer
   emTas(el, Math.max(-520, yol) + 520);
   const k=$('.kol',el), q=Math.min(1,Math.max(0,(t-C)/8)); k.setAttribute('transform',`rotate(${(-48*q*(2-q)).toFixed(1)})`);
   const p1=$('.kop1',el), p2=$('.kop2',el);
   if(t>=C){ const d=Math.min(1,(t-C)/14); p1.setAttribute('transform',`translate(${(-40*d).toFixed(0)} ${(-110*d+60*d*d).toFixed(0)}) rotate(${(-200*d).toFixed(0)} 90 0)`); p1.setAttribute('opacity',(1-d*0.7).toFixed(2)); p2.setAttribute('opacity',1); }
   else { p1.removeAttribute('transform'); p1.setAttribute('opacity',1); p2.setAttribute('opacity',0); } },
 ekalin(el,t){ bslk(el,t); poplar(el,t); const A=JSON.parse(el.dataset.a||'{}'), C=A.carp??120; emKesek(el, Math.min(t,C));
   const yol = t<C ? -520 + Math.min(1,Math.max(0,(t-(C-60))/60))*480 : -40; emTas(el, yol+520);
   const q=Math.min(1,Math.max(0,(t-C)/10)); const sars = t>=C && t<C+14 ? Math.sin((t-C)*2.2)*3 : 0;
   $('.kol',el).setAttribute('transform',`rotate(${(-9*q+sars).toFixed(1)})`);
   $('.kiris',el).setAttribute('transform',`rotate(${(-2.5*q).toFixed(2)} -300 0)`);
   $('.catlak',el).setAttribute('opacity', t>=C+4 ? 1 : 0);
   const pt=$('.patla',el); const e=Math.max(0,1-Math.abs(t-C-6)/14); pt.setAttribute('opacity', t>=C ? Math.max(e, t>C+20?0:e).toFixed(2) : 0); },
 edegis(el,t){ bslk(el,t); poplar(el,t); },
 eyay(el,t){ bslk(el,t); poplar(el,t); const A=JSON.parse(el.dataset.a||'{}'), C=A.carp??120; emKesek(el,t);
   const P=100, f=t-(C-50); let x=-520, a=0;
   if(f>=0){ const ph=f%P; x = -520 + ph*9; // taş sağa akar
     const tx=x; // gövde ucu ~-150
     if(tx>-60 && tx<200){ const u=(tx+60)/260; a = -40*Math.sin(Math.PI*Math.min(1,u)); } }
   emTas(el, x+520); $('.kol',el).setAttribute('transform',`rotate(${a.toFixed(1)})`); emYay(el,a); },
 eguven(el,t){ bslk(el,t); poplar(el,t); },
});
"""
