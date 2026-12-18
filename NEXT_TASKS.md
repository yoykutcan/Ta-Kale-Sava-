# Sonraki İşler ve Devir Notu

Bu dosya, sıradaki işleri ve AI değiştirirken nereden devam edileceğini gösterir. İş tamamlandığında kutucuğu işaretle ve gerekirse yeni iş ekle.

## Öncelikli işler
- [ ] `feature/controls-turn-system-polish` dalını gerçek Android cihazda dene: joystick bırakınca ateş, akıcılık, tek rakip atışı, ses ve küçük ekran.
- [ ] PR #7 ve `feature/controls-turn-system-polish` değişikliklerini ayrı ayrı incele; debug derlemesi ve cihaz testi tamamlanmadan birleştirme.
- [ ] `release.yml` her `main` push'unda yayın yapıyor; yalnızca etiketle (tag) yayın yapılmasına karar ver (kullanıcı onayı gerekir).
- [ ] Eski özellik dallarını (joystick/müzik denemeleri) gözden geçir; gereksizleri kapat.
- [ ] Yapılmayanlar: patlayıcı fıçı, kuş sürüsü, su hendeği/tepe haritaları, yeni kale şekilleri, ağır mühimmat sarsıntısı, çekiş gücü sapması, kod dosyalarına bölme.
- [ ] Müziği gerçek cihazda dinleyip beğenilip beğenilmediğine karar ver; gerekirse kayıtlı (ses dosyası) müziğe geç.

## Mevcut durum
- Kampanya 12 bölüm, 8 mühimmat, 4 oyun modu (Kampanya, Hayatta Kalma, Günlük, Hızlı Savaş).
- Otomatik test: `python tests/smoke_test.py` (Playwright gerekir); AI yedek hedefi ve nişan çarpışma işareti dâhil son başarılı koşu 49/49.
- Release imzalama ve yayın akışına dokunulmadı.

## AI devir protokolü
İşi devralan AI şu sırayı izlemelidir:
1. `PROJECT_CONTEXT.md` dosyasını oku.
2. `CHANGELOG.md` dosyasındaki son kayıtları oku.
3. `NEXT_TASKS.md` dosyasındaki açık işleri oku.
4. İlgili kaynak dosyaları GitHub'dan güncel halleriyle incele.
5. Kullanıcının son isteğini ve mevcut kısıtları doğrula; belirsizse tek ve net bir soru sor.
6. Bir seferde yalnızca bir AI kod üzerinde çalışsın.

## Son devir notu
- Geliştirme paketi `feature/progression-modes-ammo-perf` dalında hazırlandı; cihaz testi bekliyor.
- Bir sonraki AI, önce bu üç dosyayı okuyup kullanıcının talebini beklemeli.


## 2026-12-18 geliştirme aşaması
- [x] Oyuncu/rakip atış kilidi ve tek rakip atış fazı eklendi.
- [x] Joystick için yumuşak takip ve bırakınca ateş davranışı eklendi; ayrı ateş düğmesi kaldırıldı.
- [x] Playwright smoke testlerini çalıştıracak GitHub Actions iş akışı eklendi; ilk çalıştırmanın sonucu bekleniyor.
- [x] Android debug APK derlemesi başarılı; test paketi üretildi. İmzalı mevcut sürümün üzerine kurulamaz.
- [ ] Gerçek Android cihazda joystick ve tur sırasını doğrula.
- [x] Ana menü/ayar paneli görsel cilası, büyük yazı, yüksek kontrast ve bağımsız müzik/efekt ses ayarları.
- [x] Kale kulelerine mimari detaylar ve mermilere mühimmat bazlı görsel tasarım eklendi.
- [x] Özel mühimmat normal atış hakkından bağımsızlaştırıldı; mühimmat bitiş koşulu düzeltildi.
- [x] Nişan yörüngesine tahmini çarpışma işareti eklendi; rüzgâr, yerçekimi ve hava direnci gerçek atışla eşleştirildi.
- [x] Rakip AI ana hedefe ulaşamazsa ikinci erişilebilir kale yapısını da deniyor.
- [x] Özel mühimmat tükenme senaryosu ve tahmini çarpışma göstergesi için regresyon testleri eklendi.\n- [x] Mühimmat gücüne göre şok dalgaları, savrulan moloz parçacıkları ve arka plan harabe/taş/yol dekorları eklendi.
- [x] Mevcut Canvas, Phaser ve PixiJS için ilk teknik değerlendirme yazıldı: docs/ENGINE_ASSESSMENT.md. Şimdilik motor değiştirilmedi; gerçek Android ölçümleri sonrası prototip kararı verilecek.
- [ ] Phaser/PixiJS gibi motor alternatiflerini ölçülebilir prototiple değerlendir; bu aşamada motor değiştirilmedi.


## 2026-12-18 kısa süreli geliştirme oturumu
- Son kaynak: feature/progression-modes-ammo-perf.
- Nişan fiziği, özel mühimmat ve AI yedek hedef düzeltmeleri tamamlandı; 49/49 test geçti; son nişan göstergesi değişikliği dâhil güncel debug APK derlemesi tamamlanıyor.
- Debug APK test amaçlı üretildi. Ana sürümle imza uyumu yok; mevcut kurulum kaldırılmamalı.
- PR #7 açık; main dalına birleştirme yapılmadı. Gerçek Android cihaz testi ve kullanıcının merge onayı bekleniyor.
