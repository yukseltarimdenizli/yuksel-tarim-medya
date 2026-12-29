"""El_ses hizalaması kaymışsa (kelimeler sesten önde/geride) zamanları gerçek duraklamalara oturtur.
Kullanım: python3 motor/zaman_duzelt.py dayi_ses/<N>/usta  "kelime_no:bas-bit,..."   (duraklama = verilen kelimeden SONRAKİ sessizlik)
Aradaki kelimeler hece ağırlığıyla dağıtılır, başlangıçlar yakındaki enerji çukuruna kaydırılır. Eski dosya _zaman_ham.json olur.
Kontrol: satır sınırları sessizliğe denk gelmiyorsa dayi_kur 'UYARI sessizlik yok' yazar (ilk kez #35 usta, 29.12.2026)."""
import sys, json, os, re, math, array, subprocess
import el_ses
P, A = sys.argv[1], sys.argv[2]
ham = P + "_zaman_ham.json"
if not os.path.exists(ham): os.rename(P + "_zaman.json", ham)
W = [w for w, _, _ in el_ses.kelime_zamanlari(ham)]
pcm = array.array("h", subprocess.run(["ffmpeg", "-v", "error", "-i", P + ".mp3", "-ac", "1", "-ar", "8000", "-f", "s16le", "-"], capture_output=True).stdout)
def db(t):
    s = pcm[max(0, int((t - .012) * 8000)):int((t + .012) * 8000)]; return 20 * math.log10(max(1, math.sqrt(sum(x * x for x in s) / max(1, len(s)))) / 32768)
dur = len(pcm) / 8000
dr = {int(k): tuple(map(float, v.split("-"))) for k, v in (x.split(":") for x in A.split(","))}
agir = lambda w: max(1, len(re.findall(r"[aeıioöuüâî]", w.lower()))) + .12 * len(re.sub(r"\W", "", w))
out = []; bas = 0.0; i0 = 0
bas = next(k / 100 for k in range(400) if db(k / 100) > -45)
for k in sorted(dr) + [len(W) - 1]:
    son = dr[k][0] if k in dr else dur
    if k not in dr:
        while db(son - .02) < -50: son -= .01
    g = W[i0:k + 1]; ag = [agir(w) for w in g]; top = sum(ag); t = bas; b = [bas]
    for a in ag[:-1]:
        t += (son - bas) * a / top
        ad = [x for x in (t + d / 100 for d in range(-7, 8)) if x > b[-1] + .13] or [b[-1] + .13]; b.append(min(ad, key=lambda x: db(x) + abs(x - t) * 90))
    for q, w in enumerate(g): out.append((w, round(b[q], 3), round(b[q + 1] if q + 1 < len(g) else son, 3)))
    if k in dr: bas = dr[k][1]
    i0 = k + 1
ch, st, en = [], [], []
for q, (w, s, e) in enumerate(out):
    for j, c in enumerate(w): ch.append(c); st.append(round(s + (e - s) * j / len(w), 3)); en.append(round(s + (e - s) * (j + 1) / len(w), 3))
    if q < len(out) - 1: ch.append(" "); st.append(e); en.append(out[q + 1][1])
json.dump({"characters": ch, "character_start_times_seconds": st, "character_end_times_seconds": en}, open(P + "_zaman.json", "w"), ensure_ascii=False)
for w, s, e in out: print(f"{w}[{s:.2f}-{e:.2f}]", end=" ")
