import json,subprocess
B='/tmp/is/ref/'
def pad(k,a):  # kirpmadan 4:3 kart (bulanik dolgu)
    s=f'{B}{k}/{a}.jpg'; o=f'{B}{k}/p_{a}.jpg'
    subprocess.run(['convert',s,'-resize','1200x900^','-gravity','center','-extent','1200x900','-blur','0x26','-modulate','75','(',s,'-resize','1200x900',')','-gravity','center','-composite','-quality','93',o],check=True); return o
V={
 'selim-ozkul':(['ref_0','ref_2','ref_1'],"MUTLU MÜŞTERİMİZ · ACIPAYAM","12 saat dolmadan [teslim!]",84,"Selim Özkul","Denizli / Acıpayam",["Yüksel Tarım ile ilk alışverişimizde siparişimizi verdikten sonra, daha 12 saat dolmadan römorkumuzu adresimize teslim ettiler.","İşimizin aksamasına ve zaman kaybetmemize fırsat vermediler."],'deste'),
 'mustafa-baytekin':(['ref_0','ref_2','ref_1'],"MUTLU MÜŞTERİMİZ · ANTALYA","Mibzeri [Elmalı'ya] götürdük",80,"Mustafa Baytekin","Antalya / Elmalı",["Ekim zamanı düzgün iş yapan, tohumu boşa harcamayan bir mibzer olsun istedim; Bozkurt hububat ekim mibzeri bu açıdan içime sindi.","Tohumu daha düzenli bırakıyor, işimizi de hızlandırıyor."],'polaroid'),
 'merdan-annayev':(['ref_0','ref_2'],"MUTLU MÜŞTERİMİZ · TÜRKMENİSTAN","Ta [Türkmenistan'a] gitti!",88,"Merdan Annayev","Marı / Türkmenistan",["Yüksel Tarım’dan SMS çekirdek patozunu aldık, makine Türkmenistan’a kadar geldi çok şükür.","Çalışması güzel, çekirdeği temiz çıkarıyor, bizim işe uygun oldu."],'deste'),
 'kadir-akekmek':(['ref_1','ref_3','ref_2','ref_0','ref_4'],"MUTLU MÜŞTERİMİZ · ISPARTA","Aynı anda [3 römork] aldı!",84,"Kadir Akekmek","Isparta",["İşimiz yoğun olunca tek römorkla yetişmek zor oluyordu, biz de işi kökten çözelim dedik ve aynı anda 3 römork aldık.","Üçü de sağlamlığıyla, kasasıyla tam istediğimiz gibi oldu."],'deste'),
 'buhara-hayvancilik-sakir-dukan':(['ref_3','ref_1','ref_0','ref_2'],"MUTLU MÜŞTERİMİZ · DENİZLİ","“Yeşil olsun, [yine İzelmak]”",78,"Buhara Hayvancılık - Şakir Dukan","Denizli / Merkezefendi",["İşletme büyüdükçe makine de büyüyor, artık üçüncü yem karma makinemizi alacak noktaya geldik."],'polaroid'),
 'mehmet-cosar':(['ref_2','ref_1','ref_0'],"MUTLU MÜŞTERİMİZ · MUĞLA","Bir tanker [yetmedi!]",100,"Mehmet Coşar","Muğla / Datça",["Datça Mesudiye’de su işi önemli, tek tanker yetmeyince işi sağlama alıp iki tane birden aldık."],'deste'),
}
for k,(f,kick,title,fs,ad,yer,soz,stil) in V.items():
    p=f'{B}{k}/config.json'; c=json.load(open(p)); r=c['referans']
    y=r['yorum'].replace('“','').replace('”','')
    for s in soz: assert s in y,(k,s)
    P=[pad(k,x) for x in f]
    g={"type":"galeri","stil":stil,"anlik":True,"bg":P[0],"bulanik":14,"parlak":.6,"kartlar":P if len(P)>2 else P+P[:1],"kicker":kick,"title":title,"fs":fs,"chips":["★★★★★",ad],"perks":["Kredi kartına taksit","Takas imkânı"],"dur":165,"kart_w":900,"kart_h":675,"kart_y":955}
    if stil=="polaroid": g.update(kart_h=675,kart_y=960,alt_y=1370,aralik=30)
    c['scenes']=[g,{"type":"quote","image":P[1] if len(P)>1 else P[0],"who":ad,"where":f"{yer} · {r['urun']}","sentences":soz,"dur":185},{"type":"outro","cta":"Siz de ailemize katılın","dur":95}]; c['kapak']=None
    json.dump(c,open(p,'w'),ensure_ascii=False,indent=1)
