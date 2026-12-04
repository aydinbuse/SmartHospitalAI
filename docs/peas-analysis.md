# PEAS ve Ajan Çevresi — Rol 2

## 1. Acil Müdahale Koordinatörü

### Performance (Başarı Ölçütleri)

- Hastanın hedef sağlık birimine mümkün olan en kısa sürede ulaştırılması.
- Toplam rota maliyetinin düşük tutulması.
- Hastanın doğru sağlık birimine yönlendirilmesi.
- Yatak, ameliyathane ve personel gibi kaynakların çakışma yaşanmadan kullanılabilmesi.
- Kritik durumdaki hastalar için hızlı rota hesaplanması.
- Acil müdahale sürecinde gereksiz zaman kaybının önlenmesi.

### Environment (Ortam)

- İki katlı hastane yerleşkesi.
- 25 düğüm ve 31 çift yönlü fiziksel bağlantıdan oluşan hastane grafı.
- Acil servis, triyaj, müdahale odaları, radyoloji, laboratuvar, yoğun bakım ve ameliyathane gibi birimler.
- Yatak ve ameliyathane gibi sınırlı kaynakların bulunduğu hastane ortamı.
- Robotlar, sağlık personeli ve diğer koordinatörlerle paylaşılan çalışma ortamı.
- Koridor ve bağlantıların kullanılabilirlik durumunun değişebildiği dinamik ortam.

### Actuators (Eyleyiciler)

- Robot veya sağlık personeline rota ve yönlendirme komutu gönderme.
- Hastayı uygun sağlık birimine yönlendirme.
- Yatak ve ameliyathane rezervasyonu gerçekleştirme.
- Hastaların triyaj öncelik sırasını belirleme.
- Acil durumlarda alarm oluşturma.
- Sağlık personeline yönlendirme ve bilgilendirme mesajı gönderme.

### Sensors (Algılayıcılar / Veri Kaynakları)

- **Hasta Kayıt Sistemi (HIS):** Hastanın yaşı, geçmiş tanıları ve ilaç bilgileri.
- **Klinik Ölçüm Cihazları:** Ateş, tansiyon ve nabız değerleri.
- **Klinisyen Girişi:** Hastanın ağrı seviyesi ve klinik değerlendirmesi.
- **Hastane Bilgi Sistemi (HBS):** Yatak doluluk ve ameliyathane müsaitlik bilgileri.
- **Personel Yönetim Sistemi:** Sağlık personelinin ve acil müdahale ekiplerinin müsaitlik durumu.
- **Konum Takip Sistemi:** Robotların ve ilgili ajanların mevcut konum bilgileri.
- **Diğer Modüllerin Çıktıları:** Triyaj kategorisi, arama algoritmalarından gelen rota önerileri ve kaynak tahsis kararları.

## 2. Otonom İlaç / Sedye Robotu

### Performance (Başarı Ölçütleri)

- Başlangıç noktasından hedef noktaya mümkün olan en kısa sürede ulaşılması.
- İlaç veya sedye teslimatının başarıyla tamamlanması.
- Koridorlardaki engellerden güvenli şekilde kaçınılması.
- Gereksiz hareketlerin ve enerji tüketiminin azaltılması.
- Robotun fiziksel hareket kısıtlarına uygun rota izlemesi.
- Görev sırasında diğer hastane kullanıcılarının hareketini engellememesi.

### Environment (Ortam)

- Hastanenin koridorları, odaları ve kat geçiş noktaları.
- Hareket hâlindeki hastalar, sağlık personeli ve diğer robotlardan oluşan dinamik çevre.
- Asansör bağlantıları ve robotun kullanamadığı merdiven bağlantıları.
- Geçici olarak kapanabilen koridor ve kapılar.
- Önceden kesin olarak bilinmeyen koridor yoğunluğu ve engeller.

### Actuators (Eyleyiciler)

- İleri, geri, sağ ve sol hareket motorları.
- Asansör çağırma ve kullanma mekanizması.
- Kapı açma mekanizması.
- Sesli ve görsel uyarı sistemi.
- Teslimat tamamlandığında koordinatör ajana bildirim gönderme.

### Sensors (Algılayıcılar)

- **LIDAR / Ultrasonik Mesafe Sensörleri:** Çevredeki engellerin ve nesnelerin algılanması.
- **Kapı Durum Sensörü:** Kapıların açık veya kapalı olduğunun belirlenmesi.
- **Konum Sensörü:** Robotun bulunduğu düğümün veya koridorun belirlenmesi.
- **Pil Seviyesi Sensörü:** Robotun mevcut enerji seviyesinin izlenmesi.
- **Yük Sensörü:** Robotun ilaç veya sedye taşıma durumunun belirlenmesi.
- **Koordinatör İletişimi:** Atanan hedef düğüm ve hesaplanmış rota bilgilerinin alınması.

## 3. Ortam Karakterizasyonu ve Gerekçeler

### Gözlemlenebilirlik: Kısmi Gözlemlenebilir

Ajanlar hastanenin bütün durum bilgilerine her zaman erişemez. Örneğin robotun sensörleri yalnızca belirli bir mesafedeki engelleri algılayabilir. Yatak dolulukları ve personel müsaitlikleri de ilgili sistemlerden güncel olarak alınmalıdır. Bu nedenle ortam kısmi gözlemlenebilir olarak değerlendirilir.

### Determinizm: Stokastik

Hastanedeki hasta hareketleri, koridor yoğunluğu ve beklenmeyen engeller önceden kesin olarak tahmin edilemez. Aynı rota seçilse bile farklı zamanlarda farklı geçiş süreleri oluşabilir. Bu nedenle ortam stokastik olarak değerlendirilir.

### Zaman Yapısı: Ardışık (Sequential)

Ajanların verdiği kararlar sonraki durumları etkiler. Örneğin seçilen bir rota, robotun sonraki konumunu ve ulaşabileceği seçenekleri belirler. Hastanın bir sağlık birimine yönlendirilmesi de sonraki kaynak tahsisi kararlarını etkileyebilir.

### Dinamiklik: Dinamik

Ajanlar karar verirken hastane ortamı değişmeye devam eder. Yeni hastalar gelebilir, koridorlar kapanabilir, kapılar açılıp kapanabilir ve kaynakların kullanılabilirliği değişebilir. Bu nedenle ortam dinamiktir.

### Süreklilik: Ayrık (Discrete)

Hastane ortamı, odalar, koridorlar ve kat geçiş noktaları gibi belirli düğümler üzerinden modellenmiştir. Ajanlar bir düğümden diğerine geçerek hareket eder. Bu nedenle geliştirilen durum uzayı grafı ayrık yapıdadır.

### Ajan Sayısı: Çoklu Ajan (Multi-Agent)

Sistemde acil müdahale koordinatörü ve otonom robot gibi birden fazla ajan bulunmaktadır. Bu ajanlar aynı hastane ortamını paylaşır ve görevlerini yerine getirirken birbirleriyle iletişim kurabilir. Özellikle ortak kaynakların kullanımı ve görev koordinasyonu açısından çoklu ajan yapısı gereklidir.