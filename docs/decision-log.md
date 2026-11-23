# Açık kararlar ve mimari karar defteri — Rol 1

## Başlamayı durdurmayacak ama erken netleşmesi gereken kararlar
| Konu | Durum | Görüşülecek roller | Etkisi |
|---|---|---|---|
| 11 kişilik ekip için hoca onayı | **Bekliyor** (yönergede 10 kişi yazıyor) | Rol 1 + hoca | Resmî rol tablosu |
| Hedef .NET sürümü | **Bekliyor** | 1, 10, 11 ve ekip | `Directory.Build.props` ve derleme |
| GitHub çalışma biçimi (branch/PR) | **Bekliyor** | Ekip | Birleştirme ve katkı takibi |
| Ortak graf türü ve maliyet birimleri | **Bekliyor** | 2–4, 11 | Arama ve rota metrikleri |
| Hasta girdi alanları/ölçü birimleri | **Bekliyor** | 7–9, 10–11 | Triyaj + çıkarım uyumu |
| Ortak C# veri sözleşmeleri | **Bekliyor** | 1 koordine eder, tüketen roller | Modül entegrasyonu |

## Modül sahiplerinin seçmesi gerekenler — rol 1 karar vermez
| Konu | Seçim sahibi |
|---|---|
| DFS **veya** IDS | 3 |
| Uygun Manhattan/SLD sezgisel seçimi | 4 (graf için 2 ile) |
| İleri **veya** geri zincirleme | 8 (bilgi tabanı için 7 ile) |
| Üçgen/yamuk üyelik fonksiyonlarının seçimi/tasarımı | 9 |
| Minimax kaynak oyunu, hamle, statik değerlendirme | 5 ve 6 |
| Klinik IF-THEN kuralları ve çatışma öncelikleri | 7 ve 8 |
| Hastane haritasının detayları | 2 (3 ve 4 ile uyumlu) |

## Sonraki aşamada netleşecekler
- GUI teknolojisi: **rol 10 önerir**, ekipçe paylaşılır; UI projesi daha sonra açılır.
- Test kütüphanesi: **rol 11 önerir**; test projeleri sonra oluşturulur.
- Simülasyon senaryolarının ayrıntıları: 11, ilgili modül sahipleriyle.

## Karar kaydı şablonu
**Tarih:**  
**Konu:**  
**Tercihler:**  
**Seçilen:**  
**Gerekçe:**  
**Etkilenen dosyalar:**  
**Karara katılanlar:**
