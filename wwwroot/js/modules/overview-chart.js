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

    function getUrgencyColor(value) {
        const clamped = Math.max(0, Math.min(100, value));
        const lightness = 72 - (clamped / 100) * 44;
        return `hsl(217, 78%, ${lightness.toFixed(0)}%)`;
    }

    new Chart(canvasEl, {
        type: 'bar',
        data: {
            labels: [
                'Acil Servis',
                'Yoğun Bakım',
                'Ameliyathane',
                'Kural / Triyaj Yükü',
                'Rota / Robot Trafiği'
            ],
            datasets: [{
                label: 'Örnek Aciliyet / Yoğunluk Endeksi (Senaryo #' + scenarioId + ')',
                data: values,
                backgroundColor: values.map(getUrgencyColor),
                borderRadius: 6
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    display: false
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    max: 100
                }
            }
        }
    });
})();