# "YÜKSEL" reklam filmi – notlar (2:00, hep dikey, "Emek veren yükselir")
**Durum (01.01.2027 17:25):** 2 dakikalık film TAMAM (1080x1920), kullanıcıya gönderildi; onun ve patronun (Ahmet Bey) görüşü bekleniyor. Onay gelmeden paylaşılmaz.

## Kullanıcı kararları
- Altyazı YOK, anlatıcı sesi var (torun ağzından); dedenin sözünü dede sesi söyler. Cümleler hikâyenin ağzından olmalı, araya reklam cümlesi girmez.
- Logo: beyaz zemin/kontur YOK; kabartmalı, arkası boş logo.
- Ser-Sed'de büyük tandem römork kullanılır.
- Beton harfler ve yerden fırlayan ok yok ("fazla robotsal"); kalem yazar, yazı filizlenir, başak büyür, logodaki başak ve oka döner.
- **Drone videosunun orijinali YOK; eldeki 720p video kullanılacak.** Son halde yükseltme/keskinleştirme bizde.
- **İzelmak ve Ser-Sed fotoğraflarındaki "sahibinden" filigranını biz temizleyeceğiz** (kendi ürün fotoğrafları; asılları yok).

## Son halde düzeltilecekler
- Başak çıkarken saçılan toprak "bekletilmez" yazısını kapatmasın; altın daha metal dursun.
- Sahne çizimleri tam kalite, kullanıcının MacBook'unda (Blender açık olmalı).

## Cevap beklenen
- Ses tonu, müzik yüksekliği, hız; başa 2 saniyelik makine görüntüsü konsun mu; anlatıcı sesi kalsın mı.

## Son hal (31.12.2026'da başladı) – sahne sahne
- Çizim: kullanıcının Mac'i, Blender 5.3.1 (`reklam-filmi-2027/is/<sahne>/`, kare kare, kaldığı yerden devam eder; 1080x1920, 80 örnek ≈ 29 sn/kare). Biten sahneler `reklam-filmi-2027/sahneler/`.
- **1 Açılış (0-5 sn) BİTTİ:** `film/final/acilis/acilis.py` + `acilis_yazi.py` + `ses1.py`; kullanıcıya gönderildi, onay bekliyor. Renk: hafif S eğrisi, sıcak, vignette PI/11.
- Kalan çizimler: dede sözü (5-11), tohum/filiz (11-19), 15 yaş ve anahtar (19-28), kapı açılışı (28-33), kalem yazısı + başak (79-92), yeni çizgi (108-113).
- **2 Yüksel evladım (5-11 sn) ÇİZİLDİ (01.01.2027), onay bekliyor:** `film/final/dede/` (bulutta 2 büyük resim: güneşli/güneşsiz; dede ve torun gölgesi `golge.py` ile canlandırılır) + `ses2.py`. Kasket bu sahnede dedenin başında; 15 yaş sahnesinde çivide asılı.
- **Gölge/insan çiziminde anatomi:** kol omuzdan (göğüs hizası) çıkar, dirsek aşağı bükülür, boyun ayrı görünür (kullanıcı uyarısı 01.01.2027: "kolu boynundan çıkmış", "düzgün yap"). Göndermeden önce gövde/kol/el yakından kontrol edilir.
- **Kullanıcı kararı (31.12):** MacBook Air M1 (fansız, şahsi cihaz) ısınıyor; kullanıcı "başla" demeden Mac'te çizim yok. Duran sahneler bulutta büyük resim + canlandırma; yalnız filiz, kapı, kalem yazısı ve başak kare kare (720p, 15-20 dk'lık parçalar, kare arası mola).
- **2. sahne onaylandı** (kullanıcı 01.01.2027 "iyi iyi devam et"). Öncelik: çizimin güzel ve doğru olması; 720p de olur, acele yok.
- **3 Tohum ve filiz (11-19 sn) ÇİZİLDİ (01.01.2027), kullanıcı "güzel kanka" dedi:** `film/final/tohum/` (sahne.py kesit + kök/filiz, filiz.py yüzeyde büyüme, comp.py birleştirme + gün doğumu) + `ses34.py`. Hepsi bulutta. Birleşik dosya: "Film - biten kısım.mp4" (birlestir.sh; her sahnede uzar).
- **5 Büyüyen çizgi (19-24 sn) + 6 Anahtar/kilit (24-28 sn) ÇİZİLDİ (01.01.2027), kullanıcıya gönderildi:** `film/final/cizgi/`, `film/final/kilit/`, `ses56.py`.
- **7 Kapı açılır, sahaya çıkılır (28-33 sn):** `film/final/kapi/` (sahne.py kapı kareleri, comp.py drone videosu + kapıdan geçiş), `ses7.py`. BİTTİ (01.01.2027). Drone videosunun temiz aralığı kare 416-668; kapı aralanırken hızlanır, sonra gerçek hızda (ara kare üretme, pulluklar hayaletleniyor).
- **8 Saha + logo (33-38 sn) BİTTİ (01.01.2027):** `film/final/saha/saha.py` + `ses8.py`; logo kareleri `logo5/seffaf.py -- 1060 24 dn2 0..100`.
- **Filigransız ürün fotoğrafları hazır (01.01.2027):** `film/foto/` (Ser-Sed tandem ta_18, İzelmak iz8t_1, katı gübre gb10_1; 800x600, filmde kullanılmadan önce büyütme/netleştirme gerekir). Köşedeki ilan no + küçük logo kadraj dışında bırakılacak.
- **Silaj ve yem karma (kullanıcı isteği 01.01.2027 14:10: "ucundan ve yem karmaya düşen samanları düzgün çiz"):** dönen noktalar/hortum YOK. Silaj: bacadan yoğun, ince kıyılmış yeşil mısır akışı (`film/final/silaj/silaj.py`). Yem karma: yukarıdan tutam tutam dökülen saman telleri, ön kenarın arkasında kazana iner (`film/final/izel/izel.py`). 9 sn'lik deneme gönderildi, onay bekliyor.
- **Müzik (kullanıcı 01.01.2027 15:16):** kapı açılıp sahaya girerken ilk kaba videodaki heyecanlı ritim isteniyor; `film/final/muzik.py` (26,4'te yükseliş, 29'da vuruş, 79'a kadar sürer). Değiştirme.
- **Silaj ve yem karma ONAYLANDI** ("mükemmel olmuş"). Ürün listesine itiraz yok; makineler kaba videodaki sırayla yapılır.
- **9-17 Makineler (38-79 sn) ÇİZİLDİ (01.01.2027), onay bekliyor:** `film/final/mak/makfilm.py` (sıra, yazılar, kesme vuruşu), `pulluk.py` (mavi pulluklar toprağı silkeleyip havalanır), `digerleri.py` (mibzerde buğday yağmuru, katı gübre, tandem römork), `sprite.py` (Blender'da çizilmiş buğday tanesi ve kesek), `ses9.py`. Traktörde 2 sn saha videosu (kullanıcının klasöründeki 1080p "tanıtımvideo") + 2 sn LS MT3.60 tarla fotoğrafı. Kaynak klasöründe sevkiyat sahneleri için çok iyi görüntü var: `sersed/Dikey.mp4` (sarı tır, üstünde Ser-Sed ve katı gübre römorkları; plakaya dikkat).
- Kalan: 79-92 kalem yazısı + başak, 92-108 sevkiyat, 108-113 yeni çizgi, 113-120 logo.
- **18 Kalem yazısı + başak (79-92):** `film/final/basak/` (yaz1080.py, basak.py 113 kare, bas.py). Başağın kökü yazının ÜSTÜNDEKİ boş toprakta, yazıyı kapatmaz.
- **19-22 Sevkiyat (92-108):** `film/final/sevk/sevk.py`: `sersed/Dikey.mp4` 9-13. sn (yüklü tır; plaka yeşil yazı alanının altında kalır), `çakmak treyler son.mp4` 0-4. sn geceye çevrildi, Türkiye kabartması (harita.py), Datça fotoğrafı.
- **23 Kapanış (108-113):** `film/final/yeni/kapanis.py`: dede sahnesinin aynı duvarı; kasket artık torunun başında, kendi çocuğuna yeni "3 yaş" çizgisini çeker. **24 Logo (113-120):** `film/final/son/son.py`.
- Sesler `ses10.py`, müzik `muzik.py` (bütün film), birleştirme `bash birlestir.sh 120`.
