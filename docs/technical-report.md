
# SmartHospitalAI — Teknik Proje Raporu

**Akıllı Hastane ve Otonom Acil Müdahale Sistemi**

**Üniversite:** Sakarya Üniversitesi  
**Ders:** ISE 315 — Yapay Zekâya Giriş  
**Dönem:** 2026-2027 Güz Dönemi

## Ekip Üyeleri ve Görev Dağılımı

| Rol | Ad Soyad | Öğrenci Numarası | Görev |
|---|---|---|---|
| 1 | Buse Aydın | B251200350 | Proje Koordinasyonu ve Sistem Mimarisi |
| 2 | | | Ajan ve Durum Uzayı Modelleme |
| 3 | | | Bilgisiz Arama Algoritmaları |
| 4 | | | Bilgili Arama Algoritmaları |
| 5 | | | Rekabetçi Arama ve Minimax |
| 6 | | | Alfa-Beta Budama ve Analiz |
| 7 | | | Mantıksal Bilgi Tabanı |
| 8 | | | Çıkarım Motoru ve Açıklama Mekanizması |
| 9 | | | Bulanık Denetim ve Matematiksel Modelleme |
| 10 | | | Web Arayüzü ve Görselleştirme |
| 11 | | | Sistem Entegrasyonu, Simülasyon ve Test |

## 1. Projenin Amacı

Bu proje, hastane içerisinde karşılaşılabilecek acil müdahale, hasta önceliklendirme, rota planlama ve sınırlı kaynakların dağıtılması gibi problemlerin yapay zekâ yöntemleriyle ele alınması amacıyla geliştirilmiştir.

Arama algoritmaları, rekabetçi karar verme yöntemleri, mantıksal çıkarım ve bulanık mantık yöntemleri ortak bir sistemde birleştirilmiştir. Geliştirilen web arayüzü üzerinden farklı hasta senaryolarının ve algoritma sonuçlarının incelenmesi sağlanmıştır.

## 2. Sistem Mimarisi ve Proje Koordinasyonu

**Sorumlu: Rol 1 — Buse Aydın**

### 2.1. Proje Organizasyonu

Projenin başlangıcında ekip içerisindeki roller ve sorumluluk alanları belirlenmiştir. Modüllerin birbirinden bağımsız geliştirilebilmesi için GitHub deposu ve temel proje yapısı oluşturulmuştur.

Ekip üyelerinin çalışmalarını ayrı branch'ler üzerinden yürütmesi ve Pull Request yöntemiyle ortak proje yapısına dahil etmesi sağlanmıştır.

### 2.2. Sistem Mimarisi

Geliştirme dili olarak Python tercih edilmiş ve modüler bir paket yapısı oluşturulmuştur.

| Paket | Görevi |
|---|---|
| agent | Ajan tasarımı ve hastane grafı |
| search | Bilgili ve bilgisiz arama algoritmaları |
| adversarial | Minimax ve Alfa-Beta budama |
| inference | Bilgi tabanı ve mantıksal çıkarım |
| fuzzy | Bulanık mantık ve hasta triyajı |
| application | Modüller arası entegrasyon |
| simulation | Simülasyon ve algoritma karşılaştırmaları |
| ui | Web arayüzü |

Modüllerin Application katmanı üzerinden ortak senaryolarla çalıştırılması ve elde edilen sonuçların web arayüzüne aktarılması sağlanmıştır.

### 2.3. Geliştirme Süreci ve Koordinasyon

Geliştirme sürecinde Python paket mimarisi yeniden düzenlenmiş, dosya konumları ve import bağlantıları güncellenmiştir.

Ekip üyelerinin çalışmaları kontrol edilmiş, modüllerin birleştirilmesi sırasında ortaya çıkan sorunların ilgili rol sorumlularıyla birlikte giderilmesi sağlanmıştır.

Son aşamada proje dokümantasyonu ve README dosyaları güncellenerek çalışmalar main branch'inde birleştirilmiştir. Yapılan genel test çalıştırmasında 62 testin tamamı başarılı sonuç vermiştir.

### 2.4. Rol Kapsamında Gerçekleştirilen Çalışmalar

- GitHub deposunun ve proje yapısının oluşturulması.
- Python paket mimarisinin düzenlenmesi.
- Branch ve Pull Request süreçlerinin yönetilmesi.
- Ekip içi koordinasyonun sağlanması.
- Modüllerin birleştirilmesi ve entegrasyon sürecinin takibi.
- Proje dokümantasyonunun güncellenmesi.
- Genel sistem kontrollerinin ve testlerin gerçekleştirilmesi.

## 3. Ajan Mimarisi, PEAS ve Durum Uzayı

**Sorumlu: Rol 2**

### 3.1. Problem Formülasyonu ve Ajan Tasarımı

### 3.2. PEAS Analizi

| PEAS Bileşeni | Açıklama |
|---|---|
| Performance Measure — Performans Ölçütü | |
| Environment — Ortam | |
| Actuators — Eyleyiciler | |
| Sensors — Algılayıcılar | |

### 3.3. Ortam Karakterizasyonu

- Tam veya kısmi gözlemlenebilirlik
- Deterministik veya stokastik yapı
- Epizodik veya ardışık yapı
- Statik veya dinamik ortam
- Tek veya çoklu ajan yapısı

### 3.4. Hastane Graf Modeli ve Durum Uzayı

### 3.5. Uygulama Detayları ve Bireysel Katkılar

## 4. Bilgisiz Arama Algoritmaları

**Sorumlu: Rol 3**

### 4.1. Genişlik Öncelikli Arama (BFS)

### 4.2. Derinlik Öncelikli Arama (DFS)

### 4.3. Yinelemeli Derinleşen Arama (IDS)

### 4.4. Eşit Maliyetli Arama (UCS)

### 4.5. Kullanılan Veri Yapıları ve OPEN/CLOSED Listeleri

### 4.6. Test Sonuçları ve Algoritma Karşılaştırmaları

### 4.7. Bireysel Katkılar

## 5. Bilgili Arama Algoritmaları

**Sorumlu: Rol 4**

### 5.1. Greedy Best-First Search

### 5.2. A* Algoritması

### 5.3. Sezgisel Fonksiyonlar

Manhattan ve kuş uçuşu mesafe (SLD) metriklerinin matematiksel formülleri, kullanım amaçları ve algoritma performansına etkileri açıklanmalıdır.

### 5.4. OPEN/CLOSED Listeleri

### 5.5. Arama Algoritmalarının Genel Karşılaştırması

Rol 3 ve Rol 4 tarafından ortak olarak doldurulacaktır. Aynı başlangıç, hedef ve ortam koşullarında elde edilen gerçek ölçüm sonuçları kullanılmalıdır.

**Senaryo:**

**Başlangıç noktası:**

**Hedef noktası:**

| Algoritma | Toplam Yol Maliyeti | Genişletilen Düğüm Sayısı | İşlem Süresi (ms) |
|---|---:|---:|---:|
| BFS | | | |
| DFS | | | |
| IDS | | | |
| UCS | | | |
| Greedy Best-First | | | |
| A* | | | |

### 5.6. Sonuçların Değerlendirilmesi

### 5.7. Bireysel Katkılar

## 6. Kritik Kaynak Dağıtımı ve Minimax

**Sorumlu: Rol 5**

### 6.1. İki Oyunculu Sıfır Toplamlı Oyun Modeli

### 6.2. Oyun Ağacı, Oyuncular ve Hamleler

### 6.3. Minimax Algoritmasının Çalışma Mantığı

### 6.4. Uygulama ve Örnek Senaryo

### 6.5. Test Sonuçları ve Bireysel Katkılar

## 7. Alfa-Beta Budama ve Performans Analizi

**Sorumlu: Rol 6**

### 7.1. Alfa-Beta Budama Algoritması

### 7.2. Derinlik Sınırı ve Statik Değerlendirme Fonksiyonu

### 7.3. Minimax ve Alfa-Beta Karşılaştırması

Aynı oyun ağacında ve aynı derinlik sınırında elde edilen sonuçlar karşılaştırılmalıdır.

| Ölçüt | Minimax | Alfa-Beta |
|---|---:|---:|
| Oyun değeri | | |
| Ziyaret edilen düğüm sayısı | | |
| İşlem süresi (ms) | | |

**Budanan düğüm sayısı:**

**Arama tasarrufu (%):**

### 7.4. Sonuçların Değerlendirilmesi

### 7.5. Bireysel Katkılar

## 8. Mantıksal Bilgi Tabanı

**Sorumlu: Rol 7**

### 8.1. Tıbbi Olgular ve Kullanılan Hasta Parametreleri

### 8.2. IF-THEN Kuralları ve Modus Ponens

### 8.3. Kural Tabanının Yapısı ve Örnek Kurallar

### 8.4. Kural Önceliklendirme ve Çakışma Çözümü

### 8.5. Uygulama Detayları ve Bireysel Katkılar

## 9. Çıkarım Motoru ve Açıklama Mekanizması

**Sorumlu: Rol 8**

### 9.1. İleriye Doğru Zincirleme (Forward Chaining)

### 9.2. Geriye Doğru Zincirleme (Backward Chaining)

### 9.3. Kuralların İşletilmesi ve Sonuç Üretimi

### 9.4. Açıklama Mekanizması (Explanation Facility)

### 9.5. Örnek Hasta Senaryosu ve Adım Adım Çıkarım

Hasta olguları, tetiklenen kurallar, çıkarım adımları ve ulaşılan sonucun gerekçesi açıklanmalıdır.

### 9.6. Test Sonuçları ve Bireysel Katkılar

## 10. Bulanık Mantık ve Triyaj Sistemi

**Sorumlu: Rol 9**

### 10.1. Giriş ve Çıkış Değişkenleri

### 10.2. Üyelik Fonksiyonları ve Matematiksel Formüller

### 10.3. Bulanıklaştırma (Fuzzification)

### 10.4. Bulanık Kural Tabanı

### 10.5. Mamdani Min-Max Çıkarım Yöntemi

### 10.6. Centroid Durulaştırma Yöntemi

### 10.7. Örnek Hasta Senaryosu ve Aciliyet Hesabı

### 10.8. Test Sonuçları ve Bireysel Katkılar

## 11. Web Arayüzü ve Görselleştirme

**Sorumlu: Rol 10**

### 11.1. Kullanılan Teknolojiler ve Arayüz Tasarımı

### 11.2. Modül Ekranları ve Kullanıcı Etkileşimi

### 11.3. Application Katmanı ile Veri Bağlantısı

### 11.4. Grafikler ve Algoritma Sonuçlarının Görselleştirilmesi

### 11.5. Canlı Demo ve Ekran Görüntüleri

### 11.6. Bireysel Katkılar

## 12. Sistem Entegrasyonu, Simülasyon ve Testler

**Sorumlu: Rol 11**

### 12.1. Application Katmanının Yapısı

### 12.2. Modüller Arası Veri Akışı

### 12.3. Hasta Verilerinin Üretilmesi ve Simülasyon

### 12.4. Demo Senaryoları

### 12.5. Birim ve Entegrasyon Testleri

### 12.6. Test Sonuçları ve Genel Sistem Performansı

| Test Grubu | Toplam Test | Başarılı | Başarısız |
|---|---:|---:|---:|
| Ajan ve hastane grafı | | | |
| Bilgisiz arama | | | |
| Bilgili arama | | | |
| Bulanık triyaj | | | |
| Sistem entegrasyonu | | | |
| Toplam | | | |

### 12.7. Bireysel Katkılar

## 13. Genel Değerlendirme ve Sonuç

Proje kapsamında beş temel yapay zekâ modülü ortak bir hastane simülasyonunda birleştirilmiştir. Hastane içi rota planlama, kritik kaynak dağıtımı, mantıksal çıkarım ve hasta önceliklendirme süreçleri farklı yapay zekâ yöntemleriyle ele alınmıştır.

Geliştirilen modüller web arayüzüne entegre edilmiş ve farklı senaryolar üzerinden algoritma sonuçlarının karşılaştırılması sağlanmıştır. 

Proje sonucunda farklı yapay zekâ yöntemlerinin birlikte çalışabildiği, modüler ve geliştirilebilir bir simülasyon sistemi ortaya çıkarılmıştır. 

## 14. Kaynakça

Her ekip üyesi kendi bölümünde yararlandığı kaynakları eklemelidir.

## 15. Proje Deposu ve Katkı Geçmişi

- [GitHub Proje Deposu](https://github.com/aydinbuse/SmartHospitalAI)
- [Commit Geçmişi](https://github.com/aydinbuse/SmartHospitalAI/commits/main/)
- [Ekip Katkıları](https://github.com/aydinbuse/SmartHospitalAI/graphs/contributors)
