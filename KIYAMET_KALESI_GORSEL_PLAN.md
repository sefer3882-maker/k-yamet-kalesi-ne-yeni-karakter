# Kıyamet Kalesi: görsel geliştirme planı

Bu dosya, oyunun görselliğini geliştirmek için Claude ile yapılan konuşmanın özetidir. Oyunu bundan sonra Code'da geliştiriyoruz.

## Oyun hakkında
- Ortaçağ temalı, Vampire Survivors benzeri zombi hayatta kalma oyunu. Ortaçağ havası hep korunacak.
- Tek HTML dosyası, 2D canvas. İncelenen sürüm: 2.0 (`SURUM` sabiti).
- Yayındaki sürüm: https://claude.ai/artifact/PUpUdkcdudP5rBwEC8R721
- Hedef: Google Play ve App Store. Telefonda akıcı çalışmalı.
- Bilgisayar: Windows.

## Kurallar
- Oynanışa, dengeye ve kayıt sistemine (`kk-pazar`, `kk-ayar`, `kk-oyun`) dokunma. Yalnızca görselliği değiştir.
- Çarpışma boyutlarını değiştirme.
- Her adımdan önce Git ile yedek al.
- Adımları tek tek yap. Her adımın sonunda oyunu çalıştır, ekran görüntüsü göster ve onay bekle.
- Hareketsiz çizimleri önbelleğe al (ayrı bir canvas'a bir kez çiz, sonra `drawImage` kullan). Ekranda 150'den fazla düşman olabiliyor.
- Yayındaki sürümü onay almadan değiştirme.

## Koddaki mevcut durum
- `fig()`: kahramanları ve insan biçimli düşmanları `kutu()` ve `dot()` ile çiziyor. Yön dönüşü ve gölge yok.
- `AKS`: bazı kahramanların aksesuarları.
- `yaratik()` ve `canavar()`: düşmanlar ve bosslar. Dört ayaklılar zaten oyuncuya doğru dönüyor.
- `yoldasFig()`: yoldaşlar.
- `nesne()`: ağaç, kaya, mezar, fıçı gibi nesneler. Bunların gölgesi var.
- `draw()`: zemin düz renk ve küçük kareler. Nesneler karakterlerden önce çiziliyor, bu yüzden hiçbir şeyin arkasına geçilemiyor. Kenarlarda karartma var, ışık sistemi yok.
- Emoji olarak çizilenler: haritanın ortasındaki kale (`HR[mi].ev`), sandıklar, yerdeki eşyalar, boss tacı, kuyu, sunak, kamp, hazine.

## 1. aşama: Blender'sız
1. **Karakterler:** Oyuncu, düşman ve yoldaşların altına gölge. Gittikleri yöne dönsünler. Koyu dış çizgi.
2. **Derinlik:** Nesneleri ve karakterleri y konumuna göre sıralayıp çiz. Ağaç, kaya ve evlerin arkasından geçilebilsin.
3. **Zemin:** Haritaya göre çimen, taş ve çatlak dokusu. Yol kenarları doğal görünsün. Zemin biraz koyu ve soluk, düşmanlar daha canlı olsun.
4. **Emoji yerine çizim:** Önce kale ve sandık, sonra eşyalar ve haritadaki yerler.
5. **Işık ve hava:** Oyuncunun çevresinde meşale ışığı. Haritaya göre sis, kar veya kül. Ayarlara "Efektler: Az / Çok" seçeneği.

## 2. aşama: Blender ile
Blender'ı MCP ile bağla. Modeli Blender'da yap, resmini şeffaf arka planlı PNG olarak al ve koddaki çizimin yerine koy. Önce yalnızca Şövalye denenecek. Tarz beğenilirse sıra şöyle:
kale, 3 başlangıç kahramanı, bosslar, normal düşmanlar, ağaç ve kayalar.

## Sonrası için fikirler (henüz onaylanmadı, önce sor)
- Kale dakikalar geçtikçe çatlasın ve yansın.
- Silah evrimleşince karakterin elindeki silah da değişsin.
- Boss gelirken bir saniyelik yakınlaşma ve kararma.
- Zombiler ölünce yere yığılsın.
- Her haritaya ayrı renk havası: mezarlık mor ve sisli, Ejder Dağı kızıl ve küllü.

## Durum (6.7)
- 1. aşama bitti: karakterler, derinlik, zemin, emoji yerine çizim, ışık ve hava.
- Ek olarak yapıldı: yeni ana ekran, hissedilen güçler, pazar fiyatları, zorluk ayarı.
- 3.0: zombiler yere yığılıyor, boss girişi, evrimleşen silah elde görünüyor.
- 3.1: zayıf kahramanlar güçlendi (Okçu, Büyücü, Suikastçı, İmam, Yeniçeri, Gece Bekçisi), Pehlivan biraz azaldı.
- 3.2: kale dakikalar geçtikçe çatlıyor ve yanıyor.
- 3.3: her haritanın kendi renk havası var; menü ve oyun içi emojiler çizime döndü.
- 6.7: Lanetli Mezarlık (blender/mezarlik.py): mor zemin ve taş yol, haç mezar, tabut, mumlar, ametist kaya, kuru ağaç; Dirilen İskelet, Hortlak, Mezar Kazıcı, Ölü Çağıran, Lahit Rahibi, Veba Doktoru, Vampir, Kara Okçu, yarasa. Kalan: haritanın iki bossu.
- 6.6: Diğer 8 haritanın yapısı Blender modeli (blender/kaleler.py): kilise, orman kulübesi, buz kulesi, çöl tapınağı, terk edilmiş ev, bataklık evi, kral kalesi, yanardağ. Her birinin kendi çatlak, gedik ve alev yerleri var (KHB).
- 6.5: Ana ekran sahnesi Blender'da (`ana.py <klasör> <A|B|C> örnek genişlik [suru]`: A kızıl ay, B gece, C şafak; anahtarlar `sahneA..C`, `suruA..C`). Her açılışta sıradaki hava gelir (`kk-hava`, `sahS`), yalnız onun resmi açılır. Gök, ay, dağ, kuş ve öndeki zombiler canvas (`SAHR`, `sahneYap`, `sahneCiz`). Yeni `vitrin()` (Savaşa hazırlan, günlük), kahraman paneli `.kpan`, harita kartı `.hrt`, menü arkası `--arka`.
- 6.4: 65 simge Blender modeli (`simge.py <klasör> hepsi oyun`, sonra `simgeduzelt.py <klasör> <hedef>`, `paket.py sim3=<hedef>/#.png`; sıra `SIM3` ile `TUM` aynı olmalı). Seviye kartı, pazar, yadigâr, koleksiyon ve rehberde büyük simge kutusu (`buyukSim`, `hepBuyuk`). Sol alttaki silah yuvaları büyüdü.
- 6.3: 11 yoldaş, Ruh Çağıran iskeleti ve Avcı kurdu (`yoldas.py <klasör> koy,mez,... oyun`, anahtarlar `y_k0..y_k8, y_sifa, y_nisan, y_isk, y_kurt`). Alt satır: yoldaşta eli boş esir, iskelette evrimli hâl. Balıkçı ağı (`agCiz`) yenilendi, Oduncu artık balta atar gibi görünür. Sırada: ikinci harita, Kıyamet Lordu.
- 6.2: Uçan silahlar (`silah.py <klasör> sA,sB oyun`, `paket.py sil_okA=<klasör>/okA.png ...`): A normal, B silah evrimleşince. Kan damlaları yuvarlak ve parlak (`damlaAl`), düşman mermileri parlak küre (`korAl`), iksir gölü, şok halkası ve vuruş tozu yenilendi. Hasar ve çarpışma ölçüleri aynı.
- 6.1: Rahibe, Cellat, Gece Bekçisi, Pehlivan, Ozan, Ruh Çağıran (`altili.py <klasör> rah,cel,bek,peh,oza,ruh oyun`). **Bütün kahramanlar Blender modeliyle.** Kara Şövalye bossuna üç dişli mızrak hücumu (`SAL.mizrak`: .85 sn kızıl çizgi, sonra atlayış; canı yarının altındayken iki kez). Sıradaki eski çizimler: uçan silahlar ve efektler, yardımcı iskeletler, yoldaşlar, öteki haritalar.
- 6.0: Kara Şövalye = ölüm şövalyesi, hem kamp bossu hem kahraman (`kara.py <klasör> karA oyun`, vuruş karesi bossta da var). Demirci, Avcı, Derviş, Gölge (`dortlu.py <klasör> dem,avc,der,gol oyun`); Gölge'nin ikizi de aynı model. Barut fıçısı böyle kalıyor (sadece düşmana zarar). Eski çizimde kalan kahramanlar: Rahibe, Cellat, Bekçi, Pehlivan, Ozan, Ruh Çağıran.
- 5.9: Suikastçı = çöl haşhaşisi (`suik_imam.py <klasör> suiB oyun`), Simyacı = çılgın mucit, Yeniçeri = klasik (`simya_yeni.py <klasör> simA,yenA oyun`). 13. parça: Kara Şövalye seçenekleri (`ornek-kara-sovalye.png`, `blender/kara.py`); kampta uyanan boss ve kahraman aynı modeli kullanacak.
- 5.8: İmam = ak sakallı hoca (`suik_imam.py <klasör> imaA oyun`). Suikastçı A ve B beğenilmedi; üç yeni seçenek suiC, suiD, suiE (`ornek-suikastci-2.png`). 12. parça: Simyacı ve Yeniçeri seçenekleri (`ornek-simyaci-yeniceri.png`, `blender/simya_yeni.py`).
- 5.7: Okçu = Selçuklu okçusu, Büyücü = ak sakallı büyücü (`okcu_buyucu.py <klasör> okcB,buyA oyun`); vuruş karesi, evrim hali ve kıyafet renkleri çalışıyor. Aynı gövdeyi kullanan Avcı, Bekçi, Ozan, Yeniçeri, Simyacı, Ruh Çağıran eski çizimde. 11. parça: Suikastçı ve İmam seçenekleri (`ornek-suikastci-imam.png`, `blender/suik_imam.py`). Kara Kamp'taki Kara Şövalye de sırada.
- 5.6: haritadaki özel yerler Blender modeliyle, bütün haritalarda: Selçuklu çeşmesi (adı Şifa Çeşmesi oldu), taşa saplı kutsal kılıç, kemikli savaş otağı, gömülü sandık (`yer.py <klasör> kuyB,sunB,kamB,defA oyun`; kıpırdayan parçalar `yerBL`). **Kale Ovası tamamlandı.** 10. parça: Okçu ve Büyücü seçenekleri (`ornek-okcu-buyucu.png`, `blender/okcu_buyucu.py`).
- 5.5: Zombi Kral (ölü hükümdar, krB) ve Koçbaşı Devi (koçbaşı taşıyan dev, kdA) Blender modeliyle, yürüme ve vuruş pozlarıyla (`boss.py <klasör> krB,kdA oyun`, `paket.py hukumdar=<klasör>/krB kocbasi=<klasör>/kdA`). 9. parça: kuyu, sunak, kamp, define seçenekleri (`ornek-yer.png`, `blender/yer.py`).
- 5.4: Kalkanlı Saf'ın miğferi koyu, paslı demir oldu (şövalyeyle karışmasın). 8. parça: Zombi Kral ve Koçbaşı Devi seçenekleri (`ornek-boss.png`, `blender/boss.py <klasör> krA,krB,kdA,kdB`).
- 5.3: yerdeki bütün eşyalar, sandık ve boss sandığı Blender modeliyle (her haritada); fıçı ve mezar her haritada, çalı Kale Ovası'nda. Yeni oynanış: seyrek çıkan barut fıçısı vurulunca patlar, yanından geçilince fitili 0,8 saniyede yanar, yalnız düşmana zarar verir, yakındaki fıçıları da patlatır (`blender/esya.py <klasör> <adlar> oyun`).
- 5.2: Kale Ovası zemini savaş alanı (3 kare, kenarları ortak) ve kırık taş yol (yatay, dikey ayrı); çam, meşe ve kaya Blender modeliyle, seyrek olarak kuzgunlu çam, fenerli lanetli ağaç ve kılıç saplı kaya (`blender/doga.py <klasör> zemB,camA,camB,agaA,agaB,kayA,kayB oyun`). 7. parça: fıçı, mezar, sandık ve eşya seçenekleri (`ornek-esya.png`, `blender/esya.py`).
- 5.1: dalga düşmanları Blender modeliyle: Kalkanlı Saf, Mızraklı Akıncı, Keskin Okçu, Humbaracı (9 harita, renkleri haritaya göre boyanır) ve sıçanlar (4 harita) (`blender/dalga.py <klasör> safA,mizB,kesA,humA,sicB oyun`, `paket.py safli=<klasör>/safA mizrakli=<klasör>/mizB keskin=<klasör>/kesA humbaraci=<klasör>/humA sican=<klasör>/sicB`). 6. parça: ağaç, kaya ve zemin seçenekleri (`ornek-doga.png`, `blender/doga.py`).
- 5.0: Kale Ovası kalesinin dört hasar aşaması ve alevler Blender modeliyle çiziliyor (`blender/kale.py <klasör> 2 hasar`, `kale.py <klasör> 2 alev`, `paket.py kale0h1=<klasör>/kale2h1.png ... "alev=<klasör>/alev_#.png"`). Alev bütün haritaların yanan kalelerinde kullanılıyor. 5. parça: dalga düşmanları seçenekleri (`ornek-dalga-dusmanlari.png`, `blender/dalga.py`).
- 4.9: Ölü Okçu (iskelet), Kalkanlı Ölü (demir kapı kalkan, kırılınca kalkansız), Barutçu (elinde bomba) ve Zincirci (demir maske, kanca) Blender modeliyle çiziliyor (`blender/dusman0.py <klasör> okB,kalB,barB,zinA oyun`, `paket.py iskelet=<klasör>/okB kalkanli=<klasör>/kalB barutcu=<klasör>/barB zincirci=<klasör>/zinA`). Dalga düşmanları (Kalkanlı Saf, Mızraklı Akıncı, Keskin Okçu, Humbaracı, sıçanlar) hâlâ eski çizim.
- 4.8: Kale Ovası kalesi "Selçuklu Kalesi" modeliyle çiziliyor (`blender/kale.py <klasör> 2 oyun`, `paket.py kale0=<klasör>/kale2.png`), bayraklar dalgalanıyor, hasar aşamaları üstüne biniyor. 4. parça: Kale Ovası düşmanları seçenekleri (`ornek-kale-ovasi-dusmanlar.png`, `blender/dusman0.py`).
- 4.7: sıradan zombi, Çürük Köylü ve Mumya "Mezar Ölüsü" modeliyle çiziliyor (`blender/zombi.py <klasör> 3 oyun`, `paket.py zombi=<klasör>/z3`). 3. parça: kale seçenekleri (`ornek-kale.png`, `blender/kale.py`).
- 4.6: Şövalye Blender modeliyle çiziliyor (Selçuklu, 6 kare, evrimleşmiş kılıç, tüm kıyafetler). Yenilemek için `blender/sovalye2.py <klasör> 3 oyun`, sonra `blender/paket.py sov=<klasör>/o3`. 2. parça: sıradan zombi (`ornek-zombi.png`, `blender/zombi.py`).
- 4.5: hikâye modu (9 bölüm, yıldızlar, Kıyamet Fatihi kıyafeti). Sıradaki: Blender ile görseller (önce örnek, sonra onay).
- 4.4: bitirici vuruşlar (kes, ez, yak, ruh), her haritaya 5. düşman, çöl zehri kısaldı + panzehir, zorluk biraz arttı.
- 4.3: Ozan (kopuz, seken nota) ve Ruh Çağıran (iskelet ordusu); Simyacı ve Yeniçeri güçlendi.
- 4.2: kan efekti (damla, yerde iz, boss patlaması), Ayarlar'da 🩸 Kan aç/kapat. Kullanıcı izni: her yeni sürümde eski link de güncellenir.
- 4.1: ortaçağ ses efektleri, ekran yalnız hasar alınca titrer, çöl zehri titreşim hatası düzeldi, kutsal su yeniden çizildi.
- 4.0: telefona uygulama gibi kurulum (sw.js, manifest, maske simge), internetsiz oynama.
- 3.9: günlük meydan okuma (7 kural), pazarda 4 özel geliştirme, 4 parıltılı kıyafet.
- 3.8: buz asası, arı kovanı, el mancınığı (evrim ve birleşimleriyle), oyun sonu raporu.
- 3.7: bosslara 2. aşama ve 5 yeni saldırı, 9 haritaya 9 felaket, İmam ve Suikastçı güçlendi.
- 3.6: ses motoru (9 harita ezgisi, boss ve Kıyamet Lordu müziği, 16 kahramana ayrı silah sesi), kılıç izi, patlama, alev topu, iksir gölü çizimleri.
- 3.5: güçlü karaktere artan baskı, yerinde durana atış, sıçrayan dayanıklı elitler, görünen şimşek, tekrar eden altın kazancı yarıya.
- 3.4: dalga sistemi (12 düzen), minik sürüler, mızraklı, humbaracı, keskin okçu, konuk düşmanlar, oyun yöneticisi.
- Sırada: 2. aşama (Blender, önce Şövalye) ya da "Sonrası için fikirler". Kullanıcı seçecek.

- Görsel yenileme (Blender): sırayla, parça parça. Her parçada seçenek sunulur, yalnız seçilen oyuna girer. 1. parça: Şövalye (`ornek-sovalye-2.png`, modeller `blender/sovalye2.py`).
