# SmartHospital.Application — Rol 11 (Entegrasyon)

**Amaç:** UI ve demo senaryolarını bağımsız modüllere yönlendirmek ve sonuçları UI için tek bir birleşik sonuçta toplamak. UI, modülleri doğrudan çağırmaz; sadece bu katmandaki fonksiyonları çağırır.

**Dosya:** `integration.py`

## Akış

    Hasta ──> run_inference (Rol 7–8) ──> run_triage (Rol 9) ──> run_route (Rol 2 + Rol 4)
    Hasta listesi ──> run_resource_game (Rol 5–6)

Inference ilk sırada çalışır: hasta verisini doğrular ve `required_resource` değerini üretir. Fuzzy ve rota bu değeri kullanır.

## UI için fonksiyonlar

| Fonksiyon | Girdi | Çıktı (dict) |
|---|---|---|
| `run_case(patient, agent_type="koordinator")` | Tek hasta | `patient_id`, `valid`, `errors`, `inference`, `triage`, `route` |
| `run_scenario(patients, depth=4, agent_type="koordinator")` | Hasta listesi | `patient_count`, `cases` (her hasta için `run_case` sonucu), `resource_game` |
| `run_inference(patient)` | Tek hasta | aşağıya bakın |
| `run_triage(patient, required_resource)` | Tek hasta + kaynak | aşağıya bakın |
| `run_resource_game(patients, depth=4)` | Hasta listesi | aşağıya bakın |
| `run_route(required_resource, triage_color, agent_type="koordinator")` | Kaynak + triyaj rengi | aşağıya bakın |

Hasta formatı Inference (Rol 7) ile aynıdır: `patient_id`, `case_type` (`acil` / `planlı`), `age`, `temperature`, `pulse`, `pain`, `systolic_bp`, `symptoms`. Rastgele hasta için `src/SmartHospital.Simulation/patient_generator.py` kullanılabilir.

## Dönen alanlar

**`run_inference` → Modül 4 sayfası**
- `valid`, `errors`: Hasta verisi geçersizse `valid = False` ve hata listesi döner, diğer modüller çalıştırılmaz.
- `facts`: Başlangıç gerçekleri + çıkarılan gerçekler.
- `required_resource`: Çıkarılan sonuç / hedef kaynak (`acil müdahale`, `ameliyathane` veya `None`).
- `steps`: Tetiklenen kurallar sırasıyla; her adımda `rule_id`, `if`, `then`, `priority`.
- `backward_proven`: İleri zincirlemenin bulduğu sonuç geri zincirleme ile de kanıtlandı mı?
- `explanation`: Rol 8'in açıklama modülünden gelen metin.

**`run_triage` → Modül 5 sayfası** (Rol 9'un `to_full_dict()` çıktısı)
- `urgency_score` (0–100), `urgency_level` (Low / Medium / High / Critical), `triage_color` (Yeşil / Sarı / Turuncu / Kırmızı), `case_type`, `required_resource`, `clipped_outputs`, `rule_trace`, `input_memberships` (ateş, nabız, ağrı ve sistolik KB için üyelik dereceleri).

**`run_resource_game` → Modül 3 sayfası** (Rol 6'nın `gui_icin_karar_analizi()` çıktısı)
- `competition`: Oyun çalıştı mı?
- `competitors`: Yarışan hastalar (`patient_id`, `urgency_score`, `required_resource`).
- `competition = False` ise sadece `message` ve `competitors` döner.
- `competition = True` ise ayrıca: `onerilen_kaynak`, `optimal_fayda_puani`, `minimax_dugum_sayisi`, `alpha_beta_dugum_sayisi`, `budanan_dugum_sayisi`, `arama_tasarrufu_yuzde`, `alfa_kesme_sayisi`, `beta_kesme_sayisi`, `tutarli_mi`, süreler.

**`run_route` → Modül 2 sayfası** (Rol 4'ün A* sonucu)
- `start`, `goal`, `goal_label`, `agent_type`, `found`, `route`, `cost`, `expanded_nodes`, `time_ms`.

## Entegrasyon kararları

1. **Kaynak gerektirmeyen hasta oyuna girmez.** Inference `required_resource` üretmediyse hasta kaynak için yarışmaz. Yarışan hasta sayısı 2'den azsa oyun çalıştırılmaz ve açıklama mesajı döner.
2. **Rota başlangıcı `triyaj`** (UI `navigation.py` ile aynı).
3. **Hedef seçimi: önce kaynak, sonra renk.** Inference bir kaynak bulduysa hedefi kaynak belirler. Göğüs ağrısı gibi belirtisi olan hasta, ölçümleri normal olsa bile bekleme salonuna gönderilmez.

| Durum | Harita düğümü | Gösterilen ad |
|---|---|---|
| Kaynak "ameliyat" içeriyor | `ameliyat1` | Ameliyathane |
| Kaynak "yoğun bakım" içeriyor | `ybu` | Yoğun Bakım |
| Diğer kaynaklar (`acil müdahale`) | `mudahale1` | Kırmızı Alan |
| Kaynak yok, renk Kırmızı / Turuncu | `mudahale1` | Kırmızı Alan |
| Kaynak yok, renk Sarı | `mudahale2` | Sarı Alan |
| Kaynak yok, renk Yeşil | `bekleme` | Yeşil Alan |

## Bekleyenler

- Altı arama algoritmasının karşılaştırması: Rol 3'ün dosya yerleşimi düzeltildikten sonra eklenecek.

Testler: `tests/SmartHospital.Integration.Tests/`. Ortak veri noktaları için [veri sözleşmelerine](../../docs/module-contracts.md), genel akış için [mimariye](../../docs/architecture.md) bakın.

## Bekleyenler

- Fuzzy girdi üyelik dereceleri (`input_memberships`): Rol 9'dan istendi, gelince `run_triage` çıktısında görünecek.
- Altı arama algoritmasının karşılaştırması: Rol 3'ün dosya yerleşimi düzeltildikten sonra eklenecek.

Testler: `tests/SmartHospital.Integration.Tests/`. Ortak veri noktaları için [veri sözleşmelerine](../../docs/module-contracts.md), genel akış için [mimariye](../../docs/architecture.md) bakın.
