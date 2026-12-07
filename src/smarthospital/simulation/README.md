# smarthospital.simulation — Rol 11

**Amaç:** Tekrarlanabilir demo senaryoları, entegrasyon kontrolü ve karşılaştırma çalıştırma.

**Beklenen girdiler:** Sentetik örnek olaylar, Application akışı, modül raporları.

**Beklenen çıktılar:** Doğrulanabilir senaryo sonuçları, test/karşılaştırma kayıtları ve ekran demosu için veriler.

**Başlangıç görevi:** Gerçek başarısızlıkları da kaydedin; ölçüm olmadan uydurma CSV üretmeyin.

## Dosyalar

| Dosya | Ne yapar | Çalıştırma |
|---|---|---|
| `patient_generator.py` | Gerçekçi sentetik hasta üretir (hafif %50, orta %30, ağır %20; hastaların %20'si planlı ameliyat). `generate_patients(count, seed)` aynı seed ile hep aynı hastaları verir. | `import` ile kullanılır |
| `pruning_comparison.py` | Minimax ve Alfa-Beta düğüm sayılarını karşılaştırır. | `python -m smarthospital.simulation.pruning_comparison` |
| `search_comparison.py` | Altı arama algoritmasını 6 senaryoda çalıştırır ve sonuçları `results/search-comparison.csv` dosyasına yazar. | `python -m smarthospital.simulation.search_comparison` |

Komutlar proje ana dizininden, `PYTHONPATH` ayarlandıktan sonra çalıştırılır (Windows PowerShell: `$env:PYTHONPATH = "$PWD/src"`).

## Arama karşılaştırması özeti

6 senaryo × 6 algoritma, gerçek ölçüm:

- **A\*** her senaryoda en düşük maliyetli rotayı buldu (6/6) ve az düğüm genişletti.
- **Greedy** en az düğümü genişletti ama bir senaryoda (`giris → hasta_oda2`) daha pahalı rota buldu (110.39 / en iyi 78.03). En iyi rotayı garanti etmez.
- **UCS** her zaman en iyi rotayı buldu ama A*'dan daha fazla düğüm genişletti.
- **DFS** 6 senaryonun sadece 1'inde en iyi rotayı buldu.
- **IDS** en iyi rotayı buldu ama en çok düğümü genişletti.
- **BFS** bu haritada her seferinde en iyi rotayı buldu, ancak bu bir tesadüf: BFS en az adımlı rotayı arar, en düşük maliyetliyi garanti etmez.

Simülasyon modülü Python ile geliştirilmektedir. Entegrasyon ve karşılaştırma senaryoları Rol 11 tarafından doğrulanır. Ortak veri noktaları için [veri sözleşmelerine](../../../docs/module-contracts.md), genel akış için [mimariye](../../../docs/architecture.md) bakın.