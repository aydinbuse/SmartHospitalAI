# smarthospital.fuzzy — Rol 9

**Amaç:** Belirsiz vital bulguların bulanık triyaj simülasyonu.

**Beklenen girdiler:** Önerilen klinik giriş parametreleri ve ölçü birimleri, sentetik hasta verisi.

**Beklenen çıktılar:** Üyelik, Mamdani min-max çıkarımı, Centroid hesaplı risk/aciliyet katsayısı.

**Başlangıç görevi:** Üçgen/yamuk tercihini ve risk ölçeğini rol 9 belirler; tüketen modüllerle paylaşır.

Ortak veri noktaları için [veri sözleşmelerine](../../../docs/module-contracts.md), genel akış için [mimariye](../../../docs/architecture.md) bakın. Bulanık triyaj modülünün Python kodları ve testleri geliştirilmektedir. Üyelik fonksiyonları, Mamdani çıkarımı ve Centroid hesaplamaları Rol 9'un sorumluluğundadır.
