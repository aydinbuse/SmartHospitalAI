// @ts-nocheck
(function () {
    const canvasEl = document.getElementById('overviewChart');
    if (!canvasEl || typeof Chart === 'undefined') return;

    const scenarioId = Number(canvasEl.dataset.scenarioId || 1);
    let values = [35, 58, 48, 76, 88];
    if (scenarioId === 2) {
        values = [65, 92, 85, 55, 72];
    } else if (scenarioId === 3) {
        values = [84, 70, 95, 90, 62];
    }

    const labels = [
        'Acil Servis',
        'Yoğun Bakım',
        'Ameliyathane',
        'Kural / Triyaj Yükü',
        'Rota / Robot Trafiği'
    ];

    const criticalThreshold = 75;

    // 0..100 arası ton farkını belirginleştiren klinik petrol/arduvaz rengi
    function getNormalColor(value) {
        const clamped = Math.max(0, Math.min(100, value));
        const ratio = clamped / 100;
        const lightness = 82 - ratio * 52; // %82 -> %30
        const saturation = 38 + ratio * 22; // %38 -> %60
        return `hsl(198, ${saturation.toFixed(0)}%, ${lightness.toFixed(0)}%)`;
    }

    function getOverflowColor(value) {
        const overflow = Math.max(0, value - criticalThreshold);
        const ratio = Math.min(1, overflow / (100 - criticalThreshold));
        const lightness = 48 - ratio * 14; // %48 -> %34
        return `hsl(352, 70%, ${lightness.toFixed(0)}%)`;
    }

    const baseValues = values.map((v) => Math.min(criticalThreshold, Math.max(0, v)));
    const overflowValues = values.map((v) => Math.max(0, v - criticalThreshold));

    const baseColors = values.map((v) => getNormalColor(v));
    const overflowColors = values.map((v) => getOverflowColor(v));

    new Chart(canvasEl, {
        type: 'bar',
        data: {
            labels: labels,
            datasets: [
                {
                    label: 'Klinik Yoğunluk (0–80 Bandı)',
                    data: baseValues,
                    backgroundColor: baseColors,
                    borderColor: baseColors,
                    borderWidth: 1,
                    borderRadius: (ctx) => {
                        const idx = ctx.dataIndex ?? 0;
                        return overflowValues[idx] > 0
                            ? { topLeft: 0, topRight: 0, bottomLeft: 4, bottomRight: 4 }
                            : 4;
                    },
                    borderSkipped: false
                },
                {
                    label: 'Kritik Sınır Aşımı (80+)',
                    data: overflowValues,
                    backgroundColor: overflowColors,
                    borderColor: overflowColors,
                    borderWidth: 1,
                    borderRadius: { topLeft: 4, topRight: 4, bottomLeft: 0, bottomRight: 0 },
                    borderSkipped: false
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    display: false
                },
                tooltip: {
                    callbacks: {
                        label: (ctx) => {
                            const idx = ctx.dataIndex ?? 0;
                            const total = values[idx];
                            const over = overflowValues[idx];
                            if (over > 0) {
                                return `Toplam: ${total} (Sınır ${criticalThreshold} üstü: +${over})`;
                            }
                            return `Toplam: ${total}`;
                        }
                    }
                }
            },
            scales: {
                x: {
                    stacked: true
                },
                y: {
                    stacked: true,
                    beginAtZero: true,
                    max: 100
                }
            }
        }
    });
})();