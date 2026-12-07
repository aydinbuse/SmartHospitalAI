# Bulanık denetleyici — Rol 9

## Girişler ve birimleri

Modül (`src/smarthospital/fuzzy/`), harici kütüphane kullanmadan saf Python ile geliştirilmiştir. Hasta triyajı için klinik ölçümlerden gelen **4 giriş değişkeni** tanımlanmıştır:

| Değişken (Kod Adı) | Açıklama | Birim | Evren Kümesi | Dilsel Kümeler |
| --- | --- | --- | --- | --- |
| `BodyTemperature` (`temperature`) | Vücut sıcaklığı | $^\circ\text{C}$ | $[32.0,\; 42.0]$ | `Hypothermia`, `Normal`, `MildFever`, `HighFever` |
| `Pulse` (`pulse`) | Nabız (kalp atım hızı) | $\text{bpm}$ | $[30.0,\; 180.0]$ | `Low`, `Normal`, `High` |
| `PainLevel` (`pain`) | Ağrı seviyesi (VAS) | $0\text{--}10$ skala | $[0.0,\; 10.0]$ | `Mild`, `Moderate`, `Severe` |
| `SystolicBP` (`systolic_bp`) | Sistolik kan basıncı | $\text{mmHg}$ | $[60.0,\; 220.0]$ | `Low`, `Normal`, `High` |

**Sınır Kırpma (Clamping):** Evren kümesi $[x_{\min}, x_{\max}]$ dışından gelen aşırı klinik değerler, `FuzzyVariable.fuzzify` içinde bulanıklaştırma öncesi şu şekilde sınırlandırılır:

$$
x_{\text{clamped}} = \max\big(x_{\min},\; \min(x, x_{\max})\big)
$$

Bu işlem, uç ölçümlerde (örneğin $43.0\,^\circ\text{C}$ ateş veya $240\,\text{mmHg}$ tansiyon) üyelik derecesinin sıfıra düşmesini ve ölü bölge (dead zone) oluşmasını engeller.

## Üçgen/yamuk üyelik formülleri

Klinik eşiklerdeki kararlı plato bölgelerini (örneğin normal ateş aralığı) doğru temsil edebilmek için tüm giriş ve çıkış kümeleri **Yamuk (Trapezoidal) Üyelik Fonksiyonu** (`FuzzySet`) ile modellenmiştir.

Parametreleri $(a, b, c, d)$ (burada $a \le b \le c \le d$) olan bir yamuk küme için üyelik derecesi $\mu(x)$ şu formülle hesaplanır:

$$
\mu(x; a, b, c, d) = \begin{cases} 1, & b \le x \le c \\ 0, & x \le a \text{ veya } x \ge d \\ \dfrac{x - a}{b - a}, & a < x < b \\ \dfrac{d - x}{d - c}, & c < x < d \end{cases}
$$

*(Not: $b = c$ olduğunda yamuk fonksiyon özel durum olarak üçgen üyelik fonksiyonuna indirgenir; uç kümelerde ise $a = b$ veya $c = d$ seçilerek omuz fonksiyonları oluşturulmuştur.)*

### Giriş Değişkenleri Parametreleri

* **Vücut Sıcaklığı (`BodyTemperature`):**
  * `Hypothermia`: $(32.0,\; 32.0,\; 35.0,\; 36.0)$
  * `Normal`: $(35.0,\; 36.0,\; 37.5,\; 38.0)$
  * `MildFever`: $(37.5,\; 38.0,\; 39.0,\; 39.5)$
  * `HighFever`: $(39.0,\; 39.5,\; 42.0,\; 42.0)$
* **Nabız (`Pulse`):**
  * `Low`: $(30.0,\; 30.0,\; 50.0,\; 65.0)$
  * `Normal`: $(55.0,\; 65.0,\; 85.0,\; 100.0)$
  * `High`: $(95.0,\; 115.0,\; 180.0,\; 180.0)$
* **Ağrı Seviyesi (`PainLevel`):**
  * `Mild`: $(0.0,\; 0.0,\; 2.0,\; 4.0)$
  * `Moderate`: $(3.0,\; 4.5,\; 5.5,\; 7.0)$
  * `Severe`: $(6.0,\; 8.0,\; 10.0,\; 10.0)$
* **Sistolik Kan Basıncı (`SystolicBP`):**
  * `Low`: $(60.0,\; 60.0,\; 85.0,\; 100.0)$
  * `Normal`: $(90.0,\; 105.0,\; 125.0,\; 135.0)$
  * `High`: $(130.0,\; 150.0,\; 220.0,\; 220.0)$

### Çıkış Değişkeni Parametreleri (`UrgencyScore`, $[0.0, 100.0]$)

* `Low`: $(0.0,\; 0.0,\; 15.0,\; 30.0)$
* `Medium`: $(20.0,\; 35.0,\; 45.0,\; 60.0)$
* `High`: $(50.0,\; 65.0,\; 75.0,\; 85.0)$
* `Critical`: $(75.0,\; 90.0,\; 100.0,\; 100.0)$

## Mamdani min-max kural tabanı

Hiçbir klinik kombinasyonun boşta kalmaması için 4 giriş değişkeninin tüm dilsel kümelerinin tam Kartezyen çarpımıyla (`FuzzyRuleBase`) toplam **108 kural** oluşturulmuştur:

$$
N_{\text{kural}} = 4 \times 3 \times 3 \times 3 = 108
$$

Her kuralın `THEN` çıkışı, klinik risk ağırlıklarına göre sistematik olarak belirlenir:

| Değişken | Küme ve Risk Puanı |
| --- | --- |
| `BodyTemperature` | `Normal`: $0$, `MildFever`: $1$, `HighFever`: $3$, `Hypothermia`: $3$ |
| `Pulse` | `Normal`: $0$, `Low`: $2$, `High`: $2$ |
| `PainLevel` | `Mild`: $0$, `Moderate`: $1$, `Severe`: $2$ |
| `SystolicBP` | `Normal`: $0$, `High`: $2$, `Low`: $3$ |

Toplam risk puanı $R = r_{\text{Temp}} + r_{\text{Pulse}} + r_{\text{Pain}} + r_{\text{BP}}$ olmak üzere:
* $R \le 1 \Rightarrow \text{Low}$
* $2 \le R \le 3 \Rightarrow \text{Medium}$
* $4 \le R \le 5 \Rightarrow \text{High}$
* $R \ge 6 \Rightarrow \text{Critical}$

### Çıkarım Adımları (`MamdaniInference`)

1. **Öncül Birleştirme (AND $\rightarrow \min$):** Her $i$-inci kuralın ateşleme gücü:
   $$
   \alpha_i = \min\big(\mu_{T_i}(t),\; \mu_{P_i}(p),\; \mu_{\text{Pain}_i}(a),\; \mu_{\text{BP}_i}(b)\big)
   $$
2. **Çıkış Kümesi Kesme ve Birleştirme (OR $\rightarrow \max$):** Aynı $k \in \{\text{Low}, \text{Medium}, \text{High}, \text{Critical}\}$ çıkışını üreten kuralların en yüksek ateşleme gücü alınır:
   $$
   \mu_{\text{clipped}}(k) = \max_{i \in R_k}(\alpha_i)
   $$
3. **Kural İzi (`rule_trace`):** $\alpha_i > 0$ olan her kural, okunabilir `IF ... AND ... THEN ...` metni, hedef çıkış etiketi ve $4$ ondalık basamağa yuvarlanmış ateşleme gücüyle kaydedilir.

## Centroid durulaştırma işlemi

Kesilmiş çıkış kümelerini tek bir sayısal aciliyet skoruna dönüştürmek için `CentroidDefuzzifier` sınıfında ayrık **Ağırlık Merkezi (Centroid)** yöntemi uygulanır.

* **Örnekleme Çözünürlüğü:** $N = 1000$ adım ($\Delta x = \dfrac{100.0 - 0.0}{1000} = 0.1$).
* **Birleştirilmiş Çıkış Zarfı:** Her $x_j$ noktasında tüm çıkış kümelerinin kesilmiş üyelik değerlerinin maksimumu alınır:
  $$
  \mu_{\text{agg}}(x_j) = \max_{k} \min\big(\mu_k(x_j),\; \mu_{\text{clipped}}(k)\big)
  $$
* **Centroid Formülü:**
  $$
  z^* = \frac{\sum_{j=0}^{N} x_j \cdot \mu_{\text{agg}}(x_j)}{\sum_{j=0}^{N} \mu_{\text{agg}}(x_j)}
  $$

Sonuç $2$ ondalık basamağa yuvarlanır; paydanın $0$ olması durumunda güvenli olarak $0.0$ döndürülür.

## Aciliyet çıktısı ve örnek hesap

### Çıktı Yapısı ve Triyaj Renk Eşlemesi

Durulaştırma sonrası elde edilen $z^* \in [0, 100]$ skoru, Rol 2'nin PEAS analizindeki triyaj renk standardıyla uyumlu olacak şekilde `FuzzyTriageEngine` tarafından sınıflandırılır:

| Skor Aralığı ($z^*$) | `urgency_level` | `triage_color` |
| --- | --- | --- |
| $z^* < 25.0$ | `Low` | Yeşil |
| $25.0 \le z^* < 50.0$ | `Medium` | Sarı |
| $50.0 \le z^* < 75.0$ | `High` | Turuncu |
| $z^* \ge 75.0$ | `Critical` | Kırmızı |

* **Minimax / Alfa-Beta Çıktısı (`to_game_dict()`):** Ham vital veriler olmadan yalnızca `patient_id`, `urgency_score`, `case_type` ve `required_resource` alanlarını döndürür.
* **GUI / Entegrasyon Çıktısı (`to_full_dict()`):** Yukarıdaki alanlara ek olarak `urgency_level`, `triage_color`, `clipped_outputs` ve `rule_trace` bilgilerini döndürür.

### Örnek Hesap 1 — Acil Vaka (`P-001`)

**Girdiler:** `temperature = 38.5`, `pulse = 105`, `pain = 5`, `systolic_bp = 132`

1. **Bulanıklaştırma:**
   * Vücut sıcaklığı ($38.5\,^\circ\text{C}$): `MildFever` platosunda $\Rightarrow \mu_{\text{MildFever}} = 1.0$.
   * Nabız ($105\,\text{bpm}$): `High` yükselen kenarında $\Rightarrow \mu_{\text{High}} = \dfrac{105 - 95}{115 - 95} = 0.5$.
   * Ağrı ($5$): `Moderate` platosunda $\Rightarrow \mu_{\text{Moderate}} = 1.0$.
   * Sistolik kan basıncı ($132\,\text{mmHg}$): İki kümenin kesişiminde:
     $$
     \mu_{\text{Normal}} = \frac{135 - 132}{135 - 125} = 0.3, \qquad \mu_{\text{High}} = \frac{132 - 130}{150 - 130} = 0.1
     $$
2. **Tetiklenen Kurallar (`rule_trace`):**
   * `IF Temp=MildFever AND Pulse=High AND Pain=Moderate AND SystolicBP=Normal THEN Urgency=High` ($R = 1 + 2 + 1 + 0 = 4$, $\alpha_1 = \min(1.0, 0.5, 1.0, 0.3) = 0.3$)
   * `IF Temp=MildFever AND Pulse=High AND Pain=Moderate AND SystolicBP=High THEN Urgency=Critical` ($R = 1 + 2 + 1 + 2 = 6$, $\alpha_2 = \min(1.0, 0.5, 1.0, 0.1) = 0.1$)
3. **Kesme Dereceleri (`clipped_outputs`):** `{'Low': 0.0, 'Medium': 0.0, 'High': 0.3, 'Critical': 0.1}`
4. **Centroid Durulaştırma Sonucu:**
   * `urgency_score` $= \mathbf{71.33}$
   * `urgency_level` $= \text{High}$
   * `triage_color` $= \text{Turuncu}$

### Örnek Hesap 2 — Planlı Vaka (`P-002`)

* **Girdiler:** `temperature = 36.7`, `pulse = 76`, `pain = 2`, `systolic_bp = 118`
* **Sonuç:** `urgency_score = 11.64`, `urgency_level = Low`, `triage_color = Yeşil`.