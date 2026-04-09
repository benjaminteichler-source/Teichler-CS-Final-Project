let charts = {};

function createChart(ctx, label) {
    return new Chart(ctx, {
        type: 'line',
        data: {
            labels: [],
            datasets: [{
                label: label,
                data: [],
                borderColor: 'rgba(75, 192, 192, 1)',
                fill: false,
            }]
        },
        options: {
            responsive: true,
            animation: false,
            scales: {
                y: {
                    min: 0,
                    max: 100
                }
            }
        }
    });
}

async function initCharts() {
    charts.cpu = createChart(document.getElementById('cpuChart'), 'CPU %');
    charts.memory = createChart(document.getElementById('memoryChart'), 'Memory %');
    charts.disk = createChart(document.getElementById('diskChart'), 'Disk %');
    charts.gpu = createChart(document.getElementById('gpuChart'), 'GPU %');
}

async function updateCharts() {
    const response = await fetch("/stats");
    const data = await response.json();

    if (data.length === 0) return;

    const MAX_POINTS = 20;

    const labels = data.map(d =>
        new Date(d.timestamp).toLocaleTimeString()
    );

    const datasets = {
        cpu: data.map(d => d.cpu),
        memory: data.map(d => d.memory),
        disk: data.map(d => d.disk),
        gpu: data.map(d => d.gpu ?? 0)
    };

    for (let key in charts) {
        charts[key].data.labels = labels.slice(-MAX_POINTS);
        charts[key].data.datasets[0].data = datasets[key].slice(-MAX_POINTS);
        charts[key].update();
    }

    // Update text stats too
    const latest = data[data.length - 1];
    document.getElementById("cpu").innerText = latest.cpu + "%";
    document.getElementById("memory").innerText = latest.memory + "%";
    document.getElementById("disk").innerText = latest.disk + "%";
    document.getElementById("gpu").innerText =
        latest.gpu !== null ? latest.gpu + "%" : "N/A";
}

window.onload = () => {
    initCharts();
    setInterval(updateCharts, 3000);
};