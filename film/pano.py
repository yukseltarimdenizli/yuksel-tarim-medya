import json,sys,asyncio,html
from playwright.sync_api import sync_playwright
F='/home/claude/film/'; K=F+'kare/'; B=F+'b/'; R='/tmp/is/ref/'; I='/home/claude/yuksel-tarim-medya/isletme/'; Y='/mnt/user-data/uploads/yüksel/'
G,D3,FT,GE='GERÇEK ÇEKİM','3B ÇİZİM','FOTOĞRAF','GERÇEK + 3B'
tilt='tilt'; gece='gece'
S=[
 dict(no=1,ad='YÜKSEL',alt='Kamera iki dakika boyunca hiç aşağı inmez.',zemin='#e9e2d0',yazi='#1d2a1c',vurgu='#2f5a38',kart='#f7f2e4',
  hero=(B+'logo3.jpg','50% 50%',''),
  fikir='Film toprağın altındaki tohumda başlar, gökyüzünde biter. Filiz yükselir; sonra gerçek sahada pulluklar, yazılar, dev bir altın ok yerden yükselir. Drone görüntüsüyle 3B çizim iç içe geçer. Firmanın adı filmin fikri olur.',
  hava='Ağır, gururlu, büyük', ses='Tok bir erkek sesi, az söz', slogan='Emek veren yükselir.',
  k=[(B+'tohum.jpg','50% 40%','',D3,'0:00','Toprağın altı. Kamera kökten yukarı süzülür.','Her şey aşağıda başlar.'),
     (B+'filiz.jpg','40% 60%','',D3,'0:15','Toprak çatlar, filiz güne çıkar.','Ve bir gün yükselir.'),
     (Y+'Ekran Resmi 2026-04-16 10.51.17.png','50% 72%','',G,'0:30','Kırmızı pulluk sıraları boyunca yükseliş.','Toprağı kaldıran demir yükselir.'),
     (F+'y_kalk.jpg','50% 60%','',GE,'0:45','Sahadaki pulluklar toprağı silkeleyip sırayla havalanır.','Demir yükselir.'),
     (F+'y_sahaok.jpg','50% 50%','',GE,'1:00','Tır sahaya girerken yerden dev altın ok çıkar.','Emek yükselir. (müzik patlar)'),
     (F+'y_sahayazi.jpg','50% 50%','',GE,'1:15','Drone yükselir; yazılar çakılı yarıp yerden çıkar.','Ne lazımsa burada, hazır.'),
     (F+'y_sahayol.jpg','50% 40%','',GE,'1:30','Akşam. Sahadan göğe ışık yolları, uçlarında gidilen yerler.','Nerede lazımsa orada.'),
     (B+'logo3.jpg','50% 50%','',D3,'1:45','Altın ok tarladan yükselir. Logo, telefonlar.','Yüksel Tarım. Emek veren yükselir.')]),
 dict(no=2,ad='HAZIR!',alt='Her soruya tek cevap var.',zemin='#0d1726',yazi='#f3ead8',vurgu='#ffb648',kart='#16243a',
  hero=(K+'saha.jpg','40% 60%',''),
  fikir='Telefonlar çalar. “Pulluk var mı?” Hazır. “Römork?” Hazır. “Mibzer?” Hazır. Film ilk yarıda ucu bucağı görünmeyen stoku, ikinci yarıda gece yola çıkan kamyonu anlatır. Asfaltın çizgisi tarlanın çizisine döner, şafakta makine kapıdadır.',
  hava='Hızlı, kendinden emin, sonu sıcak', ses='Telefondaki çiftçiler ve tek kelimelik cevap', slogan='Ne lazımsa hazır. Nerede lazımsa orada.',
  k=[(K+'saha.jpg','35% 60%','',FT,'0:00','Telefon çalar. Drone dev sahanın üstüne açılır: göz alabildiğine makine.','“Pulluk var mı?” “Hazır.”'),
     (K+'c100.jpg','50% 50%','',G,'0:15','Her soruda kamera başka makineye savrulur.','“Römork?” “Hazır.” “Mibzer?” “Hazır.”'),
     (I+'sevkiyat.jpg','50% 25%','',FT,'0:30','Vinç kalkar, zincir gerilir, kasa kapanır.','“Ne zaman gelir?” “Yüklendi bile.”'),
     (K+'c1.jpg','62% 50%',gece,G,'0:45','Gece. Dolu tır otoyola çıkar.','(motor sesi, radyoda bir türkü)'),
     (B+'yol.jpg','50% 60%','',D3,'1:00','Farların önünde asfalt biter, tarla başlar.','Asfaltın çizgisi biter, tarlanın çizisi başlar.'),
     (B+'harita.jpg','50% 50%','',D3,'1:15','Denizli’den ışık yolları dağılır.','Datça, Elmalı, Isparta, Burdur… ta Türkmenistan.'),
     (R+'mehmet-cosar/ref_2.jpg','50% 35%','',FT,'1:30','Şafak. YÜKSEL yazılı kamyon Datça tabelasında.','Yol uzak olabilir. Biz yakınız.'),
     (R+'selim-ozkul/ref_1.jpg','50% 45%','',FT,'1:45','Makine kapıda. Logo, telefonlar.','Ne lazımsa hazır. Nerede lazımsa orada.')]),
 dict(no=3,ad='İLK TRAKTÖR',alt='Her çiftçinin ilk traktörü avucuna sığardı.',zemin='#3a2114',yazi='#f8e9d2',vurgu='#f0a24a',kart='#4a2c1b',
  hero=(B+'oyuncak.jpg','60% 50%',''),
  fikir='Bir çocuk masanın üstünde oyuncak traktörüyle toprak sürer. Yıllar geçer. Drone, Yüksel Tarım’ın sahasını oyuncak gibi gösterir; kamera indikçe oyuncakların gerçek olduğu anlaşılır. Çocuk büyümüş, anahtar elindedir.',
  hava='Duygusal, sıcak, gülümseten', ses='Çocukluğunu anlatan bir adam', slogan='Hayalin büyüdü. Traktörün hazır.',
  k=[(B+'oyuncak.jpg','60% 50%','',D3,'0:00','Akşam lambası, eski masa, mavi oyuncak traktör.','Benim ilk traktörüm avucuma sığardı.'),
     (B+'oyuncak2.jpg','50% 50%','',D3,'0:15','Kamera masaya iner; minik pulluk çizi açar.','Masanın üstünde kaç dönüm sürdüm, bilmem.'),
     (K+'s9.jpg','50% 40%',tilt,G,'0:30','Dev saha yukarıdan, oyuncak dükkânı gibi.','Yıllar geçti. Bir kapıdan girdim…'),
     (K+'c106.jpg','50% 50%',tilt,G,'0:45','Kamera iner, oyuncaklar büyür, gerçek olur.','…bütün oyuncaklarım gerçekti. Hepsi hazır bekliyordu.'),
     (K+'q62.jpg','50% 70%','',G,'1:00','Mavi traktörlerin arasında yürüyüş.','“Hangisi senin?” dediler.'),
     (K+'ls7.jpg','50% 45%','',FT,'1:15','Kapı açılır, kontak döner.','Direksiyon aynı direksiyon. Ben büyümüşüm.'),
     (I+'gun_batimi.jpg','50% 32%','',FT,'1:30','Gün batımı, sırada bekleyen traktörler.','Şimdi oğlum yanımda oturuyor.'),
     (B+'logo3.jpg','50% 50%','',D3,'1:45','Oyuncak, gerçek traktörün kaputunda. Logo.','Hayalin büyüdü. Traktörün hazır.')]),
 dict(no=4,ad='DEMİRİN TÜRKÜSÜ',alt='Söz yok. Zeybeği makineler çalıyor.',zemin='#141311',yazi='#f5efe3',vurgu='#e2502b',kart='#211f1c',
  hero=(B+'ritim.jpg','50% 50%',''),
  fikir='Semaver fokurdar, tohum sacda zıplar, zincir şaklar, damper iner. Sesler birer birer birleşip bir zeybek ritmine dönüşür. Bütün kesmeler vuruşa oturur; iki damper zeybeğin kolları gibi açılır.',
  hava='Enerjik, ritimli, paylaşmalık', ses='Yalnız makine sesleri ve ritim; sonda tek cümle', slogan='Toprağın türküsü Denizli’den yükselir.',
  k=[(I+'semaver.jpg','50% 62%','',FT,'0:00','Sabah. Semaver fokurdar: ilk ses.','fokur… fokur…'),
     (B+'ritim.jpg','50% 50%','',D3,'0:15','Goble diskinin üstünde buğday davul gibi zıplar.','tıkır tık, tıkır tık'),
     (K+'c63.jpg','50% 50%','',G,'0:30','Kayış gerilir, kilit kapanır, kasa şaklar.','şak! … şak!'),
     (K+'s24.jpg','50% 45%','',G,'0:45','Tır sahaya girer, kornası ritme cevap verir.','düüt, düt düt'),
     (I+'saha_panorama.jpg','50% 72%','',FT,'1:00','Dev saha: hazır stok, halk oyunu ekibi gibi sıra sıra.','(ritim büyür)'),
     (K+'c131.jpg','50% 55%','',G,'1:15','İki damper zeybeğin kolları gibi açılır.','GÜM.'),
     (K+'q6.jpg','50% 50%','',G,'1:30','Yukarıdan kalabalık; alkış ritme katılır.','(alkış)'),
     (B+'logo3.jpg','50% 50%','',D3,'1:45','Ses kesilir. Rüzgâr. Logo, telefonlar.','Toprağın türküsü Denizli’den yükselir.')]),
]
import glob
ar=[p for p in glob.glob(F+'f/*archivo*/package/files/*latin*normal.woff2') if 'vietnam' not in p]; sp=glob.glob(F+'f/*spectral*/package/files/*latin*-500-italic.woff2')+glob.glob(F+'f/*spectral*/package/files/*latin*-400-normal.woff2')
def face():
    o=''
    for p in ar:
        if '-full-' in p or '-standard-' in p:
            if '-full-' in p or not any('-full-' in q for q in ar): o+=f"@font-face{{font-family:Ar;src:url('file://{p}');font-weight:100 900;font-stretch:62% 125%;unicode-range:{'U+0100-024F,U+1E00-1EFF' if 'latin-ext' in p else 'U+0000-00FF,U+2000-206F'}}}"
    for p in sp: o+=f"@font-face{{font-family:Sp;src:url('file://{p}');font-style:{'italic' if 'italic' in p else 'normal'};font-weight:{500 if '500' in p else 400};unicode-range:{'U+0100-024F' if 'latin-ext' in p else 'U+0000-00FF,U+2000-206F'}}}"
    return o
U=lambda p:'file://'+p.replace(' ','%20')
def img(p,pos,ef): 
    u=U(p); base=f"<div class='im {ef}' style=\"background-image:url('{u}');background-position:{pos}\"></div>"
    if ef=='tilt': base+=f"<div class='im tb' style=\"background-image:url('{u}');background-position:{pos}\"></div>"
    if ef=='gece': base+="<div class='gc'></div>"
    return base
def sayfa(s):
    kk=''.join(f"<article><div class='kr'>{img(p,pos,ef)}<b class='et'>{e}</b></div><p class='sn'><time>{t}</time>{html.escape(g)}</p><p class='sz'>{html.escape(z)}</p></article>" for p,pos,ef,e,t,g,z in s['k'])
    return f"""<meta charset=utf8><style>{face()}*{{box-sizing:border-box;margin:0}}body{{width:2400px;background:{s['zemin']};color:{s['yazi']};font-family:Ar,sans-serif;padding:0 0 70px}}
.hero{{position:relative;height:900px;overflow:hidden}}.im{{position:absolute;inset:0;background-size:cover;filter:contrast(1.05) saturate(1.02)}}.tilt{{filter:saturate(1.55) contrast(1.15) brightness(1.04)}}.tb{{filter:blur(5px) saturate(1.55) contrast(1.15) brightness(1.04);inset:-12px;-webkit-mask-image:linear-gradient(#000 12%,transparent 36%,transparent 60%,#000 84%)}}
.gece{{filter:brightness(.62) saturate(.5) contrast(1.15)}}.gc{{position:absolute;inset:0;background:radial-gradient(circle at 45% 50%,rgba(255,214,130,.85) 0,rgba(255,190,90,.28) 5%,transparent 19%),linear-gradient(rgba(16,34,88,.58),rgba(10,20,56,.5))}}
.hero:after{{content:'';position:absolute;inset:0;background:linear-gradient(90deg,{s['zemin']} 0,{s['zemin']} 31%,{s['zemin']}d8 41%,{s['zemin']}00 66%),linear-gradient(0deg,{s['zemin']} 0,{s['zemin']}00 26%)}}
.hero .im{{left:30%;}}.bs{{position:absolute;z-index:2;left:90px;top:84px;width:1020px}}.no{{font-weight:600;font-size:34px;color:{s['vurgu']}}}h1{{font-stretch:72%;font-weight:800;font-size:{230 if len(s['ad'])<8 else 188}px;line-height:1.04;margin:24px 0 18px -6px;letter-spacing:-.01em}}.alt{{font-family:Sp;font-style:italic;font-weight:500;font-size:50px;line-height:1.2;margin-bottom:34px}}.fk{{font-size:32px;line-height:1.46;font-weight:430;max-width:800px}}
.bl{{display:grid;grid-template-columns:1fr 1.25fr 1.5fr;gap:60px;padding:14px 90px 52px}}.bl div span{{display:block;font-size:25px;font-weight:600;color:{s['vurgu']};margin-bottom:6px}}.bl div{{font-size:35px;font-weight:560;line-height:1.3}}
.gr{{display:grid;grid-template-columns:repeat(4,1fr);gap:44px 30px;padding:0 90px}}.kr{{position:relative;aspect-ratio:16/9;overflow:hidden;border-radius:6px;background:#000}}.et{{position:absolute;right:12px;bottom:12px;background:rgba(0,0,0,.66);color:#fff;font-size:19px;font-weight:650;padding:5px 12px;border-radius:4px}}
.sn{{font-size:27px;line-height:1.36;margin-top:16px;font-weight:430}}time{{color:{s['vurgu']};font-weight:750;margin-right:12px;font-variant-numeric:tabular-nums}}.sz{{font-family:Sp;font-style:italic;font-weight:500;font-size:34px;line-height:1.26;margin-top:10px}}</style>
<div class=hero>{img(*s['hero'])}<div class=bs><p class=no>Senaryo {s['no']}</p><h1>{s['ad']}</h1><p class=alt>{s['alt']}</p><p class=fk>{html.escape(s['fikir'])}</p></div></div>
<div class=bl><div><span>Havası</span>{s['hava']}</div><div><span>Ses</span>{s['ses']}</div><div><span>Son cümle</span>{s['slogan']}</div></div><div class=gr>{kk}</div>"""
with sync_playwright() as pw:
    b=pw.chromium.launch(); pg=b.new_page(viewport={'width':2400,'height':1400})
    for s in S:
        f=F+f"pano/{s['no']}.html"; open(f,'w').write(sayfa(s)); pg.goto('file://'+f); pg.wait_for_timeout(500); print(s['no'],pg.evaluate("document.fonts.size+' '+[...document.fonts].map(f=>f.status).join()"))
        pg.screenshot(path=F+f"pano/Senaryo {s['no']} - {['','Yüksel','Hazır','İlk Traktör','Demirin Türküsü'][s['no']]}.jpg",full_page=True,type='jpeg',quality=90)
