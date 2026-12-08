
"""

peas_analizi.py — Modül 1: Ajan & PEAS Analizi

"""


def peas_yazdir() -> None:
    print("╔══════════════════════════════════════════════════════════════════╗")
    print("║           MODÜL 1 — AJAN & PEAS ANALİZİ                         ║")
    print("╚══════════════════════════════════════════════════════════════════╝")
    print()

    _acil_koordinator_peas()
    print()
    _robot_peas()
    print()
    _ortam_karakterizasyonu()


# ── Ajan 1: Acil Müdahale Koordinatörü ──────────────────────────────

def _acil_koordinator_peas() -> None:
    print("┌─────────────────────────────────────────────────────────────────┐")
    print("│  AJAN 1: Acil Müdahale Koordinatörü                            │")
    print("└─────────────────────────────────────────────────────────────────┘")
    print()

    print("  [P] PERFORMANCE MEASURE (Başarı Ölçütleri)")
    print("  ─────────────────────────────────────────────")
    print("  • Hastanın hedef birime ulaşma süresi (dakika)")
    print("  • Rota maliyeti (toplam maliyet birimi — fiziksel mesafe + soyut cezalar)")
    print("  • Doğru birime yönlendirme oranı (%)")
    print("  • Kaynak çakışması olmadan gerçekleştirilen sevk sayısı")
    print("  • Kritik hasta (Kırmızı) için rota hesaplama süresi: <1 saniye (sistem yanıt süresi)")
    print("  • Kritik hasta (Kırmızı) için önerilen hedefe ulaşma süresi: <5 dakika (klinik hedef)")
    print()

    print("  [E] ENVIRONMENT (Ortam)")
    print("  ─────────────────────────────────────────────")
    print("  • 2 katlı hastane yerleşkesi (25 düğüm, 31 fiziksel bağlantı / 62 yönlü kenar)")
    print("  • Dinamik ortam: yol bağlantıları engeller nedeniyle kapatılabilir veya yeniden açılabilir")
    print("  • Çoklu ajan: diğer koordinatörler ve robot ajanlarla paylaşımlı")
    print("  • Kısmi gözlemlenebilir: tüm odaların anlık durumu bilinmeyebilir")
    print()

    print("  [A] ACTUATORS (Eyleyiciler)")
    print("  ─────────────────────────────────────────────")
    print("  • Rota komutunu robota/personele iletme")
    print("  • Yatak/ameliyathane rezervasyonu yapma")
    print("  • Triyaj öncelik sırası oluşturma")
    print("  • Acil alarm tetikleme")
    print("  • Personel yönlendirme mesajı gönderme")
    print()

    print("  [S] SENSORS — Veri Kaynağına Göre Sınıflandırma")
    print("  ─────────────────────────────────────────────")
    print("  ► Hasta Kayıt Sistemi (HIS):")
    print("    • Yaş, kimlik, geçmiş tanı ve ilaç bilgisi")
    print("  ► Klinik Ölçüm Cihazları (fiziksel sensör):")
    print("    • Ateş (°C), tansiyon (mmHg), nabız (bpm)")
    print("  ► Hasta Değerlendirmesi (klinisyen girişi):")
    print("    • Ağrı seviyesi (0-10 skalası)")
    print("  ► Hastane Bilgi Sistemi (HBS):")
    print("    • Yatak doluluk durumu (YBÜ, genel koğuş)")
    print("    • Ameliyathane müsaitliği")
    print("  ► Personel Yönetim Sistemi:")
    print("    • Acil ekip ve cerrah müsaitlik durumu")
    print("  ► Konum Takip Sistemi:")
    print("    • Mevcut robot/ajan konum bilgisi")
    print()

    print("  [I] İŞLENMİŞ BİLGİLER — Modüllerden Gelen Çıktılar")
    print("  ─────────────────────────────────────────────")
    print("  • Triyaj kategorisi: Yeşil / Sarı / Turuncu / Kırmızı")
    print("    → Ham ölçümlerden Bulanık Mantık Modülü (Modül 5) tarafından üretilir.")
    print("    → Fiziksel sensörün doğrudan ölçtüğü bir veri değil,")
    print("      işlenmiş/çıkarsamalı bir sonuçtur.")
    print("  • Rota önerisi (Arama Algoritmaları Modülü çıkışı)")
    print("  • Kaynak tahsis kararı (Minimax / Alfa-Beta Modülü çıkışı)")
    print()


# ── Ajan 2: Otonom İlaç/Sedye Robotu ────────────────────────────────

def _robot_peas() -> None:
    print("┌─────────────────────────────────────────────────────────────────┐")
    print("│  AJAN 2: Otonom İlaç / Sedye Robotu                            │")
    print("└─────────────────────────────────────────────────────────────────┘")
    print()

    print("  [P] PERFORMANCE MEASURE (Başarı Ölçütleri)")
    print("  ─────────────────────────────────────────────")
    print("  • Teslimat süresi: başlangıçtan hedefe ulaşma süresi")
    print("  • Engelsiz geçiş oranı: koridor tıkanıklığı yaratmama")
    print("  • Pil verimliliği: görev sırasında pil tüketimini düşük tutma")
    print("  • Görev tamamlama oranı (başarılı teslimat / toplam görev)")
    print()

    print("  [E] ENVIRONMENT (Ortam)")
    print("  ─────────────────────────────────────────────")
    print("  • Hastane koridorları ve odaları (fiziksel alan)")
    print("  • Dinamik engeller: hasta, personel, sedye trafiği")
    print("  • Asansör erişimi (merdivenler robot için kullanılamaz — fiziksel kısıt)")
    print("  • Stokastik: koridor yoğunluğu önceden tahmin edilemez")
    print()

    print("  [A] ACTUATORS (Eyleyiciler)")
    print("  ─────────────────────────────────────────────")
    print("  • İleri/geri/sağ/sol hareket motorları")
    print("  • Asansör çağırma ve kullanma mekanizması")
    print("  • Kapı açma mekanizması/kolu (fiziksel eyleyici)")
    print("  • Sesli/görsel uyarı sistemi (yol açma)")
    print("  • Teslimat tamamlandı bildirimi (koordinatöre mesaj)")
    print()

    print("  [S] SENSORS — Fiziksel Sensörler")
    print("  ─────────────────────────────────────────────")
    print("  • LIDAR / ultrasonik mesafe sensörü (engel algılama)")
    print("  • Kapı durum sensörü (açık / kapalı algılama)")
    print("  • Konum sensörü (mevcut düğüm/koridor bilgisi)")
    print("  • Pil seviyesi sensörü")
    print("  • Yük sensörü (sedye/ilaç taşıyıp taşımadığı)")
    print()

    print("  [C] KOORDİNATÖRDEN ALINAN İLETİŞİM VERİSİ")
    print("  ─────────────────────────────────────────────")
    print("  • Hedef düğüm bilgisi (atanan görev)")
    print("  • Hesaplanmış rota (düğüm dizisi)")
    print("    → Bu veriler fiziksel sensör ölçümü değil,")
    print("      koordinatör ajanından gelen iletişim çıktısıdır.")
    print()


# ── Ortam Karakterizasyonu ──────────────────────────────────────────

def _ortam_karakterizasyonu() -> None:
    print("┌─────────────────────────────────────────────────────────────────┐")
    print("│  ORTAM KARAKTERİZASYONU                                        │")
    print("└─────────────────────────────────────────────────────────────────┘")
    print()

    ozellikler = [
        ("Gözlemlenebilirlik",
         "KISMİ GÖZLEMLENEBİLİR",
         "Tüm odaların anlık doluluk durumu her zaman bilinemez.\n"
         "   Robot sensörlerinin menzili sınırlıdır."),

        ("Determinizm",
         "STOKASTİK",
         "Koridor yoğunluğu ve anlık engeller önceden kesin olarak\n"
         "   bilinemez; rastlantısallık içerir."),

        ("Zaman yapısı",
         "ARDIŞIK (Sequential)",
         "Mevcut karar (hangi rotayı seç, hangi odaya sevk et)\n"
         "   gelecekteki durumları ve kararları doğrudan etkiler."),

        ("Dinamiklik",
         "DİNAMİK",
         "Ajan karar verirken hastane bağlantıları engeller nedeniyle\n"
         "   geçici olarak kapatılabilir veya tekrar açılabilir. Bu durumda rota yeniden hesaplanabilir."),

        ("Süreklilik",
         "AYRIK (Discrete)",
         "Durum uzayı düğümlerle (odalar, koridorlar) modellenmiştir;\n"
         "   her adım bir düğümden komşuya geçiştir."),

        ("Ajan sayısı",
         "ÇOKLU AJAN (Multi-Agent)",
         "Koordinatör ajanı ile robot(lar) eş zamanlı çalışır.\n"
         "   Paylaşımlı kaynaklar (ameliyathane, YBÜ) için rekabet söz konusudur."),
    ]

    for ozellik, deger, gerekce in ozellikler:
        print(f"  ● {ozellik:<22} → {deger}")
        print(f"   {gerekce}")
        print()
