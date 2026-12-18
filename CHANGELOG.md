## 2026-12-19 (sınırsız taş ve kale dayanıklılığı düzeltmesi)
- **Sınırsız taş mühimmatı:** Taş atışı artık bölümdeki sınırlı atış bütçesini tüketmez; taş stoğu 999/∞ olarak kalır. Özel mühimmatlar kendi stoklarından düşmeye devam eder.
- **Yanlış elenme düzeltmesi:** Mühimmat kontrolü artık sınırsız taş stoğunu da hesaba katar; özel mühimmatlar bitse bile oyuncu taşla devam edebilir.
- **Kale dayanıklılığı:** Blok canları belirgin biçimde azaltıldı; temel taş 3'ten 1.8'e, duvar/çatı 1.6'dan yaklaşık 1.05'e, çekirdek 2.2'den 1.5'e indirildi.
- **Taş hasarı:** Etki yarıçapı 42'den 50'ye, temel hasar 0.72'den 1.05'e yükseltildi.
- **Puanlama:** Sınırsız mühimmatla uyumlu verimlilik yıldızları, kullanılan taş atışı sayısına göre hesaplanıyor.
- **Regresyon testleri:** Taş stoğunun sonsuz kalması, tüm özel mühimmatlar bitse de taşla devam edilebilmesi ve kale blok canı değerleri için test eklendi. CI sonucu bekleniyor.

## 2026-12-18 (oyuncu geri bildirimi: menü, okçu, kuşatma ve denge)
- **Geri tuşu:** Android geri tuşu savaş sırasında oyunu kapatmak yerine duraklatma menüsünü açar; buradan savaşa dönülebilir, mağaza açılabilir veya ana menüye geçilebilir. Savaş menüsü için ekranda da görünür düğme eklendi.
- **Okçu kulesi:** Satın alınan kule artık oyuncu kalesinde çizilir. Düşman atışı sonrası hedefe uçan ok animasyonu ve verilen gerçek hasar bildirimi gösterilir.
- **Kuşatma mantığı:** Bayrak/çekirdek bloğunun yıkılması tek başına zafer getirmez. Zafer, rakip kalenin bütün yapı bloklarının yıkılmasıyla; yenilgi de oyuncu kalesinin bütün yapıları yıkılınca oluşur.
- **Hasar görselliği:** Hasar alan bloklarda can çubuğu ve artan çatlaklar görünür; mevcut HP sıfıra indiğinde blok parçalanır.
- **Ağır mühimmat:** Hız çarpanı 0.82'den 0.94'e yükseltildi; nişan önizlemesi de aynı fiziği kullanır.
- **Zorluk:** 7–12. bölümlerde düşman isabet oranı ve kale dayanıklılığı daha yumuşak bir eğriye çekildi; 7. bölümde oyuncuya bir ek atış hakkı verildi.
- **Test:** Geri tuşu, duraklatma/mağaza, bayrak bağımsız zafer, yapısal yıkım, okçu animasyonu ve ağır mühimmat hızı için regresyon testleri eklendi. CI sonucu bekleniyor.
- **Güvenlik:** Yalnızca geliştirme dalı güncellendi; main dalı, imzalama sırları ve yayın iş akışları değiştirilmedi.

# Değişiklik Günlüğü

Projede yapılan önemli değişiklikler en yeniden eskiye doğru buraya yazılır. Her kayıt mümkünse tarih, değişiklik, etkilenen dosyalar ve test sonucunu içermelidir.

## 2026-12-18 — Kayıt güvenliği ve sürümleme
- Kayıt şeması sürüm 3'e çıkarıldı; eski kayıtlar varsayılanlarla geriye uyumlu biçimde taşınır.
- Kale zırhı ve okçu kulesi alanları eksik eski yükseltme kayıtlarında güvenli biçimde 0 seviyeden başlatılır; mevcut altın, kampanya ve yıldızlar korunur.
- Geçerli önceki kayıt her yeni yazımdan önce ayrı yedek anahtarına alınır. Ana kayıt bozuksa geçerli yedekten kurtarma denenir.
- Otomatik testlere eski kayıt geçişi ve bozuk kayıt/yedek kurtarma senaryoları eklendi. CI doğrulaması bekleniyor.
- Kale zırhının yanma hasarını da azaltması sağlandı; böylece yükseltme açıklaması ile gerçek hasar davranışı tutarlı.
- Duman testlerinde açığa çıkan başlangıç sırası hatası düzeltildi: kayıt yükleme, yükseltme şeması tanımlandıktan sonra çalışır; ilk açılışta menünün yüklenmesi engellenmez.

## 2026-12-17 (dal: feature/progression-modes-ammo-perf)
- **İlerleme:** Kampanya ilerlemesi, bölüm yıldızları, altın, mağaza yükseltmeleri ve başarımlar `localStorage` içinde (`tks_save_v2`) kaydedilir. Menüde "Devam Et", "Bölüm Seç", "Yeni Kampanya".
- **Modlar:** Hayatta Kalma (sonsuz dalga), Günlük Meydan Okuma (tarihe bağlı sabit harita), Hızlı Savaş (rastgele).
- **Mühimmat:** Yeni `Buz` (bloğu dondurur, sonraki hasar x1.6; 4. bölümde açılır) ve `Sıçrayan` (yerde 2 kez sekip patlar; 7. bölümde açılır). Mevcut 6 mühimmat değişmedi.
- **Düşman AI:** 5 kişilik (Dengeli, Nişancı, Topçu, Çılgın, Sinsi); uyarlanabilir zorluk (kaybedince kolaylaşır, üst üste 3 yıldızda sertleşir); orta sütun engeli için yörünge hesabı.
- **Çevre:** Orta sütun engeli (4. bölümden itibaren), her atıştan sonra değişen rüzgâr.
- **Kontrol:** Güç göstergesi; isteğe bağlı dinamik joystick + ATEŞ düğmesi (Ayarlar > Kontrol). Varsayılan hâlâ sürükle-bırak.
- **Müzik:** Bölüme göre anahtar/tempo, gece bölümlerinde minör, savaş sırasında davul/hi-hat, az atış kalınca gerilim katmanı.
- **Performans:** Arka plan önbelleğe alındı, blok gradientleri önbellekte, DPR üst sınırı, "Düşük performans modu" ayarı (4 çekirdek ve altı cihazlarda otomatik).
- **Android:** `MainActivity` içine `onPause/onResume/onDestroy`; JS tarafında `visibilitychange` ile ses durdurma; `??` operatörü kaldırıldı (eski WebView uyumluluğu); sayfa başlığı düzeltildi; küçük ekran menü düzeni.
- Dosyalar: `app/src/main/assets/index.html`, `MainActivity.java`, `tests/smoke_test.py` (yeni).
- Test: Headless Chromium'da 32 otomatik test geçti (`python tests/smoke_test.py`); kare süresi ölçümü orijinale göre ~%30 daha hızlı (masaüstü, telefon değil). **Gerçek Android cihazda test EDİLMEDİ.** Test APK'sı Gradle yerine elle derlendi.
- İmzalama anahtarlarına, GitHub Secrets'a ve yayın iş akışlarına dokunulmadı.

## 2026-12-16
- AI'lar arasında ortak çalışma hafızası oluşturmak için `PROJECT_CONTEXT.md`, `CHANGELOG.md` ve `NEXT_TASKS.md` dosyaları eklendi.
- Mevcut oyun ve Android kaynak kodlarına bu kayıt kapsamında müdahale edilmedi.
- Mevcut GitHub Actions akışının Debug APK ürettiği belgelendi.
- Test: Markdown dokümantasyon dosyaları eklendi; Android APK derlemesi bu dokümantasyon değişikliği kapsamında çalıştırılmadı.


## 2026-12-18 (dal: feature/controls-turn-system-polish)
- **Tur güvenliği:** Oyuncu/rakip tur fazı ve atış kilidi eklendi. Rakibin zorluk seviyesine göre aynı oyuncu atışından sonra art arda 2-3 atış yapmasına neden olan ek atış döngüsü kaldırıldı. Sekmeli/çoklu mermili mühimmat tek atış eylemi olarak çözülür.
- **Joystick:** Ayrı ATEŞ düğmesi kaldırıldı. Joystick sürüklenirken yumuşatılmış hedef takibi uygulanır; parmak bırakıldığında nişanlanan atış yapılır. Ölü bölge ve hassasiyet eğrisi iyileştirildi.
- **Arayüz/görsel:** Ana menü ve ayar panelleri daha derin katmanlar, çerçeve, kontrast ve etkileşim geri bildirimiyle yenilendi. Savaş sahnesine ufuk atmosferi, hafif kenar aydınlatması, taş/sıva yüzey dokuları ve dalgalanan yan sancaklar eklendi.
- **Erişilebilirlik/ses:** Büyük yazı ve yüksek kontrast seçenekleri eklendi. Genel ses seviyesine ek olarak müzik ve efekt sesleri bağımsız ayarlanabilir; tercihler cihazda saklanır.
- **Testler:** Smoke testleri yeni joystick bırakınca ateş davranışına ve tek rakip AI çağrısı beklentisine uyarlandı. JavaScript sözdizimi derleme kontrolü başarılı. Playwright/Android cihaz testi bu ortamda henüz çalıştırılmadı.
- **Güvenlik:** Yalnızca oyun HTML'i, smoke testleri ve proje dokümantasyonu değiştirildi. Android imzalama, GitHub Secrets, build.yml ve release.yml değiştirilmedi.


## 2026-12-18 (görsel geliştirme ve otomatik test)
- **Kale mimarisi:** Yan kulelere mazgal taçları, taş başlıklar, kemerli pencere/mazgal ayrıntıları ve ince taş derzleri eklendi.
- **Mühimmat görselleri:** Mermiler mühimmat rengine göre hacimli gövde, parlak çekirdek ve yönlü uçuş görünümüyle çiziliyor. Düşük performans modunda gölge/parıltı kapalı.
- **Otomatik test altyapısı:** Playwright Chromium smoke testlerini GitHub Actions üzerinde çalıştıran ayrı `.github/workflows/smoke-test.yml` eklendi. İlk çalıştırma devam ediyor; sonucu bekleniyor.
- **APK:** Yeni kaynakla Android debug APK derlemesi başlatıldı; sonucu bekleniyor. Gerçek Android cihaz testi hâlâ gerekli.
- **Güvenlik:** Değişiklikler yalnızca oyun HTML'i, test iş akışı ve dokümantasyon kapsamındadır. İmzalama sırları ve yayın iş akışları değiştirilmedi.


## 2026-12-18 (patlama ve savaş alanı görsel paketi)
- **Patlamalar:** Mühimmat gücüne göre büyüyen, solan şok dalgaları eklendi.
- **Yıkım:** Patlama anında taş/moloz parçaları farklı hız ve açılarla savruluyor; mevcut kale bloklarının üçgen parçalanma sistemi korundu.
- **Harita:** Uzak harabe gözetleme kuleleri, taş kümeleri ve silik eski yol izi eklendi.
- **Performans:** Parçacık sayısı düşük performans modunda azaltılıyor; şok dalgaları tek hafif çizim katmanı olarak işleniyor.
- **Test:** Yeni kaynak için otomatik Chromium smoke testleri ve Android debug derlemesi GitHub Actions'ta takip ediliyor. Sonuçlar henüz doğrulanmadı.


## 2026-12-18 (nişan fiziği ve mühimmat güvenilirliği)
- **Mühimmat sayacı:** Özel mühimmat artık normal taş atış hakkından bağımsız tüketilir. Normal taşlar bittiğinde kalan özel mühimmat otomatik seçilir; savaş yalnızca tüm mühimmat tükendiğinde biter.
- **Nişan önizlemesi:** Yörünge çizgisi artık tahmini çarpışma noktasını hedef halkasıyla gösterir; kale bloğuna çarpma ile zemine düşme görsel olarak ayrılır.
- **Fizik tutarlılığı:** Nişan önizlemesi rüzgâr, yerçekimi ve mermi hava direncini gerçek atışla aynı 60 Hz adımlarıyla hesaplar.
- **Regresyon testleri:** Özel mühimmatın normal atış hakkını azaltmaması ve nişan çarpışma işaretinin çizilmesi için testler eklendi. Güncel Actions sonuçları bekleniyor.
- **Kapsam:** Yalnızca geliştirme dalı değiştirildi; ana dal, imzalama sırları ve yayın iş akışları değiştirilmedi.


## 2026-12-18 (mobil görünüm ve savaş alanı cilası)
- **Savaş alanı:** Yanmakta olan kale bloklarından hafif duman yükselir; düşük performans modunda bu efekt kapatılır.
- **Nişan ipucu:** Kontrol açıklaması mancınık tabanlarının üzerine binmemesi için yukarı taşındı.
- **Mobil doğrulama:** Smoke testleri 390×844 portre menü ve 844×390 yatay savaş ekranını kontrol eder. Android etkinliği zaten sensorLandscape olarak ayarlı.
- **Görsel testler:** Playwright ekran görüntüleri GitHub Actions artifact olarak 7 gün saklanır (menü, mağaza, bölüm, joystick, mobil ekranlar ve yanma efekti).
- **Test:** 4c1625e commitinde 46/46 tarayıcı testi geçti; son ipucu/duman değişiklikleri için yeni doğrulama çalışıyor.


## 2026-12-18 (rakip hedef seçimi ve son doğrulama)
- **Rakip AI:** Ana kale çekirdeğine uygun yörünge bulamazsa ikinci erişilebilir yapı hedefini de dener; boşuna atış yapma olasılığı azaltıldı. Kişiliğe göre alt yapı hedefi seçimi korundu.
- **Görsel:** Yanmakta olan blokların duman sütunları daha görünür hâle getirildi; nişan ipucu mancınıkların üstünden kaldırıldı.
- **Test:** Rakip AI yedek hedef testi dâhil 47/47 Chromium testi geçti (commit b908d0c). Son duman yoğunluğu değişikliği dâhil 47/47 Chromium testi geçti (commit 143b0ba).
- **APK:** AI yedek hedefi, daha görünür duman ve düzeltilmiş nişan ipucunu içeren güncel debug APK derlemesi başarılı (run 50363437648).


## 2026-12-18 (son nişan göstergesi iyileştirmesi)
- **Çarpışma işareti:** Tahmini isabet noktası mühimmat kartlarının arkasında kalmasın diye alt ekrana yaklaştığında yukarı taşınır; ince bağlantı çizgisi gerçek çarpışma noktasını gösterir.
- **Doğrulama:** Nişan provası ve işaretin kartların üstünde kalması dâhil 49/49 Chromium testi geçti (commit 1b8c1e1).
- **APK:** Güncel kaynak için Android debug derlemesi tamamlanıyor; imzalı mevcut sürüme güncelleme olarak kurulamaz.


## 2026-12-18 — Kapsamlı geliştirme yol haritası ve market arayüzü
- Kullanıcının onayladığı tüm yeni oyun fikirleri aşamalı geliştirme yol haritası olarak `NEXT_TASKS.md` dosyasına eklendi.
- Marketin mevcut iki yükseltmesi için mobil uyumlu kart tasarımı, seviye göstergesi, altın bakiyesi, satın alma durumu ve açıklama alanı eklendi.
- Mevcut satın alma mantığı, yükseltme anahtarları ve kayıt formatı korunarak yalnızca sunum katmanı geliştirildi.
- Henüz yeni kale savunma/yıkım/mühimmat mekanikleri tamamlanmış sayılmaz; bunlar yol haritasındaki sonraki aşamalardır.
- Otomatik test ve Android cihaz doğrulaması bu değişiklik için henüz bekleniyor.
