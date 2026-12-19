"""Hasan Dayı'nın Hafta Sonu — Dayı akıllı telefonla ÇKS'ye bakıyor (27.12.2026; kullanıcı isteği 19.12: numarasız, esprili, ~1 dk).
  tlters    avlu; büyük ekran penceresinde TERS telefon: kamerada Dayı'nın kulağı. ters_ok → "🔄 TERS!"; kulak → "👂 hep kulak!"
  tlkomut   Dayı telefona bağırır "Traktörü çalıştır!"; traktör sessiz 💤
  tlkuyruk  müdürlük önünde kuyruk ⏳ vs telefon 📱; hap p["hap"]
  tledevlet ARAZİNDE DEĞİŞİKLİK YOKSA: telefon şeması (ara "Çiftçi Kayıt Sistemi Kayıt Yenileme Başvurusu" → parseller → ürün → onayla)
  tlmud     İLK KAYIT / ARAZİ DEĞİŞTİ → il/ilçe tarım müdürlüğü + takvim 31 ARALIK SON GÜN
  tltepki   Dayı telefonu düz tutar, "4 GÜN KALDI"
Kaynaklar (19.12.2026): 2027 ÇKS kayıt yenileme 1 Eylül–31 Aralık 2026 mesai bitimi; e-Devlet'te "Çiftçi Kayıt Sistemi Kayıt Yenileme
Başvurusu" → parseller kontrol, ürün beyanı onay; ilk kayıt ya da arazi bilgisi değişikliği → il/ilçe müdürlüğü (gazetebirlik, cnbce).
Titreme/nefes YOK; kıyafet palto/mont. Ürün reklamı yok, sonda imza. Kapak: kapak_telefon (petrol mavisi zemin, TERS telefonlu BÜYÜK Dayı).
"""
import dayi_video as dv
import arka
import cizim
from toprak_sahneler import pop, hap, zemin_krem, _kt
from cks_sahneler import takvim, telefon_cerceve, ekran, bina

U = "<!--UST-->"
YESIL, KIRMIZI, KOYU, ALTIN, MAVI = "#2F5737", "#c62828", "#14281A", "#E2B654", "#1565c0"
DAYI, USTA = "kasketli_palto", "genc_mont"


def kulak(cx, cy, s=1.0):
    return (f'<g transform="translate({cx} {cy}) scale({s})">'
            '<path d="M-60 -120 C40 -170 120 -60 80 30 C60 80 30 90 30 130 C30 170 -20 180 -40 140" fill="#f0b98d" stroke="#c98d5f" stroke-width="8"/>'
            '<path d="M-30 -80 C30 -110 80 -40 50 20 C35 50 10 50 10 80" fill="none" stroke="#c98d5f" stroke-width="10" stroke-linecap="round"/>'
            '<path d="M-10 -30 C20 -40 30 0 10 20" fill="none" stroke="#b07548" stroke-width="9" stroke-linecap="round"/></g>')


def tel(cx, cy, s=1.0, ters=False, ekran_icerik="", cls="tltel"):
    """Telefon; (cx,cy) merkez, yerel 300x600. ters=True → 180° (çentik altta)."""
    rot = ' rotate(180)' if ters else ''
    return (f'<g class="{cls}" data-x="{cx}" data-y="{cy}" transform="translate({cx} {cy}) scale({s}){rot}">'
            '<rect x="-150" y="-300" width="300" height="600" rx="44" fill="#1c1c1c" filter="url(#golge)"/>'
            '<clipPath id="tlek' + cls + '"><rect x="-134" y="-270" width="268" height="540" rx="26"/></clipPath>'
            f'<g clip-path="url(#tlek{cls})"><rect x="-134" y="-270" width="268" height="540" fill="#fff"/>{ekran_icerik}</g>'
            '<rect x="-36" y="-288" width="72" height="12" rx="6" fill="#444"/></g>')


def kamera_ekrani():
    """Ön kamerada Dayı'nın kulağı + kasket kenarı + çekim düğmesi."""
    return ('<rect x="-134" y="-270" width="268" height="540" fill="#bcd9ee"/>'
            '<path d="M-134 -270 H134 V-150 Q20 -110 -134 -160 Z" fill="#6d6d6d"/>'
            '<path d="M-134 -150 Q20 -110 134 -150" stroke="#555" stroke-width="12" fill="none"/>'
            '<rect x="-134" y="-120" width="268" height="390" fill="#f3c9a3"/>'
            + kulak(10, 40, 1.05)
            + '<path d="M-134 150 C-60 120 40 170 134 140 V270 H-134 Z" fill="#cfd8dc" opacity=".6"/>'
            '<circle cx="0" cy="225" r="32" fill="#fff" stroke="#bbb" stroke-width="6"/><circle cx="0" cy="225" r="22" fill="#fff" stroke="#888" stroke-width="3"/>'
            '<rect x="-110" y="-250" width="70" height="26" rx="13" fill="#000" opacity=".35"/><text x="-75" y="-231" text-anchor="middle" font-size="18" font-weight="800" fill="#fff">📷 ÖN</text>')


def edevlet_ekrani():
    return ('<rect x="-134" y="-270" width="268" height="90" fill="#c62828"/>'
            '<text x="0" y="-212" text-anchor="middle" font-size="34" font-weight="900" fill="#fff">e-Devlet</text>'
            '<rect x="-110" y="-150" width="220" height="50" rx="25" fill="#f1f3f4" stroke="#bdbdbd" stroke-width="3"/>'
            '<text x="-88" y="-116" font-size="24" fill="#757575">🔎 Ara…</text>'
            + "".join(f'<rect x="-110" y="{-70 + k*70}" width="220" height="50" rx="12" fill="#f5f5f5"/>' for k in range(5)))


def insan(x, y, s=1.0, renk="#607d8b"):
    return (f'<g transform="translate({x} {y}) scale({s})"><circle cx="0" cy="-150" r="34" fill="#f0c9a3"/>'
            f'<path d="M-34 -160 Q0 -200 34 -160 Z" fill="#5d4037"/>'
            f'<path d="M-48 0 V-80 Q-48 -110 -20 -112 H20 Q48 -110 48 -80 V0 Z" fill="{renk}"/></g>')


def s_tlters(p):
    A = p.get("_a", {})
    g = arka.manzara()
    g += dv.kisi(260, 1960, 1.0, DAYI, "isaret", p.get("ifade_d", "mutlu"), "kisi-dayi")
    g += dv.kisi(880, 1990, .9, USTA, p.get("poz_u", "bel"), "mutlu", "kisi-usta")
    g += U + '<circle cx="540" cy="660" r="380" fill="#fff" opacity=".92" filter="url(#golge)"/><circle cx="540" cy="660" r="380" fill="none" stroke="#14281A" stroke-width="8"/>'
    g += tel(540, 660, .95, True, kamera_ekrani(), "tltel1")
    g += hap(540, 240, "📱 Dayı'nın akıllı telefonu", KOYU, "#FFD54F", 40)
    if p.get("ters_ok"):
        g += pop('<path d="M820 470 A190 190 0 1 1 760 330" stroke="#c62828" stroke-width="22" fill="none" stroke-linecap="round"/>'
                 '<path d="M730 300 L800 312 L762 372 Z" fill="#c62828"/>' + hap(800, 1000, "🔄 TERS!", KIRMIZI, "#fff", 56), A.get("ters", 6), 800, 800)
    if p.get("kulak"):
        g += pop(hap(300, 1000, "👂 Hep kulak!", "#bf5a12", "#fff", 50), A.get("kulak", 6), 300, 1000)
    return g, (540, 960, 1.0, 1.0)


def s_tlkomut(p):
    A = p.get("_a", {})
    g = arka.manzara()
    g += f'<g class="tltrk" transform="translate(560 1250) scale(.6)">{cizim.traktor("normal")}</g>'
    g += f'<g transform="translate(880 830)"><text class="tlzz" x="0" y="0" font-size="90">💤</text></g>'
    g += dv.kisi(250, 2000, 1.2, DAYI, "salla", "mutlu", "kisi-dayi")
    g += tel(250 + 250 * 1.2, 2000 - 872 * 1.2 - 30, .5, False, '<rect x="-134" y="-270" width="268" height="540" fill="#ede7f6"/>'
             '<circle cx="0" cy="-40" r="70" fill="#7e57c2"/><text x="0" y="-12" text-anchor="middle" font-size="80">🎤</text>'
             '<text x="0" y="110" text-anchor="middle" font-size="34" font-weight="800" fill="#4527a0">Dinliyorum…</text>', "tltel2")
    g += U + pop('<g><path d="M90 240 H990 Q1020 240 1020 270 V440 Q1020 470 990 470 H560 L470 560 L480 470 H90 Q60 470 60 440 V270 Q60 240 90 240 Z" fill="#fff" stroke="#14281A" stroke-width="7" filter="url(#golge)"/>'
                 '<text x="540" y="335" text-anchor="middle" font-size="60" font-weight="900" fill="#14281A">🎤 TELEFON!</text>'
                 '<text x="540" y="420" text-anchor="middle" font-size="60" font-weight="900" fill="#c62828">TRAKTÖRÜ ÇALIŞTIR!</text></g>', A.get("komut", 6), 540, 400)
    g += pop(hap(760, 690, "…cevap yok 🤷", "#455a64", "#fff", 46), A.get("yok", 9999), 760, 690)
    return g, (540, 960, 1.0, 1.0)


def s_tlkuyruk(p):
    A = p.get("_a", {})
    g = arka.manzara()
    g += bina(330, 1180, .62, "İLÇE TARIM", "MÜDÜRLÜĞÜ")
    for k in range(6):
        g += insan(250 + k * 62, 1230, .62, ["#607d8b", "#8d6e63", "#5c6bc0", "#7cb342", "#8e24aa", "#ef6c00"][k])
    g += pop('<g class="tlsaat"><circle cx="470" cy="730" r="64" fill="#fff" stroke="#14281A" stroke-width="6"/><path d="M470 730 V690 M470 730 L500 745" stroke="#14281A" stroke-width="8" stroke-linecap="round"/></g>'
             + hap(330, 640, "⏳ Sıra bekle…", "#455a64", "#fff", 40), A.get("kuyruk", 6), 330, 700)
    g += tel(800, 700, .55, False, edevlet_ekrani(), "tltel3")
    g += pop(hap(800, 945, "📱 Evden yenile", YESIL, "#fff", 40), A.get("evden", 9999), 800, 945)
    g += dv.kisi(150, 1990, .88, DAYI, "bel", p.get("ifade_d", "mutlu"), "kisi-dayi")
    g += dv.kisi(930, 2000, .9, USTA, "isaret", "mutlu", "kisi-usta")
    g += U + pop(hap(540, 260, p.get("hap", "📋 ÇKS kaydını yeniledin mi?"), KIRMIZI, "#fff", 46), A.get("hap", 6), 540, 260)
    return g, (540, 960, 1.0, 1.0)


def s_tledevlet(p):
    A = p.get("_a", {})
    g = zemin_krem() + telefon_cerceve()
    g += ekran('<rect x="150" y="610" width="360" height="70" rx="35" fill="#f1f3f4" stroke="#bdbdbd" stroke-width="3"/>'
               '<text x="190" y="656" font-size="30" fill="#9e9e9e">🔎 Ara…</text>'
               + "".join(f'<rect x="150" y="{720 + k*90}" width="360" height="64" rx="14" fill="#f5f5f5"/>' for k in range(5)))
    g += pop(ekran('<rect x="150" y="610" width="360" height="70" rx="35" fill="#fff" stroke="#c62828" stroke-width="4"/>'
                   '<text x="172" y="655" font-size="26" font-weight="900" fill="#14281A">🔎 Çiftçi Kayıt Sis…<tspan fill="#c62828">|</tspan></text>'
                   '<rect x="150" y="712" width="360" height="190" rx="16" fill="#e8f5e9" stroke="#2F5737" stroke-width="4"/>'
                   '<text x="170" y="760" font-size="28" font-weight="900" fill="#14281A">Çiftçi Kayıt Sistemi</text>'
                   '<text x="170" y="800" font-size="28" font-weight="900" fill="#14281A">Kayıt Yenileme</text>'
                   '<text x="170" y="840" font-size="28" font-weight="900" fill="#14281A">Başvurusu</text>'
                   '<text x="470" y="880" text-anchor="middle" font-size="36">👆</text>'
                   + "".join(f'<rect x="150" y="{930 + k*90}" width="360" height="64" rx="14" fill="#f5f5f5"/>' for k in range(3))), A.get("ara", 9999), 330, 840)
    satir = lambda y, t: (f'<rect x="150" y="{y}" width="360" height="84" rx="14" fill="#f5f5f5" stroke="#cfd8dc" stroke-width="3"/>'
                          f'<text x="172" y="{y+54}" font-size="30" font-weight="800" fill="#14281A">{t}</text>'
                          f'<circle cx="470" cy="{y+42}" r="24" fill="#2F5737"/><path d="M458 {y+42} l9 10 l17 -19" stroke="#fff" stroke-width="6" fill="none"/>')
    g += pop(ekran('<text x="330" y="650" text-anchor="middle" font-size="34" font-weight="900" fill="#14281A">Parsellerim</text>'
                   + satir(690, "🗺️ Parsel 1") + satir(800, "🗺️ Parsel 2") + satir(910, "🗺️ Parsel 3"), "ÇKS"), A.get("parsel", 9999), 330, 840)
    g += pop('<g><rect x="150" y="1010" width="360" height="90" rx="16" fill="#fff8e1" stroke="#E2B654" stroke-width="5"/>'
             '<text x="172" y="1068" font-size="32" font-weight="900" fill="#14281A">🌾 Ürün: Buğday ▾</text></g>', A.get("urun", 9999), 330, 1055)
    g += pop('<g><rect x="170" y="1120" width="320" height="76" rx="38" fill="#2F5737" filter="url(#golge)"/>'
             '<text x="330" y="1171" text-anchor="middle" font-size="38" font-weight="900" fill="#fff">✓ ONAYLA</text></g>', A.get("onay", 9999), 330, 1158)
    adim = [("✅ Arazinde değişiklik yok", "yok", YESIL), ("🔎 Aramaya yaz", "ara", KOYU), ("🗺️ Parsellerini kontrol et", "parsel", KOYU),
            ("🌾 Ürününü onayla", "urun", KOYU), ("🎉 Bitti!", "bitti", YESIL)]
    for i, (t, k, r) in enumerate(adim):
        g += pop(hap(810, 500 + i * 130, t, r, "#fff", 28, 440), A.get(k, 9999), 810, 500 + i * 130)
    g += U + dv.baslik("📱 e-DEVLET'TEN YENİLE", YESIL)
    return g, (540, 860, 1.0, 1.02)


def s_tlmud(p):
    A = p.get("_a", {})
    g = zemin_krem()
    g += bina(790, 820, .82, "İL / İLÇE TARIM", "MÜDÜRLÜĞÜ")
    g += pop(hap(290, 460, "🆕 İlk kez kayıt", "#3e2723", "#fff", 34, 450), A.get("ilk", 9999), 290, 460)
    g += pop(hap(290, 580, "🔄 Arazinde değişiklik", "#3e2723", "#fff", 34, 450), A.get("degis", 9999), 290, 580)
    g += pop('<g><path d="M330 660 Q470 760 590 700" stroke="#2F5737" stroke-width="14" fill="none" stroke-dasharray="22 14" stroke-linecap="round"/>'
             '<path d="M612 690 L572 680 L586 722 Z" fill="#2F5737"/></g>' + hap(300, 760, "🏢 Müdürlüğe git", YESIL, "#fff", 38, 450), A.get("mud", 9999), 400, 720)
    g += pop(f'<g transform="translate(330 1040) rotate(-5) scale(.62)">{takvim()}</g>', A.get("son", 9999), 330, 1040)
    g += pop(hap(760, 1060, "⏰ SON GÜN 31 ARALIK", KIRMIZI, "#fff", 40, 520), A.get("son", 9999) + 6, 760, 1060)
    g += U + dv.baslik("İLK KAYIT YA DA DEĞİŞİKLİK", "#3e2723")
    return g, (540, 860, 1.0, 1.02)


def s_tltepki(p):
    A = p.get("_a", {})
    g = arka.manzara()
    g += f'<g transform="translate(800 700) rotate(6) scale(.75)">{takvim("31", daire=True)}</g>'
    g += dv.kisi(330, 1980, 1.25, DAYI, "salla", "endise", "kisi-dayi")
    g += tel(330 + 250 * 1.25, 1980 - 872 * 1.25 - 20, .42, False, edevlet_ekrani(), "tltel4")
    g += U + pop(hap(540, 260, "⏳ 4 GÜN KALDI!", KIRMIZI, "#fff", 66), A.get("gun", 6), 540, 260)
    return g, (540, 960, 1.0, 1.0)


def kapak_telefon(p):
    g = ('<defs><linearGradient id="kt_z" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#062e33"/><stop offset="1" stop-color="#0f6b73"/></linearGradient></defs>'
         '<rect width="1080" height="1920" fill="url(#kt_z)"/>'
         + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".05"/>' for x, y, r in [(170, 820, 170), (950, 700, 120), (880, 1650, 260)]))
    g += f'<g transform="translate(330 1000) rotate(-8)">' + '<circle r="300" fill="#fff" opacity=".1"/>' + tel(0, 0, 1.0, True, kamera_ekrani(), "tlk") + '</g>'
    g += hap(560, 760, "?", KIRMIZI, "#fff", 90, 120)
    g += dv.kisi(810, 2000, 1.0, DAYI, "bel", "endise", "kisi-dayi")
    return g


dv.KAPAK_GORSEL["telefon"] = kapak_telefon
dv.SAHNELER.update({"tlters": s_tlters, "tlkomut": s_tlkomut, "tlkuyruk": s_tlkuyruk, "tledevlet": s_tledevlet, "tlmud": s_tlmud, "tltepki": s_tltepki})


def _k(kt, kok, d):
    return _kt(kt, kok, d) - 3


dv.ANIM_EK.update({
    "tlters": lambda p, kt, n: {"ters": _k(kt, "ters", 10), "kulak": _k(kt, "kulak", 30)},
    "tlkomut": lambda p, kt, n: {"komut": _k(kt, "traktörü", 8), "yok": _k(kt, "bak", 60)},
    "tlkuyruk": lambda p, kt, n: {"kuyruk": _k(kt, "müdürlük", 6), "evden": _k(kt, "kurtarır", 40), "hap": _k(kt, "çks", 6) if p.get("konusan") == "usta" else 6},
    "tledevlet": lambda p, kt, n: {"yok": _k(kt, "arazinde", 4), "ara": _k(kt, "aramaya", 40), "parsel": _k(kt, "parsellerini", 120),
                                   "urun": _k(kt, "ürününü", 160), "onay": _k(kt, "onayla", 180), "bitti": _k(kt, "bitti", 200)},
    "tlmud": lambda p, kt, n: {"ilk": _k(kt, "ilk", 4), "degis": _k(kt, "arazinde", 30), "mud": _k(kt, "müdürlüğüne", 60), "son": _k(kt, "son", 100)},
    "tltepki": lambda p, kt, n: {"gun": 4},
})
dv.JS_EK += r"""
function tlHep(el,t){
  $$('.tlzz',el).forEach(z=>{ const q=(t%40)/40; z.setAttribute('transform','translate('+(q*20).toFixed(1)+' '+(-q*40).toFixed(1)+')'); z.setAttribute('opacity',Math.sin(q*Math.PI).toFixed(2)); });
  $$('.tltel1',el).forEach(g=>{ const r=180+Math.sin(t/8)*4; g.setAttribute('transform','translate(540 660) scale(.95) rotate('+r.toFixed(2)+')'); });
  sallan(el,t); poplar(el,t);
}
Object.assign(SAHNE,{ tlters:tlHep, tlkomut:tlHep, tlkuyruk:tlHep, tledevlet:tlHep, tlmud:tlHep, tltepki:tlHep });
"""
