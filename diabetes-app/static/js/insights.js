/**
 * DiabetesCare AI - Insights & Model Analytics Controller
 * Renders Model Comparison Charts, Feature Importance, Confusion Matrix, and Benchmark Tables
 */

let comparisonChart = null;
let featureImportanceChart = null;
let metricsDataCache = null;

document.addEventListener("DOMContentLoaded", async () => {
  try {
    const res = await fetch("/api/metrics");
    if (!res.ok) throw new Error("Could not load metrics data.");
    metricsDataCache = await res.json();

    renderAllInsights(metricsDataCache);
  } catch (err) {
    console.error("Error loading insights:", err);
  }

  window.addEventListener("themeChanged", () => {
    if (metricsDataCache) renderAllInsights(metricsDataCache);
  });

  window.addEventListener("languageChanged", () => {
    if (metricsDataCache) renderAllInsights(metricsDataCache);
  });
});

function renderAllInsights(data) {
  renderComparisonChart(data.research_benchmarks || []);
  renderFeatureImportanceChart(data.feature_importances || []);
  renderConfusionMatrix(data.evaluation?.confusion_matrix);
  renderBenchmarkTable(data.research_benchmarks || []);
}

function renderComparisonChart(models) {
  const ctx = document.getElementById("modelsComparisonChart");
  if (!ctx) return;

  const isDark = document.body.classList.contains("dark-mode");
  const textColor = isDark ? "#cbd5e1" : "#475569";
  const gridColor = isDark ? "#223259" : "#e2e8f0";

  const labels = models.map(m => m.model);
  const accuracy = models.map(m => (m.accuracy * 100).toFixed(1));
  const precision = models.map(m => (m.precision * 100).toFixed(1));
  const recall = models.map(m => (m.recall * 100).toFixed(1));
  const f1 = models.map(m => (m.f1_score * 100).toFixed(1));
  const auc = models.map(m => (m.roc_auc * 100).toFixed(1));

  if (comparisonChart) comparisonChart.destroy();

  comparisonChart = new Chart(ctx, {
    type: "bar",
    data: {
      labels: labels,
      datasets: [
        {
          label: "Accuracy (%)",
          data: accuracy,
          backgroundColor: "#0d9488",
          borderRadius: 4
        },
        {
          label: "Precision (%)",
          data: precision,
          backgroundColor: "#2563eb",
          borderRadius: 4
        },
        {
          label: "Recall (%)",
          data: recall,
          backgroundColor: "#f59e0b",
          borderRadius: 4
        },
        {
          label: "F1-Score (%)",
          data: f1,
          backgroundColor: "#10b981",
          borderRadius: 4
        },
        {
          label: "ROC-AUC (%)",
          data: auc,
          backgroundColor: "#8b5cf6",
          borderRadius: 4
        }
      ]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: {
          position: "top",
          labels: { color: textColor, font: { family: "Plus Jakarta Sans", weight: "600" } }
        },
        tooltip: {
          callbacks: {
            label: (ctx) => `${ctx.dataset.label}: ${ctx.raw}%`
          }
        }
      },
      scales: {
        x: {
          grid: { display: false },
          ticks: { color: textColor, maxRotation: 45, minRotation: 25 }
        },
        y: {
          min: 30,
          max: 100,
          grid: { color: gridColor },
          ticks: { color: textColor, callback: v => `${v}%` }
        }
      }
    }
  });
}

function renderFeatureImportanceChart(features) {
  const ctx = document.getElementById("featureImportanceChart");
  if (!ctx) return;

  const isDark = document.body.classList.contains("dark-mode");
  const textColor = isDark ? "#cbd5e1" : "#475569";
  const gridColor = isDark ? "#223259" : "#e2e8f0";

  // Top 10 features
  const top10 = features.slice(0, 10);
  const labels = top10.map(f => f.feature);
  const values = top10.map(f => f.percentage);

  if (featureImportanceChart) featureImportanceChart.destroy();

  featureImportanceChart = new Chart(ctx, {
    type: "bar",
    data: {
      labels: labels,
      datasets: [{
        label: "Feature Importance (%)",
        data: values,
        backgroundColor: [
          "#0d9488", "#14b8a6", "#2563eb", "#3b82f6", "#06b6d4",
          "#6366f1", "#8b5cf6", "#ec4899", "#f59e0b", "#10b981"
        ],
        borderRadius: 5
      }]
    },
    options: {
      indexAxis: "y",
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: { display: false },
        tooltip: {
          callbacks: {
            label: ctx => `Importance: ${ctx.raw}%`
          }
        }
      },
      scales: {
        x: {
          beginAtZero: true,
          grid: { color: gridColor },
          ticks: { color: textColor, callback: v => `${v}%` }
        },
        y: {
          grid: { display: false },
          ticks: { color: textColor, font: { weight: "600" } }
        }
      }
    }
  });
}

function renderConfusionMatrix(cm) {
  if (!cm) return;
  const tnEl = document.getElementById("cmTN");
  const fpEl = document.getElementById("cmFP");
  const fnEl = document.getElementById("cmFN");
  const tpEl = document.getElementById("cmTP");

  if (tnEl) tnEl.textContent = Number(cm.true_negative).toLocaleString();
  if (fpEl) fpEl.textContent = Number(cm.false_positive).toLocaleString();
  if (fnEl) fnEl.textContent = Number(cm.false_negative).toLocaleString();
  if (tpEl) tpEl.textContent = Number(cm.true_positive).toLocaleString();

  // Summary stats
  const total = cm.true_negative + cm.false_positive + cm.false_negative + cm.true_positive;
  const accuracy = ((cm.true_negative + cm.true_positive) / total) * 100;
  const precision = (cm.true_positive / (cm.true_positive + cm.false_positive)) * 100;
  const recall = (cm.true_positive / (cm.true_positive + cm.false_negative)) * 100;

  const summaryEl = document.getElementById("cmSummaryStats");
  if (summaryEl) {
    summaryEl.innerHTML = `
      <strong>Test Records Evaluated:</strong> ${total.toLocaleString()} | 
      <strong>Accuracy:</strong> ${accuracy.toFixed(2)}% | 
      <strong>Precision:</strong> ${precision.toFixed(2)}% | 
      <strong>Recall:</strong> ${recall.toFixed(2)}%
    `;
  }
}

function renderBenchmarkTable(models) {
  const tbody = document.getElementById("benchmarkTableBody");
  if (!tbody) return;

  tbody.innerHTML = "";
  models.forEach(m => {
    const tr = document.createElement("tr");
    if (m.model.includes("Balanced 300") || m.model.includes("Stacking")) {
      tr.className = "highlight-row";
    }

    tr.innerHTML = `
      <td><strong>${m.model}</strong></td>
      <td>${(m.accuracy * 100).toFixed(2)}%</td>
      <td>${(m.precision * 100).toFixed(2)}%</td>
      <td>${(m.recall * 100).toFixed(2)}%</td>
      <td>${m.f1_score.toFixed(4)}</td>
      <td>${m.roc_auc ? m.roc_auc.toFixed(4) : "—"}</td>
    `;
    tbody.appendChild(tr);
  });
}
