# Sonraki İşler ve Devir Notu

Bu dosya, sıradaki işleri ve AI değiştirirken nereden devam edileceğini gösterir. İş tamamlandığında kutucuğu işaretle ve gerekirse yeni iş ekle.

## Öncelikli işler
- [ ] `feature/progression-modes-ammo-perf` dalını gerçek Android cihazda dene (joystick, müzik, düşük performans modu, arka plana alma). Sonuçları buraya yaz.
- [ ] Pull Request'i incele; GitHub Actions debug APK derlemesinin başarılı olduğunu kontrol et, sonra birleştir.
- [ ] `release.yml` her `main` push'unda yayın yapıyor; yalnızca etiketle (tag) yayın yapılmasına karar ver (kullanıcı onayı gerekir).
- [ ] Eski özellik dallarını (joystick/müzik denemeleri) gözden geçir; gereksizleri kapat.
- [ ] Yapılmayanlar: patlayıcı fıçı, kuş sürüsü, su hendeği/tepe haritaları, yeni kale şekilleri, ağır mühimmat sarsıntısı, çekiş gücü sapması, kod dosyalarına bölme.
- [ ] Müziği gerçek cihazda dinleyip beğenilip beğenilmediğine karar ver; gerekirse kayıtlı (ses dosyası) müziğe geç.

## Mevcut durum
- Kampanya 12 bölüm, 8 mühimmat, 4 oyun modu (Kampanya, Hayatta Kalma, Günlük, Hızlı Savaş).
- Otomatik test: `python tests/smoke_test.py` (Playwright gerekir).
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
