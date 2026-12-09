import json, datetime, sys
# Kullanım: python3 rapor/dayi_rapor.py <veri_klasoru> <cikti.pdf>
# veri_klasoru: tiktok_bolumler.json, facebook_bolumler.json, facebook_diger.json, facebook_gunluk.json, ayar.json
R=sys.argv[1].rstrip('/')+'/'; CIKTI=sys.argv[2]
A=json.load(open(R+'ayar.json'))
tt=json.load(open(R+'tiktok_bolumler.json')); fb={r['etiket']:r for r in json.load(open(R+'facebook_bolumler.json'))}
fbd=json.load(open(R+'facebook_diger.json')); gun=json.load(open(R+'facebook_gunluk.json'))
import os
ig={r['etiket']:r for r in json.load(open(R+'instagram_bolumler.json'))} if os.path.exists(R+'instagram_bolumler.json') else {}  # 09.12.2026: Instagram (Buffer metrikleri)
IGV=bool(ig)
f0=lambda v:f"{v:,.0f}".replace(",",".")
f1=lambda v:f"{v:.1f}".replace(".",",")
KISA=A['kisa_adlar']
TT,FB,YE,IG='#1f6fd1','#e0612f','#2F5737','#b0338f'
rows=[]
for t in tt:
    f=fb[t['etiket']]
    g=ig.get(t['etiket'],{})
    rows.append(dict(e=t['etiket'],k=t['konu'],ti=t['izlenme'],fi=f['goruntuleme'],ii=g.get('izlenme',0),tk=t['yeni_takipci'],fk=f['takip'] or 0,p=t['paylasim']+f['paylasim']+g.get('paylasim',0),s=t['kaydetme']+f['kaydetme']+g.get('kaydetme',0),ts=t['ort_izleme_sn'],fs=f['ort_izleme_sn'],is_=g.get('ort_izleme_sn'),top=t['izlenme']+f['goruntuleme']+g.get('izlenme',0)))
FBTAKIP=any(f['takip'] is not None for f in fb.values())
S=lambda k:sum(r[k] for r in rows)
sesli=[r for r in rows if r['e']!='Özel']
tt_ort=round(sum(r['ti'] for r in sesli)/len(sesli)); fb_ort=round(sum(r['fi'] for r in sesli)/len(sesli))
fb_dig=sum(r['goruntuleme'] for r in fbd)/len(fbd); fb_dig_s=sum(r['ort_izleme_sn'] for r in fbd)/len(fbd)
kat=round(fb_ort/fb_dig)
saat=round(sum(t['izlenme_saat'] for t in tt)+sum(f['izlenme_saat'] for f in fb.values())+sum(g['izlenme_saat'] for g in ig.values()))
once=[g['takip'] for g in gun if g['tarih']<A['vurgu_baslangic']]; sonra=[g['takip'] for g in gun if g['tarih']>=A['vurgu_baslangic']]
t_once=sum(once)/len(once); t_sonra=round(sum(sonra)/len(sonra))

# chart 1: horizontal grouped bars (TikTok, Facebook, varsa Instagram)
SER=[('ti',TT,'TikTok'),('fi',FB,'Facebook')]+([('ii',IG,'Instagram')] if IGV else [])
mx=max(max(r[k] for k,_,_ in SER) for r in rows); lx=118; W=215; bh=4.3 if IGV else 8.5; gh=len(SER)*(bh+1.0)+3.2
c1=[f"<svg viewBox='0 0 380 {len(rows)*gh+18:.0f}' xmlns='http://www.w3.org/2000/svg' font-family='Inter' font-size='8'>"]
lgx=0
for k,c,ad in SER:
    c1.append(f"<rect x='{lgx}' y='0' width='8' height='8' rx='1.5' fill='{c}'/><text x='{lgx+11}' y='7.5' fill='#333'>{ad}</text>"); lgx+=len(ad)*5+22
for i,r in enumerate(rows):
    y=16+i*gh; ad=r['e']+' '+KISA[r['e']]
    c1.append(f"<text x='{lx-5}' y='{y+gh/2+1:.1f}' text-anchor='end' fill='#222'>{ad}</text>")
    for j,(k,c,_) in enumerate(SER):
        v=r[k]; w=max(v/mx*W,1.5); yy=y+j*(bh+1.2)
        c1.append(f"<rect x='{lx}' y='{yy:.1f}' width='{w:.1f}' height='{bh}' rx='1.2' fill='{c}'/><text x='{lx+w+3:.1f}' y='{yy+bh-0.6:.1f}' fill='#555' font-size='6.6'>{f0(v)}</text>")
c1.append("</svg>")
# chart 2: FB daily follows
n=len(gun); cw=380; ch=150; ml=24; mb=16; mt=8; bw=(cw-ml-4)/n
m2=max(g['takip'] for g in gun); top=max(100,((m2+99)//100)*100)
c2=[f"<svg viewBox='0 0 {cw} {ch}' xmlns='http://www.w3.org/2000/svg' font-family='Inter' font-size='8'>"]
for tv in range(0,top+1,100):
    yy=ch-mb-(tv/top)*(ch-mb-mt)
    c2.append(f"<line x1='{ml}' x2='{cw}' y1='{yy:.1f}' y2='{yy:.1f}' stroke='#e5e5e5'/><text x='{ml-4}' y='{yy+3:.1f}' text-anchor='end' fill='#777'>{tv}</text>")
ay=['Oca','Şub','Mar','Nis','May','Haz','Tem','Ağu','Eyl','Eki','Kas','Ara']
for i,g in enumerate(gun):
    h=(g['takip']/top)*(ch-mb-mt); x=ml+2+i*bw
    col=FB if g['tarih']>=A['vurgu_baslangic'] else '#c9c9c9'
    c2.append(f"<rect x='{x:.1f}' y='{ch-mb-h:.1f}' width='{bw*0.78:.1f}' height='{h:.1f}' rx='1' fill='{col}'/>")
    if g['takip']>=140: c2.append(f"<text x='{x+bw*0.39:.1f}' y='{ch-mb-h-2:.1f}' text-anchor='middle' fill='#444' font-size='7'>{g['takip']}</text>")
    if i%7==0:
        d=datetime.date.fromisoformat(g['tarih']); c2.append(f"<text x='{x+bw*0.39:.1f}' y='{ch-4}' text-anchor='middle' fill='#777'>{d.day} {ay[d.month-1]}</text>")
c2.append("</svg>")
# chart 3: avg watch seconds
SER3=[('ts',TT),('fs',FB)]+([('is_',IG)] if IGV else [])
c3w=380; c3h=104; ml3=24; mb3=16; ust=40 if IGV else 32
bw3=(c3w-ml3)/len(rows); gen=0.72/len(SER3)
c3=[f"<svg viewBox='0 0 {c3w} {c3h}' xmlns='http://www.w3.org/2000/svg' font-family='Inter' font-size='7.5'>"]
for tv in range(0,ust+1,10):
    yy=c3h-mb3-(tv/ust)*(c3h-mb3-8)
    c3.append(f"<line x1='{ml3}' x2='{c3w}' y1='{yy:.1f}' y2='{yy:.1f}' stroke='#e5e5e5'/><text x='{ml3-4}' y='{yy+3:.1f}' text-anchor='end' fill='#777'>{tv}</text>")
for i,r in enumerate(rows):
    x=ml3+i*bw3+bw3*0.14
    for j,(k,c) in enumerate(SER3):
        v=r[k] or 0
        h=(v/ust)*(c3h-mb3-8); c3.append(f"<rect x='{x+j*bw3*gen*1.05:.1f}' y='{c3h-mb3-h:.1f}' width='{bw3*gen:.1f}' height='{h:.1f}' rx='0.8' fill='{c}'/>")
    c3.append(f"<text x='{x+bw3*0.36:.1f}' y='{c3h-4}' text-anchor='middle' fill='#555'>{r['e'].replace('Özel','Öz')}</text>")
yy=c3h-mb3-(fb_dig_s/ust)*(c3h-mb3-8)
c3.append(f"<line x1='{ml3}' x2='{c3w}' y1='{yy:.1f}' y2='{yy:.1f}' stroke='#111' stroke-dasharray='4 3'/>")
c3.append("</svg>")

def hucre(r):
    out=f"<td><b>{r['e']}</b></td><td class='l'>{r['k']}</td><td>{f0(r['ti'])}</td><td>{f0(r['fi'])}</td>"
    if IGV: out+=f"<td>{f0(r['ii']) if r['ii'] else '–'}</td>"
    out+=f"<td class='b'>{f0(r['top'])}</td><td>{f0(r['tk'])}</td>"
    if FBTAKIP: out+=f"<td>{f0(r['fk'])}</td><td class='b'>{f0(r['tk']+r['fk'])}</td>"
    sn=f"{f1(r['ts'])} / {r['fs']}"+(f" / {f1(r['is_'])}" if IGV and r['is_'] else (" / –" if IGV else ""))
    return out+f"<td>{f0(r['p'])}</td><td>{f0(r['s'])}</td><td>{sn}</td>"
tr="".join(f"<tr>{hucre(r)}</tr>" for r in rows)
TOP=S('top')
tr+=f"<tr class='top'><td>Toplam</td><td class='l'>{len(rows)} bölüm</td><td>{f0(S('ti'))}</td><td>{f0(S('fi'))}</td>"+(f"<td>{f0(S('ii'))}</td>" if IGV else "")+f"<td>{f0(TOP)}</td><td>{f0(S('tk'))}</td>"+(f"<td>{f0(S('fk'))}</td><td>{f0(S('tk')+S('fk'))}</td>" if FBTAKIP else "")+f"<td>{f0(S('p'))}</td><td>{f0(S('s'))}</td><td></td></tr>"
bas="<th class='l'>Bölüm</th><th class='l'>Konu</th><th>TikTok izlenme</th><th>Facebook görüntüleme</th>"+("<th>Instagram izlenme</th>" if IGV else "")+"<th>Toplam izlenme</th><th>TikTok takipçi</th>"+("<th>Facebook takip</th><th>Toplam takipçi</th>" if FBTAKIP else "")+"<th>Paylaşım</th><th>Kaydetme</th><th>Ort. izleme (sn)<br>"+("TT / FB / IG" if IGV else "TikTok / FB")+"</th>"
if FBTAKIP: tk_kart=(f0(S('tk')+S('fk')), f"TikTok {f0(S('tk'))} · Facebook {f0(S('fk'))}")
else:
    fbs=sum(g['takip'] for g in gun if g['tarih']>=A['vurgu_baslangic']); tops=S('tk')+fbs+A.get('ig_takipci',0)
    tk_kart=(f0(tops), f"TikTok {f0(S('tk'))} · FB sayfası {f0(fbs)}"+(f" · Instagram {f0(A['ig_takipci'])}" if A.get('ig_takipci') else ""))
platf="TikTok + Facebook"+(" + Instagram" if IGV else "")
ig_ort=round(sum(r['ii'] for r in sesli if r['ii'])/max(1,len([r for r in sesli if r['ii']]))) if IGV else 0
html=f"""<!doctype html><html lang='tr'><head><meta charset='utf-8'><style>
@page {{ size:A4; margin:6mm 10mm; }}
*{{box-sizing:border-box}}
body {{ font-family:Inter, sans-serif; color:#1d1d1d; font-size:8pt; line-height:1.28; margin:0; }}
.ust{{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:2px solid {YE};padding-bottom:1.6mm;margin-bottom:2.5mm}}
h1 {{ font-size:15.5pt; margin:0; color:{YE}; letter-spacing:-0.2px }}
.alt{{color:#666;font-size:7.4pt}}
.firma{{text-align:right;font-weight:700;color:{YE};font-size:9pt}}
.kart{{display:grid;grid-template-columns:repeat(4,1fr);gap:2.2mm;margin-bottom:2.2mm}}
.k{{border:1px solid #ddd;border-radius:2mm;padding:1.6mm 2.6mm;background:#f7f8f5}}
.k .e{{color:#666;font-size:7.1pt}} .k .s{{font-size:14pt;font-weight:700;color:#1a1a1a;margin:0.3mm 0}} .k .n{{color:#666;font-size:6.9pt}}
.ozet{{background:#eef4ec;border-left:3px solid {YE};padding:1.6mm 3mm;margin-bottom:2.5mm;font-size:8.2pt}}
h2{{font-size:9.2pt;margin:0 0 1mm;color:{YE}}}
table{{width:100%;border-collapse:collapse;font-size:7.1pt;font-variant-numeric:tabular-nums;margin-bottom:2.5mm}}
th{{background:{YE};color:#fff;font-weight:600;padding:1.1mm 1.3mm;text-align:right;line-height:1.15}} th.l{{text-align:left}}
td{{padding:0.6mm 1.3mm;border-bottom:1px solid #e6e6e6;text-align:right;white-space:nowrap}} td.l{{text-align:left}}
td.b{{font-weight:700}} tr.top td{{font-weight:700;background:#eef4ec;border-top:1.5px solid {YE}}}
.iki{{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin-bottom:2mm}}
.panel svg{{width:100%;height:auto;display:block}}
.not{{color:#666;font-size:6.8pt;margin-top:0.4mm}}
ul{{margin:0;padding-left:4mm}} li{{margin-bottom:0.8mm;break-inside:avoid}}
.ayak{{margin-top:2mm;border-top:1px solid #ddd;padding-top:1.2mm;color:#777;font-size:6.4pt}}
</style></head><body>
<div class='ust'><div><h1>Dayı Soruyor Serisi Raporu</h1><div class='alt'>{A['donem']} · {len(rows)} bölüm · {platf} · Veriler {A['veri_zamani']}</div></div>
<div class='firma'>Yüksel Tarım Denizli<div class='alt' style='font-weight:400'>www.yukseltarimdenizli.com.tr</div></div></div>
<div class='kart'>
<div class='k'><div class='e'>Toplam izlenme</div><div class='s'>{f0(TOP)}</div><div class='n'>TikTok {f0(S('ti'))} · Facebook {f0(S('fi'))}{(' · Instagram '+f0(S('ii'))) if IGV else ''}</div></div>
<div class='k'><div class='e'>Yeni takipçi</div><div class='s'>{tk_kart[0]}</div><div class='n'>{tk_kart[1]}</div></div>
<div class='k'><div class='e'>Toplam izlenme süresi</div><div class='s'>{f0(saat)} saat</div><div class='n'>{A.get('saat_notu','tüm platformlar')}</div></div>
<div class='k'><div class='e'>Sesli bölüm başı ort. izlenme</div><div class='s'>{f0(tt_ort+fb_ort+ig_ort)}</div><div class='n'>TikTok {f0(tt_ort)} · Facebook {f0(fb_ort)}{(' · Instagram '+f0(ig_ort)) if IGV else ''}</div></div>
</div>
<div class='ozet'><b>Özet:</b> {A.get('ozet') or f"Dayı Soruyor {A['sure_metni']} {platf} üzerinde <b>{f0(TOP)}</b> izlenmeye ulaştı. Sesli bir bölüm Facebook'ta diğer paylaşımlarımızın ortalama <b>{kat} katı</b> izleniyor; Facebook sayfasına gelen günlük takip <b>{f1(t_once)}</b>'ten <b>{t_sonra}</b>'a çıktı."}</div>
<h2>Her bölüm: {platf}</h2>
<table><tr>{bas}</tr>{tr}</table>
<div class='iki'>
<div class='panel'><h2>Bölüm bölüm izlenme</h2>{''.join(c1)}</div>
<div><div class='panel'><h2>Facebook sayfası: günlük yeni takip ({A['gunluk_aralik']})</h2>{''.join(c2)}<div class='not'>Gri: önceki dönem · Turuncu: {A['vurgu_metni']}</div></div>
<div class='panel' style='margin-top:2.5mm'><h2>Ortalama izleme süresi (saniye)</h2>{''.join(c3)}<div class='not'>Mavi TikTok, turuncu Facebook{', mor Instagram' if IGV else ''}. Kesikli çizgi: Facebook'taki diğer paylaşımlarımızın ortalaması ({f1(fb_dig_s)} sn).</div></div></div>
</div>
<div class='panel'><h2>Ne öğrendik?</h2><ul style='column-count:2;column-gap:5mm'>{''.join(f'<li><b>{b}</b> {m}</li>' for b,m in A['bulgular'])}</ul></div>
<div class='ayak'>{A.get('kaynak_notu') or "Kaynaklar: TikTok Studio video analizleri (10 binin üstündeki izlenmeler TikTok'un yuvarladığı hâliyle), Facebook Profesyonel Pano İçerik Kütüphanesi ve Meta Business Suite (son 28 gün). “Takip/takipçi” o videodan gelen yeni takiptir."} {A['ek_not']}</div>
</body></html>"""
import subprocess, os, tempfile
h=tempfile.NamedTemporaryFile('w',suffix='.html',delete=False,encoding='utf-8'); h.write(html); h.close()
subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--no-pdf-header-footer','--print-to-pdf='+os.path.abspath(CIKTI),'file://'+h.name],stderr=subprocess.DEVNULL,check=True)
print(CIKTI)
