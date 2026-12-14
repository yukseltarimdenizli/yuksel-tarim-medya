#!/usr/bin/env python3
"""Yüksel Tarım paylaşım üretim hattı.

Adımlar (CLAUDE.md'deki çalışma talimatı bunları sırayla kullanır):

  python3 uret.py taslak <kayit.json> <is_klasoru>
      Plan kaydını okur; her ürünün sayfasından ad, fiyat ve fotoğrafları çeker,
      fotoğraf seçer, <is_klasoru>/config.json ve urunler.json yazar,
      her ürün için fotoğraf kontrol sayfası (kontrol_<n>.png) üretir.

  python3 uret.py uret <is_klasoru> [--muzik dosya.mp4 --muzik-bas <sn>] [--son a,b]
  python3 uret.py muzik_sec <kayit.json> [--son a,b]   -> hangi müzik (dini mesajda müzik yok)
  python3 uret.py blog_listesi <cikti.json>              -> sitedeki Yararlı Bilgiler yazıları (Usta ipucu rehber videoları için)
  python3 uret.py referans_listesi <cikti.json>          -> sitedeki tüm referanslar (Teslimat / müşteri videoları için)
  python3 uret.py referans_sec <kayit.json> <referanslar.json> [--kullanilan s1,s2] [--son-urun a,b] [--son-il a,b]
      config.json'a göre videoyu (format Video) ya da görseli (format Görsel) üretir.
      Çıktının yolunu yazdırır.

  python3 uret.py yukle <dosya> <hedef_ad>
      Dosyayı depoya (videolar/ ya da gorseller/) koyup gönderir, herkese açık linki yazdırır.

  python3 uret.py urun_listesi <cikti.json>
      Sitenin Ürünler sayfasındaki tüm ürünleri (ad + adres) çıkarır.
"""
import datetime
import json, re, sys, html, pathlib, subprocess, urllib.request, io, shutil

REPO = pathlib.Path(__file__).resolve().parent
MOTOR = REPO / "motor"
SITE = "https://www.yukseltarimdenizli.com.tr"
RAW = "https://raw.githubusercontent.com/yukseltarimdenizli/yuksel-tarim-medya/main/"
MUZIK_BASLANGIC = 17.48  # acoustic_folk.mp3: tüm enstrümanların girdiği vuruş

MARKALAR = ["LS Tractor", "Fortis", "Alpler", "Alper", "Aydın", "İzelmak", "Paksan", "Fimaks", "Fimax", "Hisarlar",
            "Metkarsan", "Elibol", "Ser-Sed", "Ser-sed", "Sersed", "Öncel", "Kayhan Ertuğrul", "Özdöken", "Azim"]
KATEGORILER = [("traktör", "TRAKTÖR"), ("tractor", "TRAKTÖR"), ("pulluk", "PULLUK"), ("yem karma", "YEM KARMA"),
               ("römork", "RÖMORK"), ("rotovatör", "ROTOVATÖR"), ("rotavatör", "ROTAVATÖR"), ("çizel", "ÇİZEL"),
               ("goble", "GOBLE"), ("diskaro", "DİSKARO"), ("mibzer", "MİBZER"), ("balya", "BALYA"), ("silaj", "SİLAJ"),
               ("tırmık", "TIRMIK"), ("çapa", "ÇAPA"), ("tanker", "TANKER"), ("gübre", "GÜBRE DAĞITMA"), ("parçalama", "PARÇALAMA")]
KICKER = {"Kampanya": "KAMPANYA", "Ürün tanıtımı": "YÜKSEL TARIM'DA", "Firma tanıtımı": "YÜKSEL TARIM · DENİZLİ",
          "Usta ipucu": "USTA İPUCU", "Teslimat / müşteri": "TESLİMAT", "Özel gün": "YÜKSEL TARIM"}
VURGU = {"kampanya", "dev", "indirim", "fırsat", "yeni", "güç", "güçlü", "özel"}


def get(url, binary=False):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (YukselTarim medya botu)"})
    with urllib.request.urlopen(req, timeout=60) as r:
        data = r.read()
    return data if binary else data.decode("utf-8", "replace")


# ---------------------------------------------------------------- ürün bilgisi
def urun_bilgisi(url):
    page = get(url)
    m = re.search(r'<meta property="og:title" content="([^"]+)"', page) or re.search(r"<h1[^>]*>(.*?)</h1>", page, re.S)
    ad = html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip() if m else url.rsplit("/", 1)[-1]
    ad = re.sub(r"\s*[-|–]\s*Yüksel Tarım.*$", "", ad, flags=re.I).strip()
    fiyat = None
    m = re.search(r'"price"\s*:\s*"?([0-9]+(?:\.[0-9]+)?)', page)
    if m:
        fiyat = int(float(m.group(1)))
    # galeri sırasıyla, ilk görüldüğü yere göre
    yollar = []
    for mm in re.finditer(r"(?:%2F|/)api(?:%2F|/)uploads(?:%2F|/)products(?:%2F|/)(\d+)(?:%2F|/)(\d+)\.webp", page):
        y = f"/api/uploads/products/{mm.group(1)}/{mm.group(2)}.webp"
        if y not in yollar:
            yollar.append(y)
    ikinci_el = bool(re.search(r'itemCondition"\s*:\s*"[^"]*Used', page)) or "İkinci El" in page[:60000]
    return {"url": url, "ad": ad, "fiyat": fiyat, "ikinci_el": ikinci_el, "fotograflar": [SITE + y for y in yollar]}


def foto_puani(w, h, sira):
    r = w / h
    if r > 2.0 or r < 0.55 or (w == h and w <= 900):  # afiş/banner/tanıtım kartı
        return -99
    p = 3 if 1.2 <= r <= 1.85 else (1 if r > 1 else 0)
    return p - sira * 0.15  # galerideki ilk fotoğraflar genelde ana fotoğraf


def beyaz_kirp(im):
    """Fotoğrafın kenarındaki düz beyaz şeritleri (dolgu) kırp."""
    import numpy as np
    a = np.asarray(im).min(axis=2)
    cols = np.where((a < 238).mean(axis=0) > 0.02)[0]; rows = np.where((a < 238).mean(axis=1) > 0.02)[0]
    if len(cols) < 50 or len(rows) < 50:
        return im
    box = (int(cols[0]), int(rows[0]), int(cols[-1]) + 1, int(rows[-1]) + 1)
    return im.crop(box) if (box[2] - box[0]) * (box[3] - box[1]) < 0.97 * im.width * im.height else im


def foto_indir(info, klasor, n, en_fazla=10):
    from PIL import Image, ImageFilter, ImageDraw
    adaylar = []
    for i, u in enumerate(info["fotograflar"][:en_fazla]):
        try:
            im = beyaz_kirp(Image.open(io.BytesIO(get(u, binary=True))).convert("RGB"))
        except Exception:
            continue
        adaylar.append({"sira": i, "url": u, "w": im.width, "h": im.height, "puan": foto_puani(im.width, im.height, i), "im": im})
    if not adaylar:
        return None, []
    # kontrol sayfası: CLAUDE.md'ye göre çalışan oturum bakıp gerekirse seçimi değiştirir
    tw, th, cols = 300, 230, 5
    rows = (len(adaylar) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * tw, rows * th), "white"); d = ImageDraw.Draw(sheet)
    for k, a in enumerate(adaylar):
        t = a["im"].copy(); t.thumbnail((tw - 6, th - 30)); x, y = (k % cols) * tw, (k // cols) * th
        sheet.paste(t, (x + 3, y + 3)); d.text((x + 6, y + th - 22), f"#{a['sira']}  {a['w']}x{a['h']}  puan {a['puan']:.1f}", fill="black")
    sheet.save(klasor / f"kontrol_{n}.png")
    for a in adaylar:  # hepsini kaydet ki seçim değiştirilebilsin
        im = a["im"].resize((a["w"] * 2, a["h"] * 2), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 80, 2))
        im.save(klasor / f"urun{n}_foto{a['sira']}.jpg", quality=93)
    (klasor / f"urun{n}_adaylar.json").write_text(json.dumps([{k: a[k] for k in ("sira", "w", "h", "puan")} for a in adaylar]))
    en_iyi = max(adaylar, key=lambda a: a["puan"])
    return str(klasor / f"urun{n}_foto{en_iyi['sira']}.jpg"), [a["sira"] for a in adaylar]


def baslik_kisa(ad, kicker=""):
    """Ürün sahnesi başlığı: tek satıra sığsın. "4 Lü 14 Numara Dönerli Pulluk" -> "4'lü 14 No [Dönerli]" (tür adı etikette zaten var)."""
    t = re.sub(r"\b(\d+)\s*(L[üiıu])\b", lambda m: f"{m.group(1)}'{m.group(2).lower()}", ad)
    t = re.sub(r"\bNumara\b", "No", t)
    w = t.split()
    ust = kicker.upper()
    while len(w) > 2 and w[-1].upper().replace("İ", "I") in ust.replace("İ", "I"):
        w = w[:-1]
    if len(w) > 1 and not any("[" in x for x in w):
        w[-1] = "[" + w[-1] + "]"
    return " ".join(w)


GALERI_STILLER = ["deste", "karusel", "polaroid"]


def galeri_sahnesi(b, n, klasor, kayit):
    """Kullanıcı kararı 01.11.2026: ürün sahnesi = tam ekran ürün fotoğrafı arka plan + önde ürünün diğer fotoğrafları döner.
    Arka plan: en iyi DİKEY fotoğraf (yoksa en iyisi); kartlar: puanı iyi olan diğer fotoğraflar (afiş/havadan çekim elenir)."""
    f = klasor / f"urun{n}_adaylar.json"
    if not f.exists():
        return None
    A = json.loads(f.read_text())
    dik = [a for a in A if a["h"] > a["w"] * 1.1 and a["puan"] > -1.5]
    bg = max(dik or A, key=lambda a: a["puan"])
    kart = sorted([a for a in A if a is not bg and a["puan"] > 0.5 and a["w"] >= a["h"]], key=lambda a: -a["puan"])[:5]
    if len(kart) < 2:
        return None
    yol = lambda a: str(klasor / f"urun{n}_foto{a['sira']}.jpg")
    stil = GALERI_STILLER[(sum(map(ord, (kayit.get("date") or "") + (kayit.get("time") or ""))) + n) % len(GALERI_STILLER)]
    ad = kisa_ad(b["plan_adi"])
    sc = {"type": "galeri", "stil": stil, "bg": yol(bg), "kartlar": [yol(a) for a in kart],
          "kicker": etiket_ust(b["plan_adi"]), "title": ad, "fs": 110 if len(ad) <= 12 else max(64, int(110 * 12 / len(ad))),
          "perks": odeme_secenekleri(b.get("ikinci_el")), "dur": 215}
    if stil == "karusel":
        sc.update(kart_w=860, kart_h=645, kart_y=935, yaricap=380)  # 03.12.2026: kartlar büyütüldü (kullanıcı: "küçük kalıyor")
    if stil == "polaroid":
        sc.update(kart_w=860, kart_h=620, kart_y=960, alt_y=1330, aralik=28)
    if b.get("fiyat"):
        sc["price"] = b["fiyat"]
        sc["price_label"] = "KAMPANYA FİYATI" if kayit.get("type") == "Kampanya" else "FİYAT"
    return sc


def odeme_secenekleri(ikinci_el):
    """Firma kuralı: sıfırda 5 yıl kredi + kredi kartı, 2. elde sadece kredi kartı; her üründe takas."""
    return (["Kredi kartına taksit"] if ikinci_el else ["5 yıl kredi", "Kredi kartına taksit"]) + ["Takas imkânı"]


def kisa_ad(ad):
    s = ad
    for b in MARKALAR:
        s = re.sub(re.escape(b), "", s, flags=re.I)
    s = re.sub(r"\b(Sıfır|Marka|Yapımı|Denizli|Yüksel Tarım'?[a-zıüşçöğ]*|Model)\b", "", s, flags=re.I)
    s = re.sub(r"\s+", " ", s).strip(" -–'")
    return s or ad


def etiketler(ad):
    pats = [r"\d+\s?'?(?:li|lı|lü|lu)\b", r"\d+\s?(?:No|Numara)\b", r"\d+(?:[.,]\d+)?\s?HP", r"\d+\s?(?:m3|m³)", r"4x4",
            r"\bDönerli\b", r"\bKabinli\b", r"\bKabinsiz\b", r"\bKantarlı\b", r"\bDikey\b", r"\bYatay\b", r"\bHidrolik\b", r"\bDamperli\b"]
    out = []
    for p in pats:
        m = re.search(p, ad, re.I)
        if m and m.group(0) not in out:
            out.append(m.group(0).replace("Numara", "No"))
    return out[:3]


def etiket_ust(ad):
    marka = next((b for b in MARKALAR if b.lower() in ad.lower()), "")
    kat = next((k for key, k in KATEGORILER if key in ad.lower()), "")
    return " · ".join(x for x in [marka.upper().replace("İ", "İ"), kat] if x) or "YÜKSEL TARIM"


def baslik_vurgula(t):
    out, done = [], False
    for w in t.split():
        if not done and w.lower().strip(".,!") in VURGU:
            out.append(f"[{w}]"); done = True
        else:
            out.append(w)
    return " ".join(out)


# ---------------------------------------------------------------- referanslar (Teslimat / müşteri)
SITE = "https://www.yukseltarimdenizli.com.tr"


def referans_oku(slug):
    h = get(f"{SITE}/referanslar/{slug}")
    t = re.sub(r"<script.*?</script>|<style.*?</style>", "", h, flags=re.S)
    txt = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t)))
    m = re.search(r"Deneyimi - Yüksel Tarım Referansları (.*?) Puan: ([\d.]+) / 5 (.*?) Konum: (.*?)(?: Satın Alınan Ürün: (.*?))? (\d\d\.\d\d\.\d{4})", txt)
    if not m:
        return None
    ad, puan, yorum, konum, urun, tarih = m.groups()
    foto = list(dict.fromkeys(re.findall(r"/api/uploads/references/[^\"\s&]+\.(?:webp|jpe?g|png)", h)))
    yt = list(dict.fromkeys(re.findall(r"youtube\.com/embed/([\w-]{11})", h)))
    return {"slug": slug, "ad": ad.strip(), "puan": float(puan), "yorum": yorum.strip(), "konum": konum.strip(),
            "urun": (urun or "").strip(), "tarih": tarih, "foto": foto, "yt": yt, "url": f"{SITE}/referanslar/{slug}"}


def referans_listesi(cikti):
    import concurrent.futures as cf
    slugs = sorted(set(re.findall(r'href="/referanslar/([^"?/#]+)"', get(f"{SITE}/referanslar"))))
    with cf.ThreadPoolExecutor(8) as ex:
        def guvenli(x):
            try:
                return referans_oku(x)
            except Exception as e:
                print("okunamadı:", x, e, file=sys.stderr)
        R = [r for r in ex.map(guvenli, slugs) if r and r["foto"]]
    pathlib.Path(cikti).write_text(json.dumps(R, ensure_ascii=False, indent=1))
    print(len(slugs), "referans bulundu,", len(R), "tanesi fotoğraflı ve okunabildi ->", cikti)


# ---------------------------------------------------------------- Yararlı Bilgiler (Usta ipucu rehber videoları)
# Kullanıcı onayı 30.10.2026: usta ipucu videoları sitedeki blog yazılarından yapılır; maddeler YALNIZCA yazıdan alınır.
REHBER_OTOMATIK_DISI = ("kredi", "hibe", "dijital", "asure")   # tarihli/finansal/dini yazılar "Otomatik"te seçilmez (elle seçilebilir)
REHBER_MEVSIM = {  # ay -> yazı slug'ında aranan kelimeler (öncelik)
    9: ["sonbahar", "tarla", "pulluk", "toprak"], 10: ["sonbahar", "tarla", "pulluk", "toprak", "traktor"],
    11: ["pulluk", "sonbahar", "tarla", "toprak", "traktor"], 12: ["toprak-analizi", "traktor"],
    1: ["toprak-analizi", "traktor"], 2: ["toprak-analizi", "traktor"], 3: ["nisan", "toprak", "traktor"],
    4: ["nisan", "toprak"], 5: ["toprak", "traktor"], 6: ["traktor"], 7: ["traktor"], 8: ["sonbahar", "tarla", "traktor"]}
REHBER_MAKINE = ["pulluk", "çizel", "rotovatör", "mibzer", "gübre", "traktör", "römork", "silaj", "yem karma", "tırmık", "kazayağı", "diskaro", "merdane"]


def blog_oku(slug):
    h = get(f"{SITE}/yararli-bilgiler/{slug}")
    t = re.sub(r"<script.*?</script>|<style.*?</style>", "", h, flags=re.S)
    def temiz(x):
        return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x))).strip()
    m = re.search(r"<h1[^>]*>(.*?)</h1>", t, re.S)
    baslik = temiz(m.group(1)) if m else slug
    ipucu = [temiz(x) for x in re.findall(r"check_circle</span>(.*?)</li>", t, re.S)]
    a = re.search(r"<article.*?</article>", t, re.S); b = a.group(0) if a else t
    b = b.split("Yazar")[0]
    bolum, cur = [], None
    for tag, icerik in re.findall(r"<(h2|h3|p|li)[^>]*>(.*?)</\1>", b, re.S):
        x = temiz(icerik)
        if not x: continue
        if tag in ("h2", "h3"):
            cur = {"baslik": x, "metin": []}; bolum.append(cur)
        elif cur is not None:
            cur["metin"].append(x)
    tarih = re.search(r"Yayın Tarihi\s*</[^>]+>\s*<[^>]+>\s*([^<]+)", h)
    foto = re.findall(r'/api/uploads/blog/[^"\s&]+\.(?:webp|jpe?g|png)', h)
    return {"slug": slug, "baslik": baslik, "tarih": tarih.group(1).strip() if tarih else "", "ipuclari": ipucu,
            "bolumler": [x for x in bolum if x["metin"]], "foto": (SITE + foto[0]) if foto else "",
            "url": f"{SITE}/yararli-bilgiler/{slug}", "kisa_url": f"www.yukseltarimdenizli.com.tr/yararli-bilgiler/{slug}"}


def blog_listesi(cikti):
    slugs = sorted(set(re.findall(r'href="/yararli-bilgiler/([^"?/#]+)"', get(f"{SITE}/yararli-bilgiler"))))
    R = []
    for x in slugs:
        try:
            r = blog_oku(x)
            if r["bolumler"]: R.append(r)
        except Exception as e:
            print("okunamadı:", x, e, file=sys.stderr)
    pathlib.Path(cikti).write_text(json.dumps(R, ensure_ascii=False, indent=1))
    print(len(slugs), "yazı bulundu,", len(R), "tanesi okunabildi ->", cikti)


def rehber_sec(kayit, rehberler, kullanilan=()):
    """Kayıtta `rehber` slug'ı varsa o; "Otomatik"/boşsa: kullanılmamış, mevsime uygun, tarihli/finansal olmayan yazı."""
    istenen = (kayit.get("rehber") or "").strip()
    if istenen and istenen != "Otomatik":
        return next((r for r in rehberler if r["slug"] == istenen), None) or blog_oku(istenen)
    uygun = [r for r in rehberler if not any(k in r["slug"] for k in REHBER_OTOMATIK_DISI)]
    aday = [r for r in uygun if r["slug"] not in kullanilan] or uygun or rehberler
    ay = int((kayit.get("date") or "2026-11-01")[5:7])
    kel = REHBER_MEVSIM.get(ay, [])
    def puan(r):
        return max([len(kel) - i for i, k in enumerate(kel) if k in r["slug"]] or [0])
    return max(aday, key=puan) if aday else None


def _rehber_taslak(kayit, klasor):
    R = json.loads(pathlib.Path(kayit["_rehberler"]).read_text()) if kayit.get("_rehberler") else []
    r = rehber_sec(kayit, R, kayit.get("_rehber_kullanilan", []))
    if not r:
        raise SystemExit("rehber yazısı bulunamadı")
    (klasor / "rehber.json").write_text(json.dumps(r, ensure_ascii=False, indent=1))
    # yazıda geçen makineler için sitedeki SIFIR ürünlerden fotoğraf (en fazla 3; fiyat/rozet gösterilmez)
    metin = (r["baslik"] + " " + " ".join(" ".join(b["metin"]) for b in r["bolumler"])).lower()
    gecen = sorted({m for m in REHBER_MAKINE if m in metin}, key=lambda m: metin.find(m))[:3]
    U = []
    up = pathlib.Path(kayit.get("_urunler") or "/tmp/is/urunler.json")
    if up.exists():
        d = json.loads(up.read_text()); U = d["items"] if isinstance(d, dict) else d
    sahneler, kapak_urun = [], []
    for n, m in enumerate(gecen):
        u = next((x for x in U if m in x["name"].lower() and not x.get("ikinci_el")), None)
        if not u: continue
        try:
            inf = urun_bilgisi(u.get("url") or f"{SITE}/urunler/{u['slug']}")
            foto, _ = foto_indir(inf, klasor, n)
        except Exception as e:
            print("foto alınamadı:", m, e, file=sys.stderr); continue
        if not foto: continue
        sahneler.append({"type": "photo", "wipe": True, "label": f"{len(sahneler)+1} · {_ust(m)}", "name": "YAZIDAN KISA İŞLEV",
                         "name_fs": 108, "image": foto, "frame_h": 620, "kb": [20, 0, 1.04, -30, -10, 1.18],
                         "desc": "YAZIDAN 1 CÜMLE", "chips": [], "perks_yok": True, "dur": 120, "_urun": u["name"]})
        kapak_urun.append({"ad": m.capitalize(), "foto": foto, "fiyat": None, "ikinci_el": False, "fiyat_etiket": ""})
    baslik = kayit.get("title") or r["baslik"].split("?")[0] + ("?" if "?" in r["baslik"] else "")
    cfg = {"format": "Video", "kayit_id": kayit.get("id"), "rehber_slug": r["slug"], "rehber_url": r["kisa_url"],
           "scenes": [{"type": "headline", "kicker": "USTA REHBERİ", "title": baslik_vurgula(baslik), "sub": "YAZIDAN KISA GİRİŞ"}]
           + sahneler +
           [{"type": "list", "kicker": "USTA İPUCU", "title": "YAZIDAN BAŞLIK", "items": [x[:60] for x in r["ipuclari"][:4]]},
            {"type": "outro", "cta": "Devamı sitemizde"}],
           "kapak": {"tur": "urun", "sablon": "5" if kapak_urun else "auto", "ust": "USTA REHBERİ", "baslik": baslik_vurgula(baslik),
                     "alt": "", "rozetler": False, "urunler": kapak_urun}}
    (klasor / "config.json").write_text(json.dumps(cfg, ensure_ascii=False, indent=1))
    print(json.dumps({"rehber": r["slug"], "baslik": r["baslik"], "makineler": gecen, "sahne": len(sahneler)}, ensure_ascii=False))
    return cfg


# Sitedeki bilinen yazım hataları (ürün adı başka türlü birebir korunur)
YAZIM_DUZELT = {"Taışma": "Taşıma", "Hububaz": "Hububat", "Sılaj": "Silaj"}


def urun_adi_duzelt(ad):
    for yanlis, dogru in YAZIM_DUZELT.items():
        ad = ad.replace(yanlis, dogru)
    return ad


def _urun_turu(ad):
    a = ad.lower()
    for k, v in [("yem karma", "yem karma"), ("römork", "römork"), ("dorse", "römork"), ("pulluk", "pulluk"), ("mibzer", "mibzer"),
                 ("traktör", "traktör"), ("silaj", "silaj"), ("sılaj", "silaj"), ("gübre", "gübre"), ("kepçe", "kepçe")]:
        if k in a:
            return v
    return "diğer"


def referans_sec(kayit, referanslar, kullanilan=(), son_urun=(), son_il=()):
    """Kayıtta `referans` (slug) varsa onu, yoksa: kullanılmamış, fotoğrafı bol, son paylaşımlardan farklı ürün/il olanı seçer."""
    R = {r["slug"]: r for r in referanslar}
    istenen = (kayit.get("referans") or "").strip()
    if istenen and istenen != "Otomatik":
        return R.get(istenen) or referans_oku(istenen)
    aday = [r for r in referanslar if r["slug"] not in kullanilan] or referanslar
    def puan(r):
        p = min(len(r["foto"]), 4) * 2 + (1 if r["yt"] else 0) + min(len(r["yorum"]), 400) / 200
        if _urun_turu(r["urun"]) in list(son_urun)[-2:]: p -= 5
        if r["konum"].split("/")[0].strip().lower() in [x.lower() for x in list(son_il)[-1:]]: p -= 2
        return p
    return max(aday, key=puan)


def _referans_taslak(kayit, klasor):
    import urllib.parse
    R = json.loads(pathlib.Path(kayit["_referanslar"]).read_text()) if kayit.get("_referanslar") else []
    r = referans_sec(kayit, R, kayit.get("_kullanilan", []), kayit.get("_son_urun", []), kayit.get("_son_il", []))
    r = dict(r, urun=urun_adi_duzelt(r.get("urun", "")))
    fotolar = []
    for i, u in enumerate(r["foto"][:5]):
        yol = klasor / f"ref_{i}.jpg"
        try:
            from PIL import Image
            Image.open(io.BytesIO(get(SITE + urllib.parse.quote(u), binary=True))).convert("RGB").save(yol, quality=95)
            fotolar.append(str(yol))
        except Exception as e:
            print("foto indirilemedi:", u, e, file=sys.stderr)
    from PIL import Image
    yatay = lambda y: (lambda im: im.width > im.height * 1.1)(Image.open(y))
    fotolar.sort(key=lambda y: not yatay(y))  # yatay fotoğraflar öne (dikey/siyah bantlı telefon fotoğrafları sona)
    cumle = [c.strip() for c in re.split(r"(?<=[.!?])\s+", r["yorum"]) if len(c.strip()) > 20]
    secili, L = [], 0
    for c in cumle:  # varsayılan: ilk cümleler, ~200 karakter. Çalışan oturum en güçlü 1-2 cümleyi AYNEN seçer.
        if L + len(c) > 210 and secili:
            break
        secili.append(c); L += len(c)
    # sitedeki ürün eşleşmesi (sıfır/2.el) — bulunamazsa 5 yıl kredi YAZILMAZ
    ikinci = None
    try:
        for it in json.loads(pathlib.Path("/tmp/is/urunler.json").read_text()):
            if it.get("name") and it["name"].lower()[:18] in r["urun"].lower():
                ikinci = it.get("ikinci_el"); break
    except Exception:
        pass
    perks = odeme_secenekleri(ikinci) if ikinci is not None else ["Kredi kartına taksit", "Takas imkânı"]
    il = re.split(r"\s+-\s+", r["konum"])[0].strip()  # "Denizli / Pamukkale - Goncalı Mahallesi" -> "Denizli / Pamukkale"
    f = fotolar + fotolar[:1] * 3
    scenes = [{"type": "intro", "dur": 70},
              {"type": "photo", "label": "MUTLU MÜŞTERİMİZ", "name": r["ad"], "name_fs": 110 if len(r["ad"]) <= 16 else max(64, int(110 * 16 / len(r["ad"]))),
               "image": f[1] if len(fotolar) > 1 else f[0], "frame_h": 560, "kb": [0, 0, 1.02, -20, 10, 1.12],
               "desc": r["urun"] or "Yüksel Tarım güvencesiyle.", "chips": [f'📍 {il.split("/")[0].strip()}', "★★★★★"],
               "perks_yok": True, "dur": 105},
              {"type": "quote", "image": f[0], "who": r["ad"], "where": il, "sentences": secili, "tum_cumleler": cumle}]
    if len(fotolar) > 2:
        scenes.append({"type": "photo", "label": "YÜKSEL TARIM · TESLİMAT", "name": "Teslim edildi", "name_fs": 110, "image": f[2], "frame_h": 560,
                       "kb": [0, 0, 1.04, 20, -10, 1.14], "perks": perks, "dur": 100})
    else:
        scenes[1]["perks"] = perks; scenes[1].pop("perks_yok", None)
    scenes.append({"type": "outro", "cta": "Siz de ailemize katılın"})
    kapak = {"tur": "referans", "sablon": "R", "foto": f[1] if len(fotolar) > 1 else f[0], "pos": "center",
             "ad": r["ad"], "konum": il, "urun": r["urun"], "ust": "MUTLU MÜŞTERİMİZ"}
    cfg = {"format": "Video", "kayit_id": kayit.get("id"), "referans": r, "scenes": scenes, "kapak": kapak}
    (klasor / "config.json").write_text(json.dumps(cfg, ensure_ascii=False, indent=1))
    print(json.dumps({"config": str(klasor / "config.json"), "referans": {k: r[k] for k in ("slug", "ad", "konum", "urun", "url", "yt")},
                      "fotolar": fotolar, "cumleler": cumle, "urun_turu": _urun_turu(r["urun"])}, ensure_ascii=False, indent=1))


# Dini paylaşımlar için varsayılan dualar (çalışan oturum her seferinde güne uygun, YENİ ve içten bir dua yazar; bunlar yedek)
DUALAR = [
    "Rabbim bu mübarek günün hürmetine dualarımızı kabul, emeğimizi [bereketli], sofralarımızı bol eylesin.",
    "Toprağa düşen her tohum gibi dualarımız da yeşersin; bu mübarek gün hanelerimize huzur, tarlalarımıza [bereket] getirsin.",
    "Alın terimizle ektiğimiz her tohuma bereket, sofralarımıza bolluk, gönüllerimize [huzur] nasip olsun.",
    "Rabbim bu günün hürmetine hastalarımıza şifa, çiftçimize bol hasat, ülkemize birlik ve [huzur] versin.",
]


# Kullanıcı isteği 04.12.2026: Cuma mesajlarında daha fazla çeşitlilik. Açılış sahnesi (büyük yazı + kısa alt satır) ve tebrik satırı haftadan haftaya döner.
# Çalışan oturum bunları yedek kabul eder; istersen güne uygun YENİ bir selam/alt satır yazabilir (ayet/hadis alıntısı YOK).
CUMA_SELAM = [
    ("Hayırlı [Cumalar]", "Cumanız mübarek, emeğiniz bereketli olsun."),
    ("Cumanız [mübarek] olsun", "Dualarınız kabul, sofralarınız bereketli olsun."),
    ("Hayırlı [Cumalar]", "Toprağınıza bereket, hanenize huzur dileriz."),
    ("Mübarek [Cuma]", "Bu güzel günde dualarınız kabul olsun."),
    ("Cumanız [hayırlı] olsun", "Alın terinize bereket, gönlünüze huzur dileriz."),
    ("Hayırlı [Cumalar]", "Bereketli bir hafta sonu ve huzurlu bir kış dileriz."),
    ("Cumanız [bereketli] olsun", "Ektiğiniz her tohum bol hasada dönsün."),
]
TEBRIK = {
    "CUMA": ["Yüksel Tarım ailesi olarak cumanızı tebrik ederiz.", "Yüksel Tarım ailesinden hayırlı cumalar.",
             "Hayırlı cumalar dileriz · Yüksel Tarım ailesi", "Cumanız mübarek olsun · Yüksel Tarım ailesi"],
    "KANDİL": ["Yüksel Tarım ailesi olarak kandilinizi tebrik ederiz."],
    "BAYRAM": ["Yüksel Tarım ailesi olarak bayramınızı tebrik ederiz."],
}


def cuma_mesaji(tarih, sira=None):
    """Kullanıcının verdiği 30 Cuma mesajından sıradakini döner (11.12.2026 = 1. mesaj, her Cuma bir sonraki; 30'dan sonra başa döner).
    Metin, kaynak ve dilek AYNEN kullanılır. Dilek 'Hayırlı Cumalar.' / 'Cumanız mübarek olsun.' ile bitiyorsa o kısım açılış başlığı olur."""
    p = pathlib.Path(__file__).parent / "cuma_mesajlari.json"
    if not p.exists():
        return None
    M = json.loads(p.read_text())["mesajlar"]
    if sira is None:
        try:
            sira = ((datetime.date.fromisoformat(tarih) - datetime.date(2026, 12, 11)).days // 7) % len(M)
        except Exception:
            sira = 0
    m = dict(M[sira % len(M)])
    d = m["dilek"]; baslik = "Hayırlı [Cumalar]"
    for son, bs in (("Hayırlı Cumalar.", "Hayırlı [Cumalar]"), ("Cumanız mübarek olsun.", "Cumanız [mübarek] olsun")):
        k = re.search(r"(?:(?<=\.)|(?<=\.\.\.)|,)\s*" + re.escape(son) + r"$", d)
        if k:
            d = d[:k.start()].rstrip(" ,"); d = d if d.endswith((".", "…")) else d + "."; baslik = bs; break
    m["acilis_baslik"], m["acilis_alt"] = baslik, d
    return m


def _hafta_no(tarih):
    try:
        return datetime.date.fromisoformat(tarih).isocalendar()[1]
    except Exception:
        return 0


def _ust(t):
    return re.sub(r"[\[\]]", "", t).replace("i", "İ").replace("ı", "I").upper()


def taslak(kayit_yolu, klasor):
    kayit = json.loads(pathlib.Path(kayit_yolu).read_text())
    klasor = pathlib.Path(klasor); klasor.mkdir(parents=True, exist_ok=True)
    if kayit.get("type") == "Teslimat / müşteri" and not kayit.get("products"):
        return _referans_taslak(kayit, klasor)
    if kayit.get("type") == "Usta ipucu" and not kayit.get("products") and kayit.get("_rehberler") and (kayit.get("rehber") or "Otomatik") != "Yok":
        return _rehber_taslak(kayit, klasor)
    urunler = kayit.get("products") or ([{"name": kayit["product"], "url": kayit.get("productUrl", "")}] if kayit.get("product") else [])
    bilgiler = []
    for n, u in enumerate(urunler):
        b = {"plan_adi": u["name"], "url": u.get("url", ""), "ad": u["name"], "fiyat": None, "foto": None, "adaylar": [], "hata": None}
        if u.get("url"):
            try:
                inf = urun_bilgisi(u["url"]); b.update(ad=inf["ad"], fiyat=inf["fiyat"], ikinci_el=inf["ikinci_el"])
                b["foto"], b["adaylar"] = foto_indir(inf, klasor, n)
            except Exception as e:
                b["hata"] = f"ürün sayfası okunamadı: {e}"
        else:
            b["hata"] = "sitede eşleşen ürün yok"
        bilgiler.append(b)
    (klasor / "urunler.json").write_text(json.dumps(bilgiler, ensure_ascii=False, indent=1))

    title = kayit.get("title") or (bilgiler[0]["plan_adi"] if bilgiler else "Yüksel Tarım")
    cfg = {"format": "Video", "kayit_id": kayit.get("id"), "scenes": []}  # kullanıcı tercihi: hep video
    tur = kayit.get("type")
    satirlar = [re.sub(r"^\s*(\d+[).]|[-•*])\s*", "", x).strip() for x in re.split(r"\n|(?<=\.)\s+(?=\d+\))", kayit.get("note", "")) if x.strip()]
    if cfg["format"] == "Video" and tur == "Özel gün" and dini_mi(kayit):
        # Dini günler. Kullanıcı kararı 04.12.2026: çizim cami/gece göğü açılışı ve ayrı kapak KALDIRILDI; video doğrudan GERÇEK cami
        # fotoğrafıyla açılır (ilk kare hazır = kapak), ikinci sahnede başka bir cami fotoğrafı üstünde dua, sonra kapanış.
        C = json.loads((pathlib.Path(__file__).parent / "camiler.json").read_text())["fotolar"]
        son = kayit.get("_cami_son", [])
        bos = [c for c in C if c["id"] not in son[-max(0, len(C) - 2):]] or C
        cami1 = bos[0] if bos else None
        cami2 = next((c for c in bos[1:] if c.get("ad") != cami1.get("ad")), None) if cami1 else None
        cami2 = cami2 or next((c for c in C if cami1 and c["id"] != cami1["id"]), None)
        kucuk = title.lower()
        kick = "KANDİL" if "kandil" in kucuk else ("BAYRAM" if "bayram" in kucuk else ("CUMA" if "cuma" in kucuk else ""))
        hn = _hafta_no(kayit.get("date", ""))
        dua = DUALAR[hn % len(DUALAR)]
        cm = cuma_mesaji(kayit.get("date", ""), kayit.get("_cuma_sira")) if kick == "CUMA" else None
        if cm and not satirlar:   # kullanıcı kararı 04.12.2026: Cuma'da kullanıcının verdiği ayet/hadis listesi sırayla kullanılır
            ac_baslik, ac_alt = cm["acilis_baslik"], cm["acilis_alt"]
        elif kick == "CUMA" and not satirlar:
            ac_baslik, ac_alt = CUMA_SELAM[hn % len(CUMA_SELAM)]
        else:
            ac_baslik = baslik_vurgula(title)
            ac_alt = satirlar[0] if satirlar else {"KANDİL": "Kandiliniz mübarek olsun.", "BAYRAM": "Bayramınız mübarek olsun."}.get(kick, "")
        teb = TEBRIK.get(kick) or ["Yüksel Tarım ailesi olarak tebrik ederiz."]
        def _cs(c):
            return {"stil": c["stil"], "pos": c["pos"], "foto": str(pathlib.Path(__file__).parent / c["dosya"]),
                    "cami_id": c["id"], "cami_kredi": c["kredi"], "cami_ad": c.get("etiket", c.get("ad", ""))}
        cfg["scenes"] = []
        if cami1:
            cfg["scenes"].append({"type": "fotomesaj", **_cs(cami1), "kicker": kick, "title": ac_baslik, "fs": 100,
                                  "sub": ac_alt, "anlik": True, "dur": 115})
        if cami2 and cm:
            uz = len(cm["metin"])
            cfg["scenes"].append({"type": "fotomesaj", **_cs(cami2), "kicker": "AYET-İ KERİME" if cm["tur"] == "ayet" else "HADİS-İ ŞERİF",
                                  "title": "x", "dua": "“" + cm["metin"] + "”", "dua_fs": 54 if uz <= 90 else (48 if uz <= 130 else (42 if uz <= 175 else 38)),
                                  "sub": "(" + cm["kaynak"] + ")", "dur": 130 + 4 * len(cm["metin"].split()) + 90})  # kelimeler tek tek akar + ~3 sn okuma
            cfg["cuma_mesaj"] = {k: cm[k] for k in ("no", "tur", "metin", "kaynak", "dilek")}
        elif cami2:
            cfg["scenes"].append({"type": "fotomesaj", **_cs(cami2), "kicker": _ust(title) if len(title) < 28 else kick, "title": "x",
                                  "dua": dua, "sub": teb[hn % len(teb)], "dur": 190})
        cfg["cami_idler"] = [c["id"] for c in (cami1, cami2) if c]
        cfg["cami_krediler"] = list(dict.fromkeys(c["kredi"] for c in (cami1, cami2) if c))
        cfg["scenes"].append({"type": "outro", "cta": ""})
    elif cfg["format"] == "Video" and tur == "Özel gün":
        cfg["scenes"] = [{"type": "intro", "overlap": 24},
                         {"type": "greeting", "kicker": "YÜKSEL TARIM", "title": baslik_vurgula(title), "sub": ""},
                         {"type": "outro", "cta": ""}]
    elif cfg["format"] == "Video" and tur == "Firma tanıtımı" and not bilgiler and (pathlib.Path(__file__).parent / "isletme/fotolar.json").exists():
        # Kullanıcı kararı 01.11.2026: firma tanıtımı = işyeri fotoğrafları tam ekran arka plan + önde dönen fotoğraflar (galeri).
        R = pathlib.Path(__file__).parent
        F = json.loads((R / "isletme/fotolar.json").read_text())["fotolar"]
        h = sum(map(ord, (kayit.get("date") or "") + (kayit.get("time") or "")))
        bgs = [f for f in F if f.get("bg")]; bg = bgs[h % len(bgs)]
        # Kartlar yatay (21.11.2026 fotoğrafları çoğunlukla panorama); önce 'oncelik' fotoğrafları, kendi içinde sırayla döner.
        def _don(L): return L[h % len(L):] + L[:h % len(L)] if L else L
        kart = _don([f for f in F if f is not bg and f.get("oncelik")]) + _don([f for f in F if f is not bg and not f.get("oncelik")])
        stil = GALERI_STILLER[h % len(GALERI_STILLER)]
        cfg["scenes"] = [{"type": "galeri", "stil": stil, "anlik": True, "bg": str(R / bg["dosya"]), "kicker": "TRAKTÖR GALERİCİLER SİTESİ",
                          "title": baslik_vurgula(kayit.get("title") or "Yüksel Tarım'a hoş geldiniz"), "fs": 92,
                          "kartlar": [[str(R / f["dosya"]), f.get("pos", "center")] for f in kart[:5]],
                          "kart_w": 760, "kart_h": 500, "kart_y": bg.get("kart_y", 1060), "alt_y": 1440, "chips": ["LS Tractor", "Alpler", "Fortis"], "dur": 230},
                         {"type": "list", "kicker": "YÜKSEL TARIM · DENİZLİ", "title": "Neden Yüksel Tarım?", "items": satirlar[:4] or
                          ["Traktörden pulluğa geniş ürün yelpazesi", "Sıfırda 5 yıl kredi, kartla taksit", "Her üründe takas imkânı", "Tüm Türkiye'ye gönderim"]},
                         {"type": "outro", "cta": "Sizi bekliyoruz"}]
    elif cfg["format"] == "Video" and tur in ("Usta ipucu", "Firma tanıtımı"):
        cfg["scenes"] = [{"type": "intro", "overlap": 24},
                         {"type": "list", "kicker": "USTA İPUCU" if tur == "Usta ipucu" else "YÜKSEL TARIM · DENİZLİ", "title": title, "items": satirlar[:4]}]
        for n, b in enumerate(bilgiler):
            if b["foto"]:
                ad = kisa_ad(b["plan_adi"])
                cfg["scenes"].append({"type": "photo", "wipe": True, "label": etiket_ust(b["plan_adi"]), "name": ad,
                                      "name_fs": 130 if len(ad) <= 12 else max(64, int(130 * 12 / len(ad))), "image": b["foto"],
                                      "frame_h": 620, "kb": [20, 0, 1.04, -30, -10, 1.18], "desc": "Yüksel Tarım güvencesiyle.",
                                      "chips": (["2. El"] if b.get("ikinci_el") else ["Sıfır"]) + etiketler(b["plan_adi"])[:2],
                                      "perks": odeme_secenekleri(b.get("ikinci_el")), "dur": 110})
        cfg["scenes"].append({"type": "outro", "cta": "Bilgi için hemen arayın"})
    elif cfg["format"] == "Video":
        # Kullanıcı kararı 06.11.2026 (FB istatistiği: ortalama izlenme 2-3 sn): video İLK KAREDEN ürünle açılır — logo animasyonu ve
        # başlık ekranı yok, ayrı kapak yok (ilk kare kapaktır); logo sol üstte; en fazla 3 ürün; 15-20 sn; kapanışta telefonlar.
        gorunen = [b for b in bilgiler if b["foto"]]
        if len(gorunen) > 3:
            cfg["kalan_urunler"] = [{"name": b["plan_adi"], "url": b.get("url", "")} for b in gorunen[3:]]
            gorunen = gorunen[:3]
        if not gorunen:
            cfg["scenes"].append({"type": "intro", "overlap": 24})
            cfg["scenes"].append({"type": "headline", "kicker": KICKER.get(kayit.get("type"), "YÜKSEL TARIM"),
                                  "title": baslik_vurgula(title), "sub": kayit.get("note", "")[:140]})
        for i, b in enumerate(gorunen):
            ad = kisa_ad(b["plan_adi"])
            ikinci = b.get("ikinci_el")
            on = "TAKSİT · TAKAS · " if ikinci else "5 YIL KREDİ İLE · "
            sc = {"type": "photo", "wipe": i > 0, "label": on + etiket_ust(b["plan_adi"]), "name": ad,
                  "name_fs": 130 if len(ad) <= 12 else max(64, int(130 * 12 / len(ad))), "image": b["foto"], "frame_h": 620,
                  "kb": [20, 0, 1.04, -30, -10, 1.18], "desc": "Yüksel Tarım güvencesiyle.", "chips": (["2. El"] if ikinci else ["Sıfır"]) + etiketler(b["plan_adi"])[:2], "dur": 115}
            sc["perks"] = odeme_secenekleri(ikinci)
            if b["fiyat"]:
                sc["price"] = b["fiyat"]; sc["dur"] = 120
                sc["price_label"] = "KAMPANYA FİYATI" if kayit.get("type") == "Kampanya" else "FİYAT"
            g = galeri_sahnesi(b, bilgiler.index(b), klasor, kayit)
            if g:
                g["price_label"] = sc.get("price_label", g.get("price_label", "FİYAT"))
                g["kicker"] = on + etiket_ust(b["plan_adi"])
                g["title"] = baslik_kisa(ad, g["kicker"])
                uz = len(g["title"].replace("[", "").replace("]", ""))
                g["fs"] = max(60, min(104, int(906 / (0.53 * max(1, uz)))))
                if i == 0:
                    g["anlik"] = True; g["dur"] = 185
                else:
                    g["hizli"] = True; g["dur"] = 170
                sc = g
            cfg["scenes"].append(sc)
        cfg["scenes"].append({"type": "outro", "cta": "Kampanya için hemen arayın" if kayit.get("type") == "Kampanya" else "Bilgi için hemen arayın",
                              "dur": 105 if gorunen else 115})
    else:  # Görsel
        madde = [f'{kisa_ad(b["plan_adi"])}' + (f' – {b["fiyat"]:,} TL'.replace(",", ".") if b["fiyat"] else "") for b in bilgiler]
        cfg["gorsel"] = {"slug": "gorsel", "kicker": KICKER.get(kayit.get("type"), "YÜKSEL TARIM"), "title": baslik_vurgula(title),
                         "body": "" if bilgiler else kayit.get("note", ""), "bullets": madde[:5],
                         "photo": next((b["foto"] for b in bilgiler if b["foto"]), None)}
    cfg["kapak"] = kapak_taslagi(kayit, title, bilgiler, cfg)
    g0 = next((sc for sc in cfg.get("scenes", []) if sc.get("type") == "galeri"), None)
    if tur == "Firma tanıtımı" and g0 and not bilgiler and (kayit.get("kapak") or "Otomatik") == "Otomatik":
        cfg["kapak"].update(sablon="1", baslik=g0["title"], ust="TRAKTÖR GALERİCİLER SİTESİ",
                            urunler=[{"ad": "Yüksel Tarım", "foto": g0["bg"], "fiyat": None, "ikinci_el": False, "fiyat_etiket": ""}])
    # İlk kare kapak olduğu için ürün/firma galerisiyle açılan videolarda ayrı kapak eklenmez (kullanıcı kararı 06.11.2026)
    if cfg.get("scenes") and (cfg["scenes"][0].get("type") in ("galeri", "photo") or cfg["scenes"][0].get("anlik")):
        cfg["kapak"] = None
    if tur == "Usta ipucu" and cfg.get("scenes") and cfg["scenes"][0].get("type") == "intro":
        cfg["scenes"] = cfg["scenes"][1:]
    (klasor / "config.json").write_text(json.dumps(cfg, ensure_ascii=False, indent=1))
    print(json.dumps({"config": str(klasor / "config.json"), "urunler": bilgiler, "kalan_urunler": cfg.get("kalan_urunler", [])}, ensure_ascii=False, indent=1))


KAPAK_UST = {"Kampanya": "KAMPANYA", "Ürün tanıtımı": "YÜKSEL TARIM'DA", "Firma tanıtımı": "YÜKSEL TARIM",
             "Usta ipucu": "USTA İPUCU", "Teslimat / müşteri": "TESLİMAT", "Özel gün": ""}


def kapak_taslagi(kayit, title, bilgiler, cfg):
    """Kapak (videonun ilk yarım saniyesi) için varsayılan ayarlar. Çalışan oturum `baslik`ı 2-4 kelimelik
    vurucu bir kapak yazısına çevirir; kullanıcı plan sayfasında `kapakYazisi`/`kapak` verdiyse onlar geçerli."""
    tur = kayit.get("type")
    secim = (kayit.get("kapak") or "Otomatik").strip()
    yazi = (kayit.get("kapakYazisi") or "").strip()
    if tur == "Özel gün":
        sablon = secim if secim in list("ABCDEFG") else ("G" if dini_mi(kayit) else "auto")
        alt = next((sc.get("sub", "") for sc in cfg.get("scenes", []) if sc.get("type") == "gece"), "")
        ust = next((sc.get("kicker", "") for sc in cfg.get("scenes", []) if sc.get("type") == "gece"), "")
        return {"tur": "kutlama", "sablon": sablon, "ust": ust, "baslik": yazi or title, "alt": alt, "buyuk": ""}
    fiyatli = tur not in ("Usta ipucu", "Firma tanıtımı")
    sahne_foto = [sc for sc in cfg.get("scenes", []) if sc.get("type") == "photo"]
    urunler = []
    for b in bilgiler:
        if not b.get("foto"):
            continue
        sc = next((x for x in sahne_foto if x.get("image") == b["foto"]), {})
        urunler.append({"ad": sc.get("name") or kisa_ad(b["plan_adi"]), "foto": b["foto"],
                        "fiyat": b.get("fiyat") if fiyatli else None, "ikinci_el": bool(b.get("ikinci_el")),
                        "fiyat_etiket": "BAŞLAYAN FİYATLARLA" if "hububat" in b["plan_adi"].lower() else ""})
    sablon = secim if secim in list("12345") else "auto"
    return {"tur": "urun", "sablon": sablon, "ust": KAPAK_UST.get(tur, ""), "baslik": yazi or baslik_vurgula(title),
            "urunler": urunler, "rozetler": fiyatli and bool(urunler)}


def kapak_hazirla(klasor, cfg, son=()):
    """config'teki kapağı üretir; sablon 'auto' ise tekrar etmeyecek şekilde seçer. Kapak PNG yolunu döner."""
    sys.path.insert(0, str(MOTOR)); import kapak as K
    kp = cfg.get("kapak")
    if not kp:
        return None
    if kp.get("sablon", "auto") == "auto":
        if kp.get("tur") == "kutlama":
            kp["sablon"] = K.kutlama_sablonu_oner(kp.get("baslik", "") + " " + kp.get("ust", "") + " " + kp.get("alt", ""), son)
        else:
            kp["sablon"] = K.urun_sablonu_sec(len(kp.get("urunler", [])), son)
    yol = pathlib.Path(klasor) / "kapak.png"
    K.kapak_uret(kp, yol)
    (pathlib.Path(klasor) / "config.json").write_text(json.dumps(cfg, ensure_ascii=False, indent=1))
    print("KAPAK_SABLONU", kp["sablon"], file=sys.stderr)
    return yol


KAPAK_SURE = 0.5  # sn — kullanıcı kararı

# ---------------------------------------------------------------- müzik seçimi
MUZIKLER = json.loads((pathlib.Path(__file__).parent / "muzikler.json").read_text())
DINI = ["cuma", "kandil", "ramazan", "kurban", "şeker bayram", "hicri", "mevlid", "mevlit", "kadir gece", "regaip",
        "miraç", "mirac", "berat", "aşure", "asure", "arefe", "iftar", "sahur", "oruç", "hac ", "mübarek", "mubarek", "bayram"]
MILLI = ["cumhuriyet", "29 ekim", "23 nisan", "19 mayıs", "19 mayis", "30 ağustos", "zafer bayram", "15 temmuz",
         "atatürk", "ataturk", "10 kasım", "milli", "çiftçi", "ciftci", "yılbaşı", "yeni yıl", "öğretmen", "anneler", "babalar"]


def dini_mi(kayit):
    """Kullanıcı kararı: Cuma ve dini günlerin mesajlarında müzik kullanılmaz."""
    if kayit.get("type") != "Özel gün":
        return False
    m = " ".join(str(kayit.get(a, "")) for a in ("title", "note", "kapakYazisi")).lower().replace("İ", "i")
    if any(w in m for w in MILLI) and not any(w in m for w in ("cuma", "kandil", "ramazan", "kurban", "mübarek")):
        return False
    return any(w in m for w in DINI)


def muzik_sec(kayit, son=()):
    """{anahtar, asset, baslangic, kredi} ya da {anahtar: None, neden}."""
    P = MUZIKLER["parcalar"]; secim = (kayit.get("muzik") or "Otomatik").strip()
    dini = dini_mi(kayit)
    if secim == "Müziksiz":
        return {"anahtar": None, "neden": "kullanıcı müziksiz istedi"}
    # Dini paylaşımlarda yalnızca ney/kaval (MUZIKLER["dini"]); diğerlerinde bunlar hiç kullanılmaz.
    if secim in P and bool(P[secim].get("dini")) == dini:
        a = secim
    else:
        aday = MUZIKLER.get("dini", []) if dini else [x for x in MUZIKLER["turlere_gore"].get(kayit.get("type"), list(P)) if not P[x].get("dini")]
        if not aday:
            return {"anahtar": None, "neden": "uygun müzik yok"}
        son = [x for x in son if x]
        uygun = [x for x in aday if x not in son[-2:]] or aday
        # en uzun süredir kullanılmayanı seç (hiç kullanılmamışlar önce, listedeki sıraya göre)
        uygun.sort(key=lambda x: (son[::-1].index(x) if x in son else -1), reverse=True)
        uygun.sort(key=lambda x: x in son)
        a = uygun[0]
    return {"anahtar": a, **P[a]}


def uret(klasor, muzik=None, son=(), muzik_bas=None):
    klasor = pathlib.Path(klasor); cfg = json.loads((klasor / "config.json").read_text())
    # Güvence: satış koşulu rozetleri (kredi/kart/takas) ürün sahnelerinden asla düşmesin.
    ikinci = {}
    if (klasor / "urunler.json").exists():
        for b in json.loads((klasor / "urunler.json").read_text()):
            if b.get("foto"):
                ikinci[pathlib.Path(b["foto"]).name.split("_foto")[0]] = b.get("ikinci_el", False)
    eklendi = False
    for sc in cfg.get("scenes", []):
        if sc.get("type") == "photo" and not sc.get("perks") and not sc.get("perks_yok"):
            anahtar = pathlib.Path(sc.get("image", "")).name.split("_foto")[0]
            sc["perks"] = odeme_secenekleri(ikinci.get(anahtar, "2. El" in sc.get("chips", [])))
            eklendi = True
    if eklendi:
        (klasor / "config.json").write_text(json.dumps(cfg, ensure_ascii=False, indent=1))
        print("UYARI: perks eksikti, otomatik eklendi", file=sys.stderr)
    if cfg["format"] == "Video":
        govde = klasor / "video_govde.mp4"
        subprocess.run([sys.executable, str(MOTOR / "motion2.py"), str(klasor / "config.json"), str(govde)], check=True)
        sessiz = klasor / "video_sessiz.mp4"
        kp = kapak_hazirla(klasor, cfg, son)
        if kp:  # ilk yarım saniye kapak, sonra video
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-framerate", "30", "-t", str(KAPAK_SURE), "-i", str(kp), "-i", str(govde),
                            "-filter_complex", "[0:v]scale=1080:1920,setsar=1,format=yuv420p[k];[1:v]scale=1080:1920,setsar=1,format=yuv420p[g];[k][g]concat=n=2:v=1:a=0[v]",
                            "-map", "[v]", "-r", "30", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(sessiz)], check=True)
        else:
            shutil.copy(govde, sessiz)
        out = klasor / "video.mp4"
        if muzik:
            dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(sessiz)]).decode())
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(sessiz), "-ss", str(MUZIK_BASLANGIC if muzik_bas is None else muzik_bas), "-i", muzik, "-filter_complex",
                            f"[1:a]atrim=0:{dur},asetpts=PTS-STARTPTS,loudnorm=I=-14:TP=-1.5:LRA=11,afade=t=in:st=0:d=0.25,afade=t=out:st={dur-1.8:.2f}:d=1.8[a]",
                            "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-shortest", "-movflags", "+faststart", str(out)], check=True)
        else:
            shutil.copy(sessiz, out)
    else:
        g = dict(cfg["gorsel"]); (klasor / "gorsel.json").write_text(json.dumps(g, ensure_ascii=False))
        subprocess.run([sys.executable, str(MOTOR / "render.py"), str(klasor / "gorsel.json"), str(klasor)], check=True)
        out = klasor / "gorsel_fb.png"
    print(out)


def yukle(dosya, hedef_ad):
    dosya = pathlib.Path(dosya)
    alt = "videolar" if dosya.suffix == ".mp4" else "gorseller"
    if alt == "gorseller" and dosya.suffix.lower() != ".jpg":
        # Kullanıcı kararı 31.10.2026: fotoğraf paylaşımları HEP JPG (TikTok PNG'yi reddediyor).
        from PIL import Image
        hedef_ad = pathlib.Path(hedef_ad).with_suffix(".jpg").name
        jpg = pathlib.Path("/tmp") / hedef_ad
        Image.open(dosya).convert("RGB").save(jpg, quality=92); dosya = jpg
    hedef = REPO / alt / hedef_ad; hedef.parent.mkdir(exist_ok=True); shutil.copy(dosya, hedef)
    rel = f"{alt}/{hedef_ad}"
    g = lambda *a: subprocess.run(["git", "-C", str(REPO), *a], check=True, capture_output=True, text=True)
    g("pull", "-q", "--rebase", "origin", "main")
    g("add", rel)
    g("-c", "user.name=Yüksel Tarım", "-c", "user.email=noreply@yukseltarimdenizli.com.tr", "commit", "-q", "-m",
      f"{hedef_ad} eklendi\n\nCo-Authored-By: Claude <noreply@anthropic.com>")
    g("push", "-q", "origin", "main")
    print(RAW + rel)


def tr_baslik(s):
    def w(x):
        if not x or x[0].isdigit() or x.isupper() and len(x) > 1:
            return x
        f = {"i": "İ", "ı": "I"}.get(x[0], x[0].upper())
        return f + x[1:]
    s = " ".join(x.upper() if re.match(r"^[A-Za-z]{1,3}\d", x) else w(x) for x in s.split())
    s = re.sub(r"\b(Xu|Xj|Xr|Mt)\b", lambda m: m.group(1).upper(), s)
    return re.sub(r"\bLs\b", "LS", re.sub(r"\bHp\b", "HP", s))


def foto(url, klasor, ad):
    """Herhangi bir site fotoğrafını indirip videoya hazırlar (firma tanıtımı vb.)."""
    from PIL import Image, ImageFilter
    im = beyaz_kirp(Image.open(io.BytesIO(get(url, binary=True))).convert("RGB"))
    im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 80, 2))
    out = pathlib.Path(klasor) / ad; im.save(out, quality=93); print(out)


def urun_listesi(cikti):
    page = get(SITE + "/urunler")
    out, seen = [], set()
    for m in re.finditer(r'href="/urunler/([a-z0-9\-]+)"[^>]*>(.*?)</a>', page, re.S):
        slug = m.group(1)
        if slug in seen:
            continue
        txt = html.unescape(re.sub(r"<[^>]+>", " ", m.group(2)))
        txt = re.sub(r"\s+", " ", txt).strip()
        txt = re.sub(r"\s*(arrow_forward|Ürünü İncele).*$", "", txt, flags=re.I)
        parcalar = re.split(r"₺|Fiyat İçin Arayın", txt, maxsplit=1)
        ad = parcalar[1] if len(parcalar) > 1 else txt
        ad = re.split(r"\s*(?:Tipi|Türü)\s*:", ad)[0].strip(" .")
        ad = re.sub(r"\s+(den|dan|'den|'dan)$", "", ad, flags=re.I)
        ad = re.sub(r"\s*i̇?kinci el\b", "", ad, flags=re.I).strip()
        ad = re.split(r"\.\s*(?:yüksel|denizli)", ad, flags=re.I)[0]
        ad = re.sub(r"\s*(yüksel tarım\S*|denizli\S*)\s*", " ", ad, flags=re.I).strip(" .-")
        if len(ad) < 4:
            continue
        fiyat = re.search(r"([\d.]+)\s*₺", txt)
        seen.add(slug)
        out.append({"name": tr_baslik(ad)[:90], "slug": slug, "ikinci_el": "2. El" in txt or "İkinci El" in txt,
                    "fiyat": int(fiyat.group(1).replace(".", "")) if fiyat else None})
    pathlib.Path(cikti).write_text(json.dumps(out, ensure_ascii=False, indent=1))
    print(len(out), "ürün")


if __name__ == "__main__":
    k = sys.argv[1]
    if k == "taslak": taslak(sys.argv[2], sys.argv[3])
    elif k == "uret": uret(sys.argv[2], sys.argv[sys.argv.index("--muzik") + 1] if "--muzik" in sys.argv else None,
                           [x for x in (sys.argv[sys.argv.index("--son") + 1].split(",") if "--son" in sys.argv else []) if x],
                           float(sys.argv[sys.argv.index("--muzik-bas") + 1]) if "--muzik-bas" in sys.argv else None)
    elif k == "referans_listesi": referans_listesi(sys.argv[2])
    elif k == "blog_listesi": blog_listesi(sys.argv[2])
    elif k == "referans_sec":
        al = lambda f: [x for x in (sys.argv[sys.argv.index(f) + 1].split(",") if f in sys.argv else []) if x]
        r = referans_sec(json.loads(pathlib.Path(sys.argv[2]).read_text()), json.loads(pathlib.Path(sys.argv[3]).read_text()),
                         al("--kullanilan"), al("--son-urun"), al("--son-il"))
        print(json.dumps({k: r[k] for k in ("slug", "ad", "konum", "urun")} | {"tur": _urun_turu(r["urun"])}, ensure_ascii=False))
    elif k == "muzik_sec":
        son = [x for x in (sys.argv[sys.argv.index("--son") + 1].split(",") if "--son" in sys.argv else []) if x]
        print(json.dumps(muzik_sec(json.loads(pathlib.Path(sys.argv[2]).read_text()), son), ensure_ascii=False))
    elif k == "yukle": yukle(sys.argv[2], sys.argv[3])
    elif k == "urun_listesi": urun_listesi(sys.argv[2])
    elif k == "foto": foto(sys.argv[2], sys.argv[3], sys.argv[4])
    else: print(__doc__)
