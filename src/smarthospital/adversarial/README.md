# smarthospital.adversarial — Rol 5 ve 6

**Amaç:** Kriz anındaki iki oyunculu sıfır toplamlı kaynak paylaşımı.

**Beklenen girdiler:** Kaynaklar ve çatışan talepler (temsili örnek `data/examples/resources.sample.json`).

**Beklenen çıktılar:** Minimax, Alfa-Beta, statik değerlendirme, ziyaret/budama ve tasarruf ölçümleri.

**Başlangıç görevi:** Rol 5 oyun ağacını/Minimaxı; rol 6 budama/değerlendirme/analizi geliştirir. İki yöntem aynı ağaca uygulanır.

Ortak veri noktaları için [veri sözleşmelerine](../../../docs/module-contracts.md), genel akış için [mimariye](../../../docs/architecture.md) bakın. Minimax, Alfa-Beta budama ve değerlendirme algoritmalarının Python uygulamaları Rol 5 ve Rol 6 tarafından geliştirilmiş ve entegrasyon testleriyle doğrulanmıştır.

## Çalıştırma (proje ana dizininden)

```cmd
set PYTHONPATH=src && python -m smarthospital.adversarial.game.test_minimax
set PYTHONPATH=src && python -m smarthospital.adversarial.game.calistir
set PYTHONPATH=src && python -m smarthospital.adversarial.evaluation.budama_analiz
set PYTHONPATH=src && python -m smarthospital.adversarial.evaluation.senaryo_ve_gui
```
