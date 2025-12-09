// Inisialisasi Chart.js dengan data dari template (chartData)
document.addEventListener("DOMContentLoaded", function () {
  if (!chartData) return;

  const canvas = document.getElementById("chart");
  if (!canvas) return;

  const ctx = canvas.getContext("2d");

  new Chart(ctx, {
    type: "line",
    data: {
      labels: chartData.years,
      datasets: [
        {
          label: "Mean",
          data: chartData.mean,
          borderColor: "#0d6efd",
          backgroundColor: "rgba(13,110,253,0.1)",
          fill: false,
          tension: 0.2,
        },
        {
          label: "P05",
          data: chartData.p05,
          borderColor: "#6c757d",
          borderDash: [5, 5],
          fill: "+1",
          tension: 0.2,
        },
        {
          label: "P95",
          data: chartData.p95,
          borderColor: "#198754",
          borderDash: [5, 5],
          fill: false,
          tension: 0.2,
        },
      ],
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      scales: {
        y: {
          ticks: {
            callback: function (value) {
              return value.toLocaleString("id-ID");
            },
          },
        },
      },
      plugins: {
        legend: {
          position: "bottom",
        },
        tooltip: {
          callbacks: {
            label: function (context) {
              const label = context.dataset.label || "";
              const value = context.parsed.y;
              return `${label}: ${value.toLocaleString("id-ID")}`;
            },
          },
        },
      },
    },
  });
});


