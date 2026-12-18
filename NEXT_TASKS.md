## 2026-12-18 — Oyuncu testinden gelen düzeltmeler
- Geri tuşu ve savaş içi menü; duraklatma, mağaza ve ana menü geçişi.
- Okçu kulesinin savaş alanında görünmesi ve gerçek ok animasyonu.
- Bayrak yerine tüm kale yapılarının yıkılmasına dayalı zafer/yenilgi koşulu; blok bazlı hasar çubukları.
- Ağır mühimmat ve 7. bölüm menzil/zorluk dengesi düzeltildi.
- CI ve gerçek Android cihaz testi bekleniyor.

# Taş Kale Savaşı — Ana Geliştirme Yol Haritası

Bu dosya, kullanıcının onayladığı kapsamlı geliştirme listesidir. Hiçbir madde yalnızca planlandığı için tamamlandı sayılmaz. Bir özellik ancak kodlandı, regresyon testleri geçti ve mümkün olduğunda Android cihazda doğrulandıysa tamamlandı olarak işaretlenir.

## Değişmez çalışma kuralları
- Oyun yalnızca Android/mobil içindir; masaüstü arayüzü hedeflenmez.
- Mevcut çalışan özellikler korunur; her büyük değişiklik küçük ve geri alınabilir adımlara bölünür.
- Ana `main` dalı ve mevcut imzalı sürüm, kullanıcının açık onayı olmadan değiştirilmez veya üzerine yazılmaz.
- GitHub Secrets, keystore ve imzalama/yayın akışları gereksiz yere değiştirilmez.
- Gerçek Android cihaz testi yapılmayan özellikler cihazda test edilmiş gibi sunulmaz.
- Kayıt verisi geriye uyumlu taşınır; oyuncunun ilerlemesi ve altını kaybettirilmez.
- Performans düşük/orta seviye Android telefonlar gözetilerek ölçülür; ağır efektler gerektiğinde azaltılabilir.
- Yeni sistemler için otomatik regresyon testleri eklenir.

## Aşama 0 — Güvenli temel ve mevcut sistem denetimi
- [ ] Aktif PR/dal, son commitler, testler ve mevcut oyun sistemlerinin envanterini çıkar.
- [ ] Kampanya, altın, market, başarımlar, mühimmat ve ayar kayıtlarının veri şemasını belgele.
- [x] Kayıt sistemi için sürümleme, yedekleme ve eski kayıtlarla uyumluluk testi ekle (kod ve regresyon testleri eklendi; CI sonucu bekleniyor).
- [ ] Mevcut 49 smoke testini ve Android derlemesini yeniden çalıştır; sonuçları kaydet.
- [ ] Market, bölüm seçimi ve oyun menülerinin mobil ekranlarda kullanılabilirlik denetimini yap.

## Aşama 1 — Savaş alanı ve yıkım
- [ ] Yeni harita çeşitleri: tepeler, su hendeği, farklı arazi profilleri ve farklı kale siluetleri.
- [ ] Patlayıcı fıçılar ve kontrollü zincirleme patlama.
- [ ] Kuş sürüleri ve çevresel atmosfer animasyonları (performans seçeneğiyle).
- [ ] Kademeli bina hasarı: çatlak, taş kopması, eğilme ve yıkılma aşamaları.
- [ ] Yıkılan yapı parçalarının çarpışma/hasar davranışını dengeli ve performanslı yap.
- [ ] Ateş, buz, duman ve patlama etkilerinin çevrede tutarlı süre ve alanla çalışması.

## Aşama 2 — Kuşatma makineleri ve mühimmat
- [ ] Farklı kuşatma makineleri: temel mancınık, ağır mancınık ve havan; her birinin farklı menzil/güç/şarj dengesi.
- [ ] Makine seçimi ve yükseltmelerinin anlaşılır mobil arayüzü.
- [ ] Zehirli mühimmat: süreli alan hasarı.
- [ ] Delici mühimmat: uygun hedeflerde birden fazla yapıyı delip geçme.
- [ ] Mayın mühimmatı: yere yerleşme, tetiklenme ve adil patlama süresi.
- [ ] Duman mühimmatı: düşman görüş/nişan kabiliyetini geçici azaltma.
- [ ] Şifa/onarım mühimmatı: kendi kalemizde sınırlı onarım.
- [ ] Mevcut mühimmatların hasar, stok ve açılma seviyelerini dengele.
- [x] Ağır mühimmat hız çarpanı 0.82'den 0.94'e çıkarıldı; nişan önizlemesiyle eşitlendi. Gerçek cihaz denge testi bekliyor.
- [ ] Sekme, buz, ateş ve çoklu mermi mühimmatlarının açıklamalarını oyun içinde netleştir.

## Aşama 3 — Düşman yapay zekâsı
- [ ] AI, oyuncunun zayıf savunma noktalarını ve erişilebilir hedefleri değerlendirsin.
- [ ] Mühimmat gücü ve stok durumuna göre mühimmat seçsin; pahalı mühimmatı gereksiz harcamasın.
- [ ] Saldırgan, savunmacı, nişancı, topçu ve taktikçi gibi belirgin rakip karakterleri.
- [ ] Rüzgâr, arazi, engeller ve gerçek atış fiziğini dikkate alan hedefleme.
- [ ] Her oyuncu atışından sonra en fazla bir rakip atışı; çoklu mermi tek atış eylemi olarak kalsın.
- [x] 7–12. bölümlerin düşman isabet oranı ve kale dayanıklılığı daha yumuşak eğriye çekildi; 7. bölüme ek atış hakkı verildi. Gerçek cihaz denge testi bekliyor.

## Aşama 4 — Kendi kalemiz ve savunma
- [ ] Oyuncu kendi kalesini bölüm aralarında geliştirebilsin.
- [ ] Duvar dayanıklılığı, kule, zırh ve güçlendirilmiş temel yükseltmeleri.
- [x] Okçu kulesi satın alındığında oyuncu kalesinde görünür; ok animasyonu ve hedef hasarı gösterilir.\n- [ ] Savunma topu veya benzeri ek otomatik savunmalar.
- [ ] Savaş sonrası altın/onarım maliyetiyle hasarlı kaleyi onarma.
- [ ] Savunma yükseltmelerinin düşman zorluğu ve bölüm dengesiyle uyumlu olması.
- [ ] Savunma yerleşimi ve yükseltme ekranları küçük dokunmatik ekranlarda rahat kullanılmalı.

## Aşama 5 — Ekonomi, market ve ilerleme
- [ ] Marketin görsel tasarımını baştan ele al: net kategoriler, kaliteli kartlar, fiyat/özellik/önizleme ve satın alma geri bildirimi.
- [ ] Mancınık, mühimmat, duvar, kule ve savunma yükseltmeleri için anlaşılır yükseltme ağacı.
- [ ] Altın kazanma/harcama dengesini belirle; ödeme/gerçek para sistemi ekleme.
- [ ] Satın alma onayı, yetersiz altın uyarısı, seviye kilitleri ve yükseltme karşılaştırması.
- [ ] Bölüm ödülleri, yıldızlar, başarımlar, günlük görevler ve özel meydan okumalar.
- [ ] Kampanya bölüm sayısını ve bölüm sonu komutanlarını artır.
- [ ] Kayıt/ilerleme eski sürümden yeni sürüme güvenle taşınmalı.

## Aşama 6 — Görsel, ses ve mobil deneyim
- [ ] Ana menü, market, kale geliştirme ve bölüm seçme ekranlarını aynı kaliteli sanat yönünde birleştir.
- [ ] Savaşta daha belirgin kale animasyonları, yıkım, parçacık ve mühimmat efektleri.
- [ ] Epik/karanlık kuşatma müziği ve farklı savaş durumlarına uygun ses katmanları.
- [ ] Ses/müzik seviyesi, titreşim ve düşük performans modu ayarları.
- [x] Android geri tuşu ve görünür savaş menüsü eklendi; duraklatma menüsünden mağaza/ana menü erişimi sağlandı.\n- [ ] Küçük yatay ekranlarda taşma, üst üste binme ve dokunma hedefi sorunlarını gider.
- [ ] Düşük donanımlı cihazlarda kare hızı, bellek ve pil tüketimini ölç; efekt kalitesini dinamik ayarla.

## Aşama 7 — Son kalite kapısı ve yayın
- [ ] Tüm mevcut ve yeni smoke/regresyon testleri geçsin.
- [ ] Kayıt kaybı, mühimmatın erken bitmesi, tur sırası, AI çoklu atış ve market satın alma senaryolarını test et.
- [ ] Android debug derlemesi başarılı olsun.
- [ ] Gerçek Android cihazda yatay ekran, dokunmatik kontroller, ses, performans ve kayıt testi yap.
- [ ] Kullanıcıya değişiklik özeti ve test sonuçlarını sun.
- [ ] Kullanıcının açık onayı olmadan PR birleştirme veya main'e yayın yapma.

## Önceki geliştirmelerden kalan doğrulamalar
- [ ] Joystick bırakınca ateş, merkezde bırakınca iptal, ters yön ve tur sırası gerçek Android cihazda test edilsin.
- [ ] Ana menü müziği gerçek Android WebView'da doğrulansın.
- [ ] Ağır mühimmat menzil dengesi gerçek oyun bölümlerinde test edilsin.

## Güncel durum
- 2026-12-18: Kendi kale sisteminin ilk oynanabilir temeli eklendi: mağazada 3 seviyeli Kale Zırhı (%8/seviye hasar azaltma) ve 3 seviyeli Okçu Kulesi (her düşman atışından sonra otomatik karşı saldırı). Eski kayıtlardaki yükseltmeler korunacak şekilde eksik alanlar varsayılanlandı; yeni davranışlar için smoke testleri eklendi. Bu ilk savunma dilimidir; kule yerleşimi, onarım ve diğer savunmalar henüz tamamlanmadı.
- Aktif geliştirme tabanı: `feature/progression-modes-ammo-perf`, PR #7.
- PR #7 açık; `main` dalına birleştirme yapılmadı.
- Mevcut oyun Canvas + Vanilla JavaScript + Android WebView tabanlıdır.
- Son kayıtlı otomatik test sonucu 49/49; bu, gerçek Android cihaz testi değildir.
- Önceden üretilmiş debug APK, imzalı kurulu sürümün üzerine güncelleme olarak kurulamaz. Mevcut uygulamayı kaldırma önerilmez.
- Bir sonraki işlem: Aşama 0 denetimini tamamla; ardından Aşama 1'i küçük, test edilebilir parçalar halinde uygula.
