import html; src=open("/home/claude/film/pano/pano.py").read()
from playwright.sync_api import sync_playwright
import os,re
F='/home/claude/film/'; SB=F+'sb/'; YV=F+'yv/'; MZ='/home/claude/yuksel-tarim-medya/dayi_ses/28ek/foto/'
ns={}; exec("import glob\nF='/home/claude/film/'\n"+src[src.index("ar=[p for p"):src.index("U=lambda")],ns); face=ns['face']
BAR=''.join(f"@font-face{{font-family:Bar;font-weight:800;font-style:italic;src:url('file:///home/claude/yuksel-tarim-medya/motor/assets/font/barlow-condensed-{s}-800-italic.woff2');unicode-range:{u}}}" for s,u in (('latin-ext','U+0100-02AF,U+1E00-1EFF'),('latin','U+0000-00FF,U+0131,U+2019')))
G,D3,GE='GERÇEK','3B ÇİZİM','GERÇEK + 3B'
def urun(a,b=''): return f"<div class='ur'><b>{a}</b>"+(f"<i><u>{b}</u></i>" if b else '')+"</div>"
S=[
('1','Hikâye','0:00 – 0:38','Dede, torunun boyunu her bahar kapının kenarına çizer. “Yüksel” sözü buradan gelir.',[
 (SB+'k1.jpg','50% 50%','','0:00',D3,'Kurşun kalem eski kapıya bir çizgi çeker: 3 yaş.','Dedem her bahar boyumu bu kapıya çizerdi.','Kalemin sesi','' ),
 (SB+'k2.jpg','50% 50%','','0:05',D3,'Kamera oyuncak traktörden yukarı süzülür. Çizgiler, dedenin kasketi.','“Yüksel,” derdi. “Yüksel ki tarlanın öbür ucunu göresin.”','Uzaktan kuş sesi',''),
 (SB+'tohum_v.jpg','50% 40%','','0:11',D3,'Toprağın altı. Kökten yukarı çıkarız.','Aynı bahar, toprağın altında bir tohum da beklerdi.','Derin, tok uğultu',''),
 (SB+'filiz_v.jpg','50% 50%','','0:15',D3,'Toprak çatlar, filiz güneşe çıkar.','O da yükselirdi.','Toprak çıtırtısı, ilk nota',''),
 (SB+'k6.jpg','50% 50%','','0:19',D3,'15 yaş çizgisi “Dedem” yazısının üstünde. Kaskette bir anahtar asılı.','Bir gün, dedemin çizgisini geçtim.','Müzik yavaşça girer',''),
 (SB+'k7.jpg','50% 50%','','0:24',D3,'Anahtar kilitte döner, aralıktan ışık sızar.','O gün, anahtarı bana verdi.','Kilit: çat',''),
 (SB+'k8.jpg','50% 50%','','0:28',GE,'Kapı açılır. Arkasında tarla değil, bizim saha.','Kapı açıldı…','Müzik patlar',''),
 (YV+'010.jpg','50% 50%','','0:33',G,'Kapıdan geçip makine sıralarının üstünden uçarız.','','Söz yok, yalnız müzik',"<div class='ad'>YÜKSEL TARIM<br><em>DENİZLİ</em></div>")]),
('2','Makineler','0:38 – 1:19','Sekiz makine, tek uzun cümle. Her satırda bir makine öne çıkar, müzik her birinde bir vuruş yapar.',[
 (YV+'012.jpg','50% 50%','','0:38',G,'Drone yükselir, dev saha baştan sona görünür.','Göz alabildiğine makine.','Müzik genişler',''),
 (F+'y_kalk.jpg','41% 60%','','0:43',GE,'Pulluklar toprağı silkeleyip sırayla havaya kalkar.','Toprağı çeviren…','Demir gıcırtısı, toprak',urun('PULLUK')),
 (MZ+'IMG_2076.jpg','44% 50%','','0:48',G,'Mibzer sırası boyunca kayarız, tohumlar yağar.','…tohumu eken…','Tohum şıkırtısı',urun('MİBZER','ÖZTUNÇ')),
 (YV+'026.jpg','50% 50%','','0:52',G,'Kırmızı rotovatörlerin üstünden hızlı geçiş.','…toprağı ufalayan…','Vuruş',urun('ROTOVATÖR')),
 (SB+'c_gubre.jpg','50% 50%','','0:55',GE,'Dev gübre römorku. Arkasından gübre yelpaze gibi savrulur.','…toprağı besleyen…','Dönen çark, savrulma',urun('KATI GÜBRE<br>DAĞITMA')),
 (SB+'c_silaj.jpg','50% 50%','','0:59',GE,'Silaj makinesi. Bacasından yeşil mısır fışkırır.','…mısırı biçen…','Bıçak sesi',urun('SİLAJ<br>MAKİNESİ')),
 (SB+'c_ls.jpg','50% 50%','','1:03',G,'Mavi LS traktörler sırayla farlarını yakar.','…yükü çeken…','Motor çalışır',urun('TRAKTÖR','LS TRACTOR')),
 (SB+'c_iz2.jpg','50% 55%','','1:07',GE,'Saman ve mısır havada döner, kazanın içine dolar.','…sürüyü doyuran…','Hortum gibi rüzgâr',urun('YEM KARMA','İZELMAK')),
 (SB+'c_ss.jpg','50% 55%','','1:13',GE,'Damper göğe kalkar, kamera etrafında döner.','…hasadı taşıyan…','Hidrolik sesi, güm',urun('RÖMORK','SER-SED'))]),
('3','Yola çıkış ve kapanış','1:19 – 2:00','Hazır stok, hızlı teslimat, sonra yine o kapı. Film başladığı yerde biter.',[
 (SB+'c_hazir.jpg','50% 50%','','1:19',GE,'Dev harfler çakılı yarıp yerden çıkar.','Ne lazımsa, hazır.','Yer sarsıntısı',''),
 (SB+'c_ok.jpg','50% 50%','','1:25',GE,'Logodaki altın ok sahadan göğe yükselir.','','Müzik en yüksek yerinde',''),
 ('/home/claude/yuksel-tarim-medya/isletme/sevkiyat.jpg','38% 50%','','1:31',G,'Kamyonlar yüklenir, kayışlar gerilir.','Bugün yüklenir…','Zincir, kayış şaklaması',''),
 (F+'kare/c1.jpg','47% 50%','gece','1:35',G,'Dolu tır gece yola çıkar.','…gece yola çıkar…','Motor, radyoda bir türkü',''),
 (SB+'harita_v.jpg','50% 50%','','1:39',D3,'Denizli’den dört yana ışık yolları dağılır.','…nerede lazımsa…','Müzik yumuşar',"<div style='position:absolute;inset:0;background:linear-gradient(90deg,#02060c 6%,transparent 26%)'></div>"),
 (SB+'c_datca.jpg','50% 50%','','1:44',G,'Sabah. YÜKSEL yazılı kamyon Datça tabelasında.','…orada olur.','Kapı sesi, sabah kuşları',''),
 (SB+'k22.jpg','50% 50%','','1:48',D3,'Aynı kapı. Eski 3 yaş çizgisinin altına yenisi çizilir.','Şimdi o kapıya ben çiziyorum.','Yine kalemin sesi',''),
 (SB+'logo.jpg','50% 50%','','1:53',D3,'Çizgi altın oka döner, logo topraktan yükselir.','Yüksel Tarım. Emek veren yükselir.','Son nota',"<div class='tel'>0543 509 19 01<br>0535 601 99 17<small>www.yukseltarimdenizli.com.tr</small></div>")])]
U=lambda p:'file://'+p.replace(' ','%20'); n=0; Z='#ece4d1'; Y='#1f2a1c'; V='#2f5a38'
CSS=f"""{face()}{BAR}*{{box-sizing:border-box;margin:0}}body{{width:2400px;background:{Z};color:{Y};font-family:Ar,sans-serif;padding:84px 90px 90px}}
header{{display:grid;grid-template-columns:auto 1fr;gap:0 70px;align-items:end;margin-bottom:60px}}h1{{font-stretch:72%;font-weight:800;font-size:150px;line-height:1;letter-spacing:-.01em}}header p{{font-family:Sp;font-style:italic;font-weight:500;font-size:44px;line-height:1.3;max-width:1250px;padding-bottom:10px}}header span{{grid-column:1/-1;font-size:32px;font-weight:600;color:{V};margin-bottom:12px}}
.gr{{display:grid;grid-template-columns:repeat(4,1fr);gap:64px 34px}}.kr{{position:relative;aspect-ratio:9/16;overflow:hidden;border-radius:10px;background:#000}}.im{{position:absolute;inset:0;background-size:cover;filter:contrast(1.04) saturate(1.04)}}
.gece{{filter:brightness(.55) saturate(.5) contrast(1.15)}}.gc{{position:absolute;inset:0;background:radial-gradient(circle at 53% 55%,rgba(255,214,130,.9) 0,rgba(255,190,90,.3) 6%,transparent 26%),linear-gradient(rgba(16,34,88,.6),rgba(10,20,56,.5))}}
.no{{position:absolute;left:16px;top:16px;width:58px;height:58px;border-radius:50%;background:{Z};color:{Y};font-weight:750;font-size:30px;display:grid;place-items:center}}.et{{position:absolute;right:16px;top:24px;background:rgba(0,0,0,.62);color:#fff;font-size:21px;font-weight:650;padding:6px 13px;border-radius:5px}}
.sn{{font-size:29px;line-height:1.38;margin-top:20px;font-weight:430}}time{{color:{V};font-weight:750;margin-right:12px;font-variant-numeric:tabular-nums}}.sz{{font-family:Sp;font-style:italic;font-weight:500;font-size:39px;line-height:1.24;margin-top:12px}}.ss{{font-size:25px;margin-top:12px;color:#6b664f;font-weight:480}}
.ur{{position:absolute;left:0;right:0;bottom:0;padding:190px 0 62px;text-align:center;font-family:Bar;font-style:italic;font-weight:800;background:linear-gradient(transparent,rgba(6,32,18,.88) 62%)}}.ur b{{display:block;font-size:112px;line-height:1.05;color:#fff;letter-spacing:-1px}}.ur i{{display:inline-block;background:#ffcb2e;transform:skewX(-12deg);padding:0 26px 6px;margin-top:8px}}.ur u{{display:block;text-decoration:none;transform:skewX(12deg);font-size:56px;color:#0f4527;line-height:1.2}}
.dar{{width:1860px!important}}.dar .gr{{grid-template-columns:repeat(3,1fr)}}.dar .ur b{{white-space:nowrap}}.ur b:has(br){{font-size:92px;line-height:.98}}.ad{{position:absolute;left:0;right:0;top:130px;text-align:center;font-family:Bar;font-style:italic;font-weight:800;font-size:96px;line-height:1.02;color:#fff;text-shadow:0 4px 20px rgba(0,20,50,.6)}}.ad em{{font-size:72px;color:#ffcb2e}}
.tel{{position:absolute;left:0;right:0;bottom:44px;text-align:center;font-family:Bar;font-style:italic;font-weight:800;font-size:66px;line-height:1.12;color:#ffcb2e}}.tel small{{display:block;font-size:37px;color:#fff;margin-top:8px}}"""
with sync_playwright() as p:
    b=p.chromium.launch()
    for no,ad,sure,al,K in S:
        kk=''
        for im,pos,ef,t,e,g,z,ses,ek in K:
            n+=1; kk+=f"<article><div class='kr'><div class='im {ef}' style=\"background-image:url('{U(im)}');background-position:{pos}\"></div>{'<div class=gc></div>' if ef else ''}{ek}<b class='no'>{n}</b><b class='et'>{e}</b></div><p class='sn'><time>{t}</time>{html.escape(g)}</p>"+(f"<p class='sz'>{html.escape(z)}</p>" if z else '')+f"<p class='ss'>Ses: {html.escape(ses)}</p></article>"
        h=f"<meta charset=utf8><style>{CSS}</style><body class='{'dar' if len(K)==9 else ''}'><header><span>YÜKSEL · reklam filmi, 2 dakika, dikey · {sure}</span><h1>{ad}</h1><p>{al}</p></header><div class='gr'>{kk}</div>"
        open('s.html','w').write(h); pg=b.new_page(viewport={'width':1860 if len(K)==9 else 2400,'height':1200}); pg.goto('file://'+SB+'s.html'); pg.wait_for_timeout(900); pg.screenshot(path=f'/mnt/user-data/outputs/Storyboard {no} - {ad}.jpg',type='jpeg',quality=90,full_page=True); pg.close()
