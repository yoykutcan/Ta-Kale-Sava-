# Taş Kale Savaşı — Proje Bağlamı

Bu dosya, projede çalışan ChatGPT, Claude veya başka bir geliştiricinin aynı teknik bağlamdan devam edebilmesi için ortak hafızadır. Kodda değişiklik yapan kişi bu dosyayı ve diğer proje notlarını güncel tutmalıdır.

## Projenin amacı
Android üzerinde çalışan, kale kuşatma temalı bir oyun. Android uygulaması oyunun HTML dosyasını WebView içinde açar.

## Mevcut teknik yapı
- Android uygulama dili: Java.
- Android giriş sınıfı: `app/src/main/java/com/ornek/taskale/MainActivity.java`.
- Oyun arayüzü ve oyun mantığı: `app/src/main/assets/index.html` içinde HTML, CSS ve JavaScript.
- Android tarafında `WebView` kullanılır; JavaScript ve DOM Storage açıktır.
- Oyun yerel Android asset dosyasından yüklenir: `file:///android_asset/index.html`.
- Gradle Android Gradle Plugin sürümü: 8.5.2.
- Gradle wrapper yerine mevcut GitHub Actions işinde Gradle 8.7 kuruluyor.
- Java sürümü: 17.
- compileSdk: 34, minSdk: 21, targetSdk: 34.
- applicationId / namespace: `com.ornek.taskale`.
- Mevcut sürüm bilgisi: versionCode 1, versionName 1.0.
- Oyun yatay ekran yönünde çalışacak şekilde ayarlanmıştır.

## Mevcut derleme akışı
GitHub Actions iş akışı `.github/workflows` altındadır.
- `main` dalına push olduğunda veya GitHub Actions içinden manuel çalıştırıldığında tetiklenir.
- `gradle assembleDebug --no-daemon` komutuyla Debug APK üretir.
- APK çıktısı `app/build/outputs/apk/debug/app-debug.apk` konumundan `taskale-apk` adlı artifact olarak yüklenir.
- Bu mevcut akış Debug APK üretir; Release imzalama akışı olarak değerlendirilmemelidir.

## Oyun hakkında mevcut notlar
- Oyun HTML Canvas ve Vanilla JavaScript tabanlıdır.
- Oyunda mancınıkla kale kuşatma mekaniği bulunur.
- Oyun dosyasındaki mevcut özellikleri değiştirmeden önce `index.html` tekrar incelenmelidir.
- Seviye, mühimmat, fizik, ses ve kayıt ayrıntılarında değişiklik yapılırken gerçek kaynak kod esas alınmalıdır; bu dosyadaki özet tek başına yeterli teknik spesifikasyon değildir.

## Çalışma kuralları
1. Değişiklikten önce ilgili dosyayı ve bu bağlam dosyasını oku.
2. Aynı anda yalnızca bir AI/geliştirici kod değişikliği yapsın.
3. Bir AI işi bitirince değişiklikleri GitHub'a kaydetsin ve aşağıdaki devir notlarını güncellesin.
4. Başka AI devralırken önce `PROJECT_CONTEXT.md`, `CHANGELOG.md` ve `NEXT_TASKS.md` dosyalarını okusun.
5. Kullanıcı istemedikçe mevcut çalışan özellikleri, tasarımı veya dosya yapısını gereksiz yere değiştirme.
6. Büyük değişiklikleri küçük ve test edilebilir adımlara böl.
7. APK üretildiyse derleme sonucunu ve test durumunu açıkça yaz. Test edilmemiş şeyi test edilmiş gibi gösterme.
8. Aynı dosyada paralel düzenleme yapma; önceki değişiklik GitHub'a gönderilmeden diğer AI'a geçme.

## Güvenlik
- Keystore dosyası, parola, token ve API anahtarlarını kaynak koda veya public depoya koyma.
- Gizli değerler gerekiyorsa GitHub Actions Secrets kullan.
- Gizli değerleri sohbet mesajlarına veya ortak Markdown notlarına yazma.

## Güncelleme kaydı
Bu dosya başlangıç ortak bağlamı olarak oluşturuldu. Her önemli mimari veya proje kararı değiştiğinde güncellenmelidir.

- 2026-12-17: Kampanya kaydı, 12 bölüm, 8 mühimmat (Buz ve Sıçrayan yeni), Hayatta Kalma/Günlük/Hızlı Savaş modları, mağaza, başarımlar, 5 düşman kişiliği, dinamik rüzgâr, orta sütun engeli, isteğe bağlı joystick (Ayarlar > Kontrol, varsayılan sürükle-bırak), düşük performans modu ve Android yaşam döngüsü yönetimi eklendi. Kayıt anahtarı: `tks_save_v2`. Ayrıntı: `CHANGELOG.md`. Not: `release.yml` `main` push'unda imzalı yayın üretir; debug APK `build.yml` ile üretilir.


## 2026-12-18 kontrol ve tur sistemi güncellemesi
- Aktif geliştirme dalı: \`feature/controls-turn-system-polish\`, PR #7'nin \`feature/progression-modes-ammo-perf\` dalından oluşturuldu.
- Oyun giriş kontrolünde joystick artık ateş butonu kullanmaz; parmak joystick alanında sürüklenirken nişan yumuşak takip edilir ve parmak bırakıldığında atış yapılır.
- Tur yönetimi \`turnPhase\` ve \`shotInProgress\` kilitleriyle korunur. Her oyuncu atışından sonra en fazla bir rakip atışına izin verilir; AI kişiliğinin \`ex\` alanı artık aynı oyuncu turunda ekstra atış oluşturmaz.
- Çoklu mermili mühimmatın (ör. Üçlü) tüm mermileri tek atış eylemi içinde çözülür.
- JavaScript kaynak sözdizimi kontrolü yapıldı. Playwright ve gerçek Android cihaz testleri henüz çalıştırılmadı.
- Ana menü/ayar panellerine görsel cilalama, büyük yazı ve yüksek kontrast seçenekleri; müzik/efekt sesleri için ayrı seviye ayarları eklendi. Ayarlar localStorage'da saklanır.
- Savaş sahnesine ufuk atmosferi, hafif vignette, taş/sıva yüzey detayları ve yan burçlarda dalgalanan sancaklar eklendi. Bunlar mevcut Canvas renderer üzerinde yapıldı; motor değişikliği yapılmadı.
- Canvas/Phaser/PixiJS ilk teknik karşılaştırması docs/ENGINE_ASSESSMENT.md dosyasına eklendi. Gerçek Android ölçümü olmadan motor değişikliği yapılmaması kararlaştırıldı.
- Sonraki işler: smoke test çalıştırma, debug APK build, cihaz testi, savaş sahnesi/kale/mermi efektleri için kapsamlı görsel çalışma. Oyun motoru henüz değiştirilmedi.
