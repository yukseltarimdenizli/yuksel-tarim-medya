"""Dayı bölümü önizleme/render (MÜZİKSİZ, tüm ağlarda tek dosya — kullanıcı kararı 28.12.2026).
  python3 motor/dayi_yap.py <senaryo.json> kare <klasor> t1 t2 ...        (saniye)
  python3 motor/dayi_yap.py <senaryo.json> video <cikti.mp4> <birlesik.wav>"""
import sys, json, pathlib, glob, os, importlib
B = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, B)
import dayi_video as dv
for f in sorted(glob.glob(B + "/*_sahneler.py")):
    try: importlib.import_module(os.path.basename(f)[:-3])
    except Exception as e: print("atlandi", f, e)
sen = json.load(open(sys.argv[1])); mod = sys.argv[2]
if mod == "kare":
    from playwright.sync_api import sync_playwright
    d = pathlib.Path(sys.argv[3]); d.mkdir(parents=True, exist_ok=True); h = d / "v.html"; h.write_text(dv.html(sen))
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={"width": dv.W, "height": dv.H}); hata = []
        pg.on("pageerror", lambda e: hata.append(str(e))); pg.goto(h.as_uri()); pg.wait_for_timeout(500)
        for i, t in enumerate(sys.argv[4:]):
            pg.evaluate(f"window.renderFrame({int(float(t)*dv.FPS)})"); pg.screenshot(path=str(d / f"k{i:03d}.jpg"), type="jpeg", quality=80)
        b.close(); print("hata", hata[:3])
else:
    print(dv.render(sen, sys.argv[3], sys.argv[4], hizala=False))
