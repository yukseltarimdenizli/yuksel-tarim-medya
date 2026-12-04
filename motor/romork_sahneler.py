"""Dayı Soruyor #16 — römorkla yokuş inerken traktör devrilir (kullanıcı onayı 04.12.2026).
  rdayi   dayı + yokuştan inen traktör-römork; kanca + balon
  rsoru   usta: "süzüldüğünü sanıyorsun, römork seni itiyor" — yokuşta itiş oku
  rbes    5 konu ikonu
  ritis   1. RÖMORK İTER: yandan yokuş + itiş oku, enerji çubuğu (3/4 römork); üstten görünüşte makaslama
  rvites  2. VİTES: H vites şeması, N ❌, küçük vites ✅, motor freni
  rpedal  3. FREN PEDALLARI: iki pedal + kilit; ayrıkken tek tarafa fren → traktör savrulur (üstten)
  ryuk    4. YÜK: tonaj plakası; tek dingilde yük arkada → ok kalkar, arka aks hafifler
  rinis   5. ÇOĞU KİŞİ BİLMİYOR: çıktığın yokuştan inemeyebilirsin; en hafif eğimden dümdüz ✅, yana ❌
Kapak: kapak_romork (gece mavisi zemin, yokuş aşağı inen traktörü arkadan iten römork, N ❌ vites topuzu, büyük Hasan Dayı).
Kaynaklar: Tarım ve Orman Bak. (Samsun) Tarım Makineleri Kullanım Güvenliği (römork itici kuvvet; uygun vites + motor freni, debriyajla inme/boşa alma yok;
fren pedalları bağlı, değilse savrulur; römork frenini test et; tonaj; tek akslıda yük arkada → ok kalkar, arka aks hafifler);
HSE (römork traktörü iter ve döndürür; çıkılan yokuştan her zaman güvenle inilmez; en hafif eğimden düz in); HSA (yokuştan önce vites seç, motor freni);
RSA (dolu römork hareket enerjisinin %75'ine kadar). Sahne içeriği y <= 1270.
"""
import dayi_video as dv
import dayi
import arka
import cizim
import soguk_sahneler as ss
from toprak_sahneler import pop, hap, zemin_krem, _kt

U = "<!--UST-->"
YESIL, KIRMIZI, MAVI, KOYU = "#2F5737", "#c62828", "#1565c0", "#14281A"


def romork(w=620, renk="#c62828", koyu="#7f1010", dingil=1, yuk=None):
    """Yandan römork; (0,0) çeki halkası (traktör askı ucuna denk), gövde sola uzanır, teker zemini y=0.
    yuk: None | 'on' | 'arka' | 'dolu' — kasadaki çuval yığını."""
    x0, x1 = -w - 150, -150
    g = '<g class="rmk">'
    g += f'<path d="M0 -112 L{x1+20} -150" stroke="#263238" stroke-width="18" stroke-linecap="round"/><circle cx="0" cy="-112" r="14" fill="#263238"/>'
    g += f'<rect x="{x0}" y="-170" width="{w}" height="30" rx="8" fill="#37474f"/>'
    # kasa
    g += (f'<rect x="{x0}" y="-390" width="{w}" height="220" rx="12" fill="{renk}" stroke="{koyu}" stroke-width="8"/>'
          + "".join(f'<path d="M{x0+12} {-350+k*44} H{x1-12}" stroke="{koyu}" stroke-width="5" opacity=".55"/>' for k in range(4))
          + f'<path d="M{(x0+x1)/2:.0f} -390 V-170" stroke="{koyu}" stroke-width="10"/>'
          + f'<text x="{(x0+x1)/2 + 90:.0f}" y="-250" font-size="40" font-weight="900" fill="#fff" opacity=".85">SER-SED</text>')
    if yuk:
        xs = {"on": [x1 - 200, x1 - 110], "arka": [x0 + 30, x0 + 120, x0 + 210], "dolu": [x0 + 30 + k * 95 for k in range(int(w / 95))]}[yuk]
        for i, x in enumerate(xs):
            for j in range(2 if yuk != "dolu" else 2):
                g += f'<rect x="{x}" y="{-470 - j*80}" width="88" height="78" rx="14" fill="#e8d5a6" stroke="#a1887f" stroke-width="5"/>'
    # tekerler
    cx = [(x0 + x1) / 2] if dingil == 1 else [(x0 + x1) / 2 - 110, (x0 + x1) / 2 + 110]
    for c in cx:
        g += cizim.teker(c, -95, 95, "rtek")
    return g + '</g>'


def ust_trk(cls="ustrk"):
    """Üstten traktör + römork (makaslama). (0,0) çeki noktası; traktör sağa, römork sola. Traktör .{cls} döner."""
    g = '<g>'
    g += ('<g class="ustrm"><rect x="-420" y="-90" width="380" height="180" rx="18" fill="#c62828" stroke="#7f1010" stroke-width="7"/>'
          '<rect x="-300" y="-112" width="70" height="26" rx="8" fill="#263238"/><rect x="-300" y="86" width="70" height="26" rx="8" fill="#263238"/>'
          '<path d="M-40 0 L0 0" stroke="#263238" stroke-width="16"/></g>')
    g += (f'<g class="{cls}"><rect x="20" y="-70" width="300" height="140" rx="26" fill="#1565c0" stroke="#0d3c73" stroke-width="7"/>'
          '<rect x="40" y="-106" width="100" height="40" rx="10" fill="#263238"/><rect x="40" y="66" width="100" height="40" rx="10" fill="#263238"/>'
          '<rect x="250" y="-92" width="60" height="26" rx="8" fill="#263238"/><rect x="250" y="66" width="60" height="26" rx="8" fill="#263238"/>'
          '<rect x="60" y="-46" width="90" height="92" rx="14" fill="#90caf9" opacity=".8"/></g>')
    return g + '<circle r="12" fill="#263238"/></g>'


def yokus(aci=14, renk="#7cb342", koyu="#558b2f"):
    """Soldan sağa inen yokuş zemini (krem sahne için)."""
    return (f'<g transform="rotate({aci} 540 1000)"><rect x="-300" y="1000" width="1700" height="700" fill="{renk}"/>'
            f'<rect x="-300" y="992" width="1700" height="18" fill="{koyu}"/></g>')


IKON = [("🚛", "İtiş"), ("⚙️", "Vites"), ("🔗", "Pedallar"), ("⚖️", "Yük"), ("⛰️", "İniş")]


# ------------------------------------------------------------------ sahneler
def s_rdayi(p):
    A = p.get("_a", {})
    g = arka.manzara()
    g += '<path d="M380 1060 L1080 1210 L1080 1260 L380 1110 Z" fill="#8d6e63" opacity=".55"/>'
    g += f'<g class="rgrup" transform="translate(860 1180) rotate(12) scale(.36)">{romork(560)}{cizim.traktor("endise")}</g>'
    g += pop('<g><circle cx="560" cy="800" r="60" fill="#FFD54F" stroke="#14281A" stroke-width="6"/><text x="560" y="826" text-anchor="middle" font-size="64" font-weight="900" fill="#c62828">N</text></g>', A.get("bos", 30), 560, 800)
    g += dv.kisi(215, 2050, 1.42, "kasketli", "bel", "mutlu", "kisi-dayi")
    g += U
    if p.get("kanca"):
        g += pop(hap(540, 196, p["kanca"], KIRMIZI, "#fff", 34), A.get("kanca", 6), 540, 196)
    g += '<g class="balon" data-x="540" data-y="420">' + dayi.balon(70, 250, 940, 300, p.get("balon", ["?"]), 300, 640, 52) + '</g>'
    return g, (380, 900, 1.0, 1.1)


def s_rsoru(p):
    A = p.get("_a", {})
    g = arka.manzara()
    g += f'<g transform="translate(720 1110) rotate(12) scale(.34)">{romork(560)}{cizim.traktor("endise")}</g>'
    g += pop('<g><path d="M330 900 L560 950" stroke="#c62828" stroke-width="26" stroke-linecap="round"/><path d="M600 958 L520 900 L540 990 Z" fill="#c62828"/></g>', A.get("itiyor", 40), 460, 930)
    g += dv.kisi(150, 1960, .92, "kasketli", "bel", "endise", "kisi-dayi")
    g += dv.kisi(915, 1980, .98, "genc", "isaret", "mutlu", "kisi-usta")
    g += U + pop(hap(540, 520, "🚛 Römork seni arkadan itiyor!", KIRMIZI, "#fff", 44), A.get("itiyor", 40), 540, 520)
    return g, (540, 900, 1.0, 1.05)


def s_rbes(p):
    A = p.get("_a", {})
    g = arka.manzara()
    g += f'<g transform="translate(720 1110) rotate(12) scale(.34)">{romork(560)}{cizim.traktor("normal")}</g>'
    g += dv.kisi(150, 1960, .92, "kasketli", "bel", "normal", "kisi-dayi")
    g += dv.kisi(915, 1980, .98, "genc", "isaret", "mutlu", "kisi-usta")
    g += U + pop(hap(540, 520, "Yokuşta işler tersine döner 🔄", YESIL, "#fff", 42), A.get("ters", 6), 540, 520)
    for i, (e, ad) in enumerate(IKON):
        x = 140 + i * 200
        g += pop(f'<g><circle cx="{x}" cy="690" r="68" fill="#2F5737" stroke="#E2B654" stroke-width="6" filter="url(#golge)"/>'
                 f'<text x="{x}" y="712" text-anchor="middle" font-size="60">{e}</text>'
                 f'<text x="{x}" y="800" text-anchor="middle" font-size="30" font-weight="900" fill="#14281A">{ad}</text></g>', A.get("bes", 9999) + i * 5, x, 690)
    return g, (540, 900, 1.0, 1.05)


def s_ritis(p):
    A = p.get("_a", {})
    g = zemin_krem()
    # üstte yandan: yokuş + itiş
    g += '<path d="M60 760 L1020 900 L1020 940 L60 800 Z" fill="#8d6e63"/>'
    g += f'<g transform="translate(700 875) rotate(8.3) scale(.3)">{romork(560, yuk="dolu")}{cizim.traktor("endise")}</g>'
    g += pop('<g><path d="M300 690 L470 715" stroke="#c62828" stroke-width="22" stroke-linecap="round"/><path d="M510 722 L440 680 L450 755 Z" fill="#c62828"/></g>', A.get("iter", 9999), 400, 710)
    g += pop(hap(540, 500, "⬇️ Yokuşta römork itici kuvvet yapar", "#14281A", "#FFD54F", 34), A.get("itici", 4), 540, 500)
    # altta üstten: makaslama
    g += f'<g transform="translate(560 1050) scale(.62)">{ust_trk()}</g>'
    g += pop(hap(540, 1150, "💨 Traktörü arkadan iter, savurur", KIRMIZI, "#fff", 34), A.get("savur", 9999), 540, 1150)
    # enerji çubuğu
    g += ('<g class="enerji" opacity="0"><rect x="120" y="1210" width="840" height="56" rx="28" fill="#e0e0e0"/>'
          '<rect x="120" y="1210" width="210" height="56" rx="28" fill="#1565c0"/><rect class="enrm" x="330" y="1210" width="630" height="56" rx="0" fill="#c62828"/>'
          '<text x="225" y="1249" text-anchor="middle" font-size="30" font-weight="900" fill="#fff">🚜 1/4</text>'
          '<text x="645" y="1249" text-anchor="middle" font-size="30" font-weight="900" fill="#fff">🚛 Dolu römork: enerjinin 3/4\'ü</text></g>')
    g += U + ss.rozet(1, 5, KIRMIZI) + dv.baslik("1. RÖMORK İTER", YESIL)
    return g, (540, 860, 1.0, 1.02)


def s_rvites(p):
    A = p.get("_a", {})
    g = zemin_krem()
    # H vites şeması
    g += ('<g transform="translate(250 780) scale(.82)"><rect x="-220" y="-230" width="440" height="460" rx="40" fill="#263238" filter="url(#golge)"/>'
          '<path d="M-120 -140 V140 M0 -140 V140 M120 -140 V140 M-120 0 H120" stroke="#90a4ae" stroke-width="26" stroke-linecap="round"/>')
    for x, y, t in [(-120, -170, "1"), (-120, 175, "2"), (0, -170, "3"), (0, 175, "4"), (120, -170, "5"), (120, 175, "R")]:
        g += f'<text x="{x}" y="{y + 14}" text-anchor="middle" font-size="40" font-weight="900" fill="#fff">{t}</text>'
    g += ('<g class="topuz"><circle r="44" fill="#E2B654" stroke="#fff" stroke-width="6"/><text y="16" text-anchor="middle" font-size="44" font-weight="900" fill="#14281A">N</text></g>'
          '<g class="nx" opacity="0"><circle cx="0" cy="0" r="70" fill="none" stroke="#c62828" stroke-width="14"/><path d="M-50 -50 L50 50" stroke="#c62828" stroke-width="14"/></g></g>')
    # sağ: kurallar
    g += pop(hap(730, 600, "❌ Vites boşta", KIRMIZI, "#fff", 30, 500), A.get("bos", 9999), 730, 600)
    g += pop(hap(730, 690, "❌ Debriyaj basılı", KIRMIZI, "#fff", 30, 500), A.get("debriyaj", 9999), 730, 690)
    g += pop(hap(730, 800, "✅ Yokuştan önce küçük vites", YESIL, "#fff", 30, 500), A.get("kucuk", 9999), 730, 800)
    g += pop(hap(730, 890, "✅ Motor freniyle in", YESIL, "#fff", 30, 500), A.get("motor", 9999), 730, 890)
    g += pop(hap(540, 1130, "⚠️ Yokuşun ortasında vites değiştirme", "#14281A", "#FFD54F", 36), A.get("orta", 9999), 540, 1130)
    g += U + ss.rozet(2, 5, KIRMIZI) + dv.baslik("2. VİTESİ BOŞA ALMA", YESIL)
    return g, (540, 860, 1.0, 1.02)


def s_rpedal(p):
    A = p.get("_a", {})
    g = zemin_krem()
    # iki fren pedalı + kilit
    g += ('<g transform="translate(300 760)">'
          '<path d="M-70 -200 V40" stroke="#455a64" stroke-width="26"/><path d="M70 -200 V40" stroke="#455a64" stroke-width="26"/>'
          '<rect x="-130" y="30" width="120" height="70" rx="16" fill="#37474f" stroke="#1c262b" stroke-width="5"/>'
          '<rect x="10" y="30" width="120" height="70" rx="16" fill="#37474f" stroke="#1c262b" stroke-width="5"/>'
          '<g class="kilit"><rect x="-90" y="-60" width="180" height="30" rx="12" fill="#E2B654" stroke="#8d6e1a" stroke-width="5"/></g>'
          '<text x="-70" y="170" text-anchor="middle" font-size="34" font-weight="900" fill="#14281A">SOL</text>'
          '<text x="70" y="170" text-anchor="middle" font-size="34" font-weight="900" fill="#14281A">SAĞ</text></g>')
    # sağ: üstten savrulma
    g += f'<g transform="translate(760 760) rotate(-90) scale(.55)">{ust_trk("pdtrk")}</g>'
    g += pop(hap(760, 520, "Pedallar ayrıksa ↪️ savrulur", KIRMIZI, "#fff", 30, 440), A.get("ayrik", 9999), 760, 520)
    g += pop(hap(540, 1060, "🔗 Yola çıkmadan pedalları birbirine bağla", YESIL, "#fff", 32), A.get("bagli", 4), 540, 1060)
    g += pop(hap(540, 1160, "🛑 Yola çıkınca hafif fren · römork frenini dene", "#14281A", "#FFD54F", 30), A.get("dene", 9999), 540, 1160)
    g += U + ss.rozet(3, 5, KIRMIZI) + dv.baslik("3. FREN PEDALLARI", YESIL)
    return g, (540, 860, 1.0, 1.02)


def s_ryuk(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += '<rect x="40" y="1000" width="1000" height="18" rx="8" fill="#8d6e63"/>'
    g += f'<g transform="translate(760 1000) scale(.42)"><g class="ykrm">{romork(560, yuk="arka")}</g>{cizim.traktor("endise")}</g>'
    g += pop('<g transform="translate(250 600)"><rect x="-160" y="-50" width="320" height="100" rx="14" fill="#eceff1" stroke="#455a64" stroke-width="6"/>'
             '<text y="16" text-anchor="middle" font-size="46" font-weight="900" fill="#14281A">MAKS. 6 TON</text></g>', A.get("tonaj", 4), 250, 600)
    g += pop(hap(740, 600, "❌ Fazlası: fren tutmaz", KIRMIZI, "#fff", 30, 440), A.get("fazla", 9999), 740, 600)
    g += pop(hap(540, 1080, "Tek dingil · yük arkada → ok kalkar ⬆️", "#3e2723", "#fff", 32), A.get("arka", 9999), 540, 1080)
    g += pop(hap(540, 1170, "Traktörün arka aksı hafifler, fren azalır", KIRMIZI, "#fff", 32), A.get("hafif", 9999), 540, 1170)
    g += pop(hap(540, 1255, "✅ Yükü dingil üstüne dengeli koy", YESIL, "#fff", 32), A.get("denge", 9999), 540, 1255)
    g += U + ss.rozet(4, 5, KIRMIZI) + dv.baslik("4. YÜK", YESIL)
    return g, (540, 860, 1.0, 1.02)


def s_rinis(p):
    A = p.get("_a", {})
    g = zemin_krem()
    # tepe
    g += '<path d="M60 1000 Q300 520 540 520 Q780 520 1020 1000 Z" fill="#9ccc65" stroke="#689f38" stroke-width="8"/>'
    g += '<path d="M60 1000 H1020" stroke="#689f38" stroke-width="10"/>'
    g += pop('<g><path d="M470 560 Q380 760 160 980" stroke="#2F5737" stroke-width="16" stroke-dasharray="26 18" fill="none"/>'
             '<circle cx="200" cy="940" r="40" fill="#2F5737"/><text x="200" y="955" text-anchor="middle" font-size="44" fill="#fff">✓</text></g>', A.get("duz", 9999), 300, 800)
    g += pop('<g><path d="M610 560 Q900 640 700 760 Q520 860 900 960" stroke="#c62828" stroke-width="16" stroke-dasharray="26 18" fill="none"/>'
             '<circle cx="860" cy="760" r="40" fill="#c62828"/><text x="860" y="776" text-anchor="middle" font-size="44" font-weight="900" fill="#fff">✕</text></g>', A.get("yana", 9999), 760, 760)
    g += f'<g transform="translate(560 560) rotate(-6) scale(.16)">{romork(560)}{cizim.traktor("normal")}</g>'
    g += pop(hap(560, 470, "⛰️ Çıktığın yokuştan inemeyebilirsin", "#14281A", "#FFD54F", 32), A.get("inemez", 4), 540, 470)
    g += pop(hap(540, 1080, "✅ En hafif eğimden dümdüz in", YESIL, "#fff", 34), A.get("duz", 9999), 540, 1080)
    g += pop(hap(540, 1170, "❌ Yokuşta yana dönme", KIRMIZI, "#fff", 34), A.get("yana", 9999), 540, 1170)
    g += pop(hap(540, 1255, "🐢 Yavaş git", "#14281A", "#FFD54F", 34), A.get("yavas", 9999), 540, 1255)
    g += U + ss.rozet(5, 5, "#b8860b") + dv.baslik("5. ÇOĞU KİŞİ BİLMİYOR", YESIL)
    return g, (540, 860, 1.0, 1.02)


def kapak_romork(p):
    """Konuya özel kapak: gece mavisi zemin, yokuş aşağı inen traktörü arkadan iten römork + kırmızı itiş oku, N ❌ vites topuzu, büyük Hasan Dayı."""
    g = ('<defs><linearGradient id="kr_z" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#061230"/><stop offset="1" stop-color="#1d3a78"/></linearGradient></defs>'
         '<rect width="1080" height="1920" fill="url(#kr_z)"/>')
    g += '<path d="M-20 820 L1100 1080 L1100 1300 L-20 1040 Z" fill="#3e2c22"/><path d="M-20 820 L1100 1080" stroke="#6d4c41" stroke-width="14"/>'
    g += f'<g transform="translate(760 1060) rotate(13) scale(.46)">{romork(560, yuk="dolu")}{cizim.traktor("endise")}</g>'
    g += ('<g><path d="M60 700 L330 762" stroke="#ff1744" stroke-width="34" stroke-linecap="round"/><path d="M390 776 L290 708 L300 820 Z" fill="#ff1744"/></g>')
    g += ('<g transform="translate(190 1140) scale(.8)"><circle r="92" fill="#E2B654" stroke="#fff" stroke-width="8"/>'
          '<text y="34" text-anchor="middle" font-size="100" font-weight="900" fill="#14281A">N</text>'
          '<circle r="112" fill="none" stroke="#ff1744" stroke-width="18"/><path d="M-80 -80 L80 80" stroke="#ff1744" stroke-width="18"/></g>')
    g += dv.kisi(850, 2000, .95, "kasketli", "bel", "endise", "kisi-dayi")
    return g


dv.KAPAK_GORSEL["romork"] = kapak_romork

dv.SAHNELER.update({"rdayi": s_rdayi, "rsoru": s_rsoru, "rbes": s_rbes, "ritis": s_ritis, "rvites": s_rvites,
                    "rpedal": s_rpedal, "ryuk": s_ryuk, "rinis": s_rinis})
dv.ANIM_EK.update({
    "rdayi": lambda p, kt, n: {"kanca": 6, "bos": _kt(kt, "boşa", 40) - 3},
    "rsoru": lambda p, kt, n: {"itiyor": _kt(kt, "römork", 50) - 3},
    "rbes": lambda p, kt, n: {"ters": 6, "bes": _kt(kt, "beş", 40) - 3},
    "ritis": lambda p, kt, n: {"itici": 4, "iter": _kt(kt, "itici", 60) - 3, "savur": _kt(kt, "savurur", 130) - 3, "enerji": _kt(kt, "dolu", 200) - 3},
    "rvites": lambda p, kt, n: {"bos": _kt(kt, "boşa", 30) - 3, "debriyaj": _kt(kt, "debriyaja", 60) - 3, "kucuk": _kt(kt, "küçük", 120) - 3,
                                "motor": _kt(kt, "motor", 160) - 3, "orta": _kt(kt, "ortasında", 220) - 3},
    "rpedal": lambda p, kt, n: {"bagli": 4, "ayrik": _kt(kt, "ayrıksa", 90) - 3, "dene": _kt(kt, "yola", 170) - 3},
    "ryuk": lambda p, kt, n: {"tonaj": 4, "fazla": _kt(kt, "fazlasını", 70) - 3, "arka": _kt(kt, "arkaya", 170) - 3, "kalk": _kt(kt, "kalkar", 200),
                              "hafif": _kt(kt, "hafifler", 230) - 3, "denge": _kt(kt, "azalır", 270) + 12},
    "rinis": lambda p, kt, n: {"inemez": 4, "duz": _kt(kt, "dümdüz", 120) - 3, "yana": _kt(kt, "yana", 150) - 3, "yavas": _kt(kt, "yavaş", 180) - 3},
})
dv.JS_EK += r"""
Object.assign(SAHNE,{
 rdayi(el,t){ clouds(el,t); sallan(el,t); balon(el,t); poplar(el,t); },
 rsoru(el,t){ clouds(el,t); poplar(el,t); },
 rbes(el,t){ clouds(el,t); poplar(el,t); },
 ritis(el,t){ bslk(el,t); poplar(el,t); const A=JSON.parse(el.dataset.a||'{}'), S=A.savur??130, E=A.enerji??200;
   const q=Math.min(1,Math.max(0,(t-S)/24)); const a = 34*q*(2-q) + (q>=1? Math.sin(t*0.3)*1.5:0);
   const k=$('.ustrk',el); if(k) k.setAttribute('transform',`rotate(${(-a).toFixed(1)})`);
   const e=$('.enerji',el); e.setAttribute('opacity', t>=E?1:0); const w=Math.min(1,Math.max(0,(t-E)/20));
   $('.enrm',el).setAttribute('width',(630*w).toFixed(0)); },
 rvites(el,t){ bslk(el,t); poplar(el,t); const A=JSON.parse(el.dataset.a||'{}'), K=A.kucuk??120;
   const tp=$('.topuz',el); const q=Math.min(1,Math.max(0,(t-K)/14));
   tp.setAttribute('transform',`translate(${(-120*Math.min(1,q*2)).toFixed(0)} ${(-140*Math.max(0,q*2-1)).toFixed(0)})`);
   $('text',tp).textContent = q>=1 ? '1' : 'N';
   $('.nx',el).setAttribute('opacity', t>=(A.bos??30) && t<K ? 1 : 0); },
 rpedal(el,t){ bslk(el,t); poplar(el,t); const A=JSON.parse(el.dataset.a||'{}'), Y=A.ayrik??90, D=A.dene??170;
   const kl=$('.kilit',el); const ayr = t>=Y && t<D; kl.setAttribute('transform', ayr ? 'translate(-70 -90) rotate(-70 0 0)' : '');
   const q = ayr ? Math.min(1,(t-Y)/20) : 0; const k=$('.pdtrk',el); if(k) k.setAttribute('transform',`rotate(${(-30*q).toFixed(1)})`); },
 ryuk(el,t){ bslk(el,t); poplar(el,t); const A=JSON.parse(el.dataset.a||'{}'), K=A.kalk??200;
   const q=Math.min(1,Math.max(0,(t-K)/16)); const r=$('.ykrm',el); if(r) r.setAttribute('transform',`rotate(${(-8*q).toFixed(2)} -430 -95)`); },
 rinis(el,t){ bslk(el,t); poplar(el,t); },
});
"""
