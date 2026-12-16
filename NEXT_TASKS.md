# Sonraki İşler ve Devir Notu

Bu dosya, sıradaki işleri ve AI değiştirirken nereden devam edileceğini gösterir. İş tamamlandığında kutucuğu işaretle ve gerekirse yeni iş ekle.

## Öncelikli işler
- [ ] Kullanıcının istediği ilk oyun geliştirme/değişiklik hedefini netleştir.
- [ ] İstenen değişiklikten önce ilgili `index.html` bölümünü incele; mevcut davranışı ve etkilenecek kodu belirle.
- [ ] Değişikliği küçük bir adım halinde uygula.
- [ ] Android WebView içinde ve mümkünse gerçek cihazda test et.
- [ ] GitHub Actions üzerinden APK derlemesinin başarılı olduğunu kontrol et.
- [ ] Yapılan işi `CHANGELOG.md` ve gerekiyorsa `PROJECT_CONTEXT.md` içinde güncelle.

## Mevcut durum
- Ortak AI devir dosyaları yeni oluşturuldu.
- Oyun kaynak kodlarında bu işlem kapsamında değişiklik yapılmadı.
- GitHub Actions mevcut haliyle Debug APK üretir.
- Release imzalama ve aynı imza ile güncelleme kurulumu ayrıca ele alınmalıdır; henüz tamamlanmış kabul edilmemelidir.

## AI devir protokolü
İşi devralan AI şu sırayı izlemelidir:
1. `PROJECT_CONTEXT.md` dosyasını oku.
2. `CHANGELOG.md` dosyasındaki son kayıtları oku.
3. `NEXT_TASKS.md` dosyasındaki açık işleri oku.
4. İlgili kaynak dosyaları GitHub'dan güncel halleriyle incele.
5. Kullanıcının son isteğini ve mevcut kısıtları doğrula; belirsizse tek ve net bir soru sor.
6. Bir seferde yalnızca bir AI kod üzerinde çalışsın.

## Son devir notu
- Başlangıç dokümantasyonu eklendi.
- Bir sonraki AI, önce bu üç dosyayı okuyup kullanıcının bir sonraki talebini beklemeli; kendiliğinden kod değiştirmemelidir.
