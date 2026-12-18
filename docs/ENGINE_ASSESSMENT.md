# Oyun Motoru Teknik Değerlendirmesi

Tarih: 2026-12-18
Durum: Ön değerlendirme; gerçek cihaz performans ölçümü henüz yapılmadı.

## Mevcut yapı
- Android uygulaması yerel HTML dosyasını Android WebView içinde açıyor.
- Oyun Vanilla JavaScript + 2D Canvas ile çiziliyor.
- Fizik, mermi hareketi, çarpışma, tur akışı, kale blokları, animasyonlar ve parçacıklar özel kodla yönetiliyor.
- Arka plan katmanları Canvas önbelleklerine alınıyor; DPR ve düşük performans modu bulunuyor.

## Seçenekler

| Seçenek | Sağladığı fayda | Geçiş maliyeti / risk |
|---|---|---|
| Mevcut Canvas | Hafif, bağımlılık az, mevcut fizik ve içerik korunur | Sahne/animasyon araçları ve varlık yönetimi elle geliştirilir |
| Phaser | Sahne yönetimi, input, kamera, animasyon, tilemap ve fizik entegrasyonları | Mevcut çizim, input ve oyun döngüsünün önemli bölümü yeniden yazılır; WebView uyumluluğu ve paketleme test edilir |
| PixiJS | WebGL tabanlı hızlı 2D render ve sprite/texture yönetimi | Tek başına oyun motoru değildir; mevcut tur, fizik ve input sistemi yine özel kod olarak kalır |

## Geçici karar
Şu aşamada motoru değiştirmemek daha güvenli. Oyunun temel mekaniği 2D top/mancınık fiziği ve blok çarpışmalarından oluşuyor; görsel kaliteyi yükseltmek için önce kaliteli görsel varlıklar, animasyonlar, sahne katmanları ve efektler gerekiyor. Motor değişimi tek başına daha güzel grafik üretmez.

## Phaser prototipine geçiş koşulları
Aşağıdaki ihtiyaçlardan en az birkaçı gerçek geliştirmeyi yavaşlatırsa ayrı bir prototip dalında Phaser denenmeli:
- Çok sayıda animasyonlu karakter ve iskelet animasyonu,
- Tilemap tabanlı geniş haritalar ve kamera kaydırma,
- Karmaşık sahne geçişleri ve varlık yükleme,
- Mevcut Canvas üzerinde hedeflenen mobil kare hızına ulaşılamaması.

Prototip, mevcut oyundan bağımsız bir dalda hazırlanmalı ve aynı Android WebView içine yerel JS dosyaları olarak paketlenmeli. CDN üzerinden runtime bağımlılığı eklenmemeli. Mevcut oyun ancak performans, görsel kalite, APK boyutu ve Android uyumluluğu karşılaştırıldıktan sonra taşınmalı.

## Zorunlu sonraki ölçümler
- Düşük/orta seviye Android cihazda ortalama ve en kötü kare süresi.
- Bellek tüketimi ve uzun oyun oturumunda bellek artışı.
- İlk açılış süresi ve APK boyutu.
- 10+ eşzamanlı parçacık/mermi efektinde performans.
- Android WebView sürümleri arasında uyumluluk.
