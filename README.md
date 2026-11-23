# SmartHospitalAI — Hastane İçi Akıllı Acil Müdahale Sistemi

**ISE 315 Yapay Zekaya Giriş | C# | 11 kişilik ekip | Hastane içi simülasyon**

## Bu repo ne durumda?
Bu depo, ekip üyelerinin kendi modüllerinde çalışmasına başlayabilmesi için kurulmuş **proje organizasyonu ve teknik planlama iskeletidir**. Modül klasörleri, C# proje tanımları ve sorumluluk alanları vardır. **Çalışan algoritmalar, gerçek GUI, derlenebilir tam uygulama veya bitmiş rapor henüz yoktur.** `.cs` dosyaları yorum içeren planlama yer tutucularıdır.

## İlk bakılacak dosyalar
- [Sistem akışı / modüller arası bağlantılar](docs/architecture.md)
- [Modül giriş ve çıkışları (taslak, bağlayıcı değil)](docs/module-contracts.md)
- [11 kişilik rol ve klasör sorumlulukları](docs/role-ownership.md)
- [Netleştirilmesi gereken ortak kararlar](docs/decision-log.md)
- [Hocanın kriterleri](docs/requirements-checklist.md)
- [Sentetik veri örnekleri](data/README.md)
- [Test planı](tests/README.md)

## Kod alanları
`src/SmartHospital.Core` ortak veri sözleşmeleri; `Agent` PEAS/harita; `Search` BFS, DFS **veya** IDS, UCS, Greedy ve A*; `Adversarial` kaynak paylaşımı Minimax/Alfa-Beta; `Inference` IF-THEN, zincirleme ve açıklama; `Fuzzy` Mamdani/Centroid; `Application` modüllerin çağrılması; `Simulation` senaryo/test yürütme. `UI` arayüz teknolojisi belirlenene kadar bir açıklama alanıdır.

Her modülün kendi `README.md` dosyası hangi rolün nereden veri alıp ne üretmesinin beklendiğini söyler. **Algoritmanın iç yaklaşımı ve opsiyonel yöntemler ilgili rolün kararıdır.**

## Henüz belirlenmeyen teknik konular
- **.NET sürümü seçilmedi.** `Directory.Build.props` içinde `TargetFramework` ayarlı değildir. Bu yüzden şu anda `dotnet build` çalışması beklenmez. Ekip kararı sonrası tek yerde eklenir.
- **Arayüz seçilmedi.** `src/SmartHospital.UI` altında henüz `.csproj` yoktur.
- **Test çatısı seçilmedi.** `tests` altında test planları vardır, çalıştırılabilir test projesi yoktur.
- Graf birimleri, ortak veri türlerinin imzaları, triyaj ölçeği, kaynak oyunu ve demo senaryoları ilgili rollerde netleşecek.

## GitHub katkı başlangıcı
Kendi GitHub hesabından gerçek katkı yap; başkasının dosyası ve özellikle ortak `Core` sözleşmeleri için ilgili rol sahipleriyle görüş. Branch ve Pull Request düzeni henüz ekip kararıdır; repo yöneticisi daha sonra belirleyecektir. Commit geçmişi gerçek çalışmaları göstermeli, sahte zamanlama yapılmamalı.

## Akademik ve güvenlik notu
Bu klasör yapısı uygulama/rapor teslimi değildir. Algoritmalar, test bulguları ve rapor içerikleri öğrenciler tarafından hazırlanmalı ve teknik savunmada açıklanabilmelidir. Veri örnekleri tamamen kurgusaldır; gerçek hasta verisi yüklemeyin. Orijinal ödev 10 kişilik ekip dediğinden 11 kişilik ekip için hocanın onayı doğrulanmalıdır.
