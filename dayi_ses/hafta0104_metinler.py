"""#33-#37 açıklama metinleri -> hafta0104_metinler.json (fb, tt, ig, başlıklar). yorum linkleri Chrome'da denenmeden doldurulmaz."""
import json, os
D = {
"33": dict(rec="dayi-33-ciplak-ortulu", tarih="2027-01-04", ad="ciplak-ortulu", baslik="Kışın tarlandan ne kaçıyor?", ilk="Sen evde otururken oluyor 👇",
 govde='''👴 Hasan Dayı: "Tarlayı sürdüm, tek sap bırakmadım; tertemiz!"
👨‍🔧 Ahmet Usta: "Dayı, sen ocakta gömleksiz dışarı çıkar mısın?"

🌧️ 1. Yağmur çıplak toprağı döver, dağıtır; su içine gireceğine üstünden akar gider.
🔬 2. Ölçmüşler: Eğimli toprağın %40'ı samanla örtülünce giden toprak %68, akıp giden su %43 azalmış.
🌱 3. İki türlü örtü var: Sapı üstünde bırak ya da güzden fiğ, yulaf gibi örtü bitkisi ek.
⚠️ 4. Kurak yerde dikkat: Örtü bitkisi de su içer, sonraki ekine kalan suyu yarıya kadar düşürebilir. Ekmeden önce ilçe tarıma danış.
✅ Bu yıl hasattan sonra sapı yakma; parçala, tarlada bırak.''',
 urun="🚜 Fortis Ares Mini çizeller: merdaneli ve merdanesiz. Fiyat için arayın.", soru="Sizin tarla şu an çıplak mı, örtülü mü? Yorumlara yazın!",
 kaynak="Atatürk Üniversitesi Ziraat Fakültesi Dergisi 2011 (Aksakal) · Ankara Üniversitesi · Tarım ve Orman Bakanlığı", tag="#dayısoruyor #toprakişleme #anız #örtübitkisi #çizel #çiftçi #tarım #denizli #yükseltarım", etiket=["Yüksel Tarım","Denizli","örtü bitkisi","anız","erozyon","çizel","Dayı Soruyor"]),
"34": dict(rec="dayi-34-ilaclama-saati", tarih="2027-01-05", ad="ilaclama-saati", baslik="İlacı attın, ot neden ölmedi?", ilk="Suç ilaçta olmayabilir 👇",
 govde='''👴 Hasan Dayı: "Mısırda ota ilaç attım; ot ölmedi, bir de boy attı evladım!"
👨‍🔧 Ahmet Usta: "Dayı, ilacı saat kaçta attın?"

🌡️ 1. Serinlik: Aydın'daki üniversite denemesinde aynı ilaç, aynı doz sirken otunda serinde %98, sıcakta %33'e kadar düşen etki göstermiş.
💨 2. Rüzgâr: Sakin havada at. İnce dallar durmadan sallanıyorsa makineyi hiç çalıştırma.
🌧️ 3. Yağmur ve soğuk: Ot ilacından sonraki 6 saatte yağarsa etkisi düşebilir. Donda atma, etiketine uy.
🐝 4. Arı: Yönetmeliğe göre ilaçlama akşamüzeri, arı uçmazken yapılır; 10 gün önce muhtara ve ilçe tarıma haber verilir.''',
 urun="🚜 LS traktörler: küçüğünden büyüğüne, tüm modeller için arayın.", soru="Siz ilacı günün hangi saatinde atıyorsunuz? Yorumlara yazın!",
 kaynak="Adnan Menderes Üniversitesi 2010 (Kır, Doğan) · Arıcılık Yönetmeliği, Resmî Gazete 23.05.2024 / 32554 · Rutgers Üniversitesi", tag="#dayısoruyor #ilaçlama #yabancıot #mısır #arıcılık #çiftçi #tarım #denizli #yükseltarım", etiket=["Yüksel Tarım","Denizli","ilaçlama","yabancı ot","mısır","arı","Dayı Soruyor"]),
"35": dict(rec="dayi-35-nadas-nohut", tarih="2027-01-06", ad="nadas-nohut", baslik="Tarlan bir yıl boş mu yatacak?", ilk="Boş yatmanın da bir bedeli var 👇",
 govde='''👴 Hasan Dayı: "Tarla yoruldu; nadasa bırakıyorum, yatsın dinlensin!"
👨‍🔧 Ahmet Usta: "Dayı, tarla yatar da cebin de onunla beraber yatar!"

💧 1. Su hesabı: Araştırmaya göre nadasta yılın yağışının ancak %11-23'ü toprakta birikiyor.
🌾 2. Buğday hesabı: Ankara'daki kıraç denemede buğday nadastan sonra 167, nohuttan sonra 160 kg/da. Üstüne nohut da cebe!
💰 3. Destek hesabı (2027): Nadasa dekara 133 TL, nohuda 1.326 TL. İlçen destek listesinde olmalı; Denizli'nin 19 ilçesinden 15'i listede.
⚠️ Yağışı az, toprağı sığ yerde nadas hâlâ sigortandır. Yağışın yetiyorsa nohut ek; antraknoza dayanıklı çeşit seç, ilkbaharda geciktirme.''',
 urun="🚜 Fortis bağımsız goble diskaro: 16'lı 135.000 TL · 18'li 195.000 TL", soru="Siz bu yıl nadas mı diyorsunuz, nohut mu? Yorumlara yazın!",
 kaynak="Resmî Gazete 08.09.2026 / 33364 · Ankara Üniversitesi (Aras) · TARM Dergisi 1998, 1999", tag="#dayısoruyor #nohut #nadas #buğday #tarımdestekleri #çiftçi #tarım #denizli #yükseltarım", etiket=["Yüksel Tarım","Denizli","nohut","nadas","buğday","tarım destekleri","Dayı Soruyor"]),
"36": dict(rec="dayi-36-ust-gubre", tarih="2027-01-07", ad="ust-gubre", baslik="Attığın gübre havaya mı uçuyor?", ilk="Torbanın parası nereye gidiyor? 👇",
 govde='''👴 Hasan Dayı: "Üreyi attım, hava da mis gibi güneşli! Buğday bayram eder, değil mi?"
👨‍🔧 Ahmet Usta: "Dayı, bayramı buğday değil, bulutlar eder!"

📅 1. Takvim: Resmî Gazete'deki tabloda kışlık ekinde 1 Aralık - 15 Ocak arası kimyasal gübre için uygun olmayan dönem. Nitrata hassas bölgede kural daha sıkı; mahalleni ilçe tarıma sor.
🌧️ 2. Yağmur: Üst gübreden sonra 1-2 gün içinde yağarsa bitki gübrenin %96'sını alıyor (Adana İl Tarım). Üreyi toprağa indirmek için 6-10 mm yağmur lazım.
🌡️ 3. Sıcaklık: 15 derecede 5 günde kayıp %7'nin altında, 25 derecede %40'ı buluyor. Kireçli toprakta daha da artar.
❄️ 4. Donmuş, karlı ya da su basmış toprağa gübre atma; sular alıp dereye götürür.
🧪 Miktarını toprak analizi söyler.''',
 urun="🚜 Katı gübre dağıtma römorkları: 6 m³ 435.000 TL · 10 ton 625.000 TL", soru="Siz gübreyi takvime mi, buluta mı bakıp atıyorsunuz? Yorumlara yazın!",
 kaynak="Resmî Gazete 12.10.2025 / 33045 · Adana İl Tarım ve Orman Müdürlüğü · Manitoba Tarım Bakanlığı (Kanada)", tag="#dayısoruyor #gübre #üre #buğday #üstgübre #çiftçi #tarım #denizli #yükseltarım", etiket=["Yüksel Tarım","Denizli","üst gübre","üre","buğday","gübreleme","Dayı Soruyor"]),
"37": dict(rec="dayi-37-yagmur-defteri", tarih="2027-01-08", ad="yagmur-defteri", baslik="Yağdı sandın, yetti mi?", ilk="Hasan Dayı bu sefer ölçtü 👇",
 govde='''👨‍🔧 Ahmet Usta: "Dayı gözün aydın; dün gece epey yağdı!"
👴 Hasan Dayı: "Epey değil evladım, dört milimetre!"

📒 Dayı tarlaya yağış ölçer koymuş, her sabah 07:00'de deftere yazıyor:
💧 1. 1 mm yağmur = dönüme 1 ton su. Ama Denizli'ye ocakta ortalama 90 mm'ye yakın yağış düşer; 4 mm devede kulak!
⚪ 2. 4 mm üreyi toprağa indirmeye yetmez. 15 Ocak geçsin, 10 mm'lik yağmuru bekle.
🌾 3. Buğday suyu en çok sapa kalkarken, başaklanırken ve süt olumunda ister. Suyun azsa tek sulamayı başaklanmanın başında yap.
📍 Ölçeri açık yere koy; ağacın, damın altına koyma.''',
 urun="🚜 Hububat ekim mibzerleri (12-14-16-18-20-22'lik): 158.000 TL'den başlayan fiyatlarla", soru="Sizin oraya son yağmurda kaç milimetre düştü? Yorumlara yazın!",
 kaynak="Meteoroloji Genel Müdürlüğü · Adana İl Tarım ve Orman Müdürlüğü · Manitoba Tarım Bakanlığı (Kanada)", tag="#dayısoruyor #yağmur #buğday #sulama #mibzer #çiftçi #tarım #denizli #yükseltarım", etiket=["Yüksel Tarım","Denizli","yağış ölçer","buğday","sulama","mibzer","Dayı Soruyor"]),
}
KOSUL = "💳 5 yıl kredi ve kredi kartına taksit imkânı · 🔄 Takas imkânı"
for n, d in D.items():
    d["saat"] = "18:00"; d["dosya"] = f'{d["tarih"]}_1800_dayi-soruyor-{n}-{d["ad"]}'
    for k, kisi in (("fb", "👤 Ahmet Yüksel: facebook.com/ahmet.yuksell.9\n"), ("tt", "👤 @AHMeT_YUKSeL_20\n"), ("ig", "")):
        d[k] = f'''🎙️ DAYI SORUYOR #{n} | {d["baslik"]}
{d["ilk"]}

{d["govde"]}

{d["urun"]}
{KOSUL}

📌 Kaydet, lazım olur.
📤 Çiftçi komşuna da gönder.
💬 {d["soru"]}
🔔 Serinin devamı için takip edin.

📍 Yüksel Tarım Denizli
🌐 www.yukseltarimdenizli.com.tr
📞 0543 509 19 01 · 0535 601 99 17
{kisi}
📚 Kaynak: {d["kaynak"]}

{d["tag"]}'''
        assert len(d[k]) < 2200, (n, k, len(d[k]))
    d["tt_baslik"] = f'Dayı Soruyor #{n}: {d["baslik"]}'; d["yt_baslik"] = f'{d["baslik"]} | Dayı Soruyor #{n} | Yüksel Tarım #shorts'
    assert len(d["tt_baslik"]) <= 90 and len(d["yt_baslik"]) <= 100
    print(n, len(d["fb"]), len(d["ig"]))
json.dump(D, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "hafta0104_metinler.json"), "w"), ensure_ascii=False, indent=1)
