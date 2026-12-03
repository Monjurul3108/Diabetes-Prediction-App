/**
 * DiabetesCare AI - Predict Page Interactive Controller
 * Live BMI Calculation, Presets, API Inference, Gauge Animation, Chart.js Factor Breakdown
 */

let factorsChartInstance = null;
let lastPredictionResult = null;

document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("predictionForm");
  const heightInput = document.getElementById("heightInput");
  const weightInput = document.getElementById("weightInput");
  const bmiInput = document.getElementById("bmiInput");
  const bmiBadge = document.getElementById("bmiBadge");
  const collapsibleBtn = document.getElementById("advancedToggleBtn");
  const collapsibleContent = document.getElementById("advancedDrawer");
  const printBtn = document.getElementById("printReportBtn");
  const retestBtn = document.getElementById("retestBtn");

  // 1. Live BMI Auto-Calculation
  function updateBmiLive() {
    const h = parseFloat(heightInput.value);
    const w = parseFloat(weightInput.value);

    if (h > 0 && w > 0) {
      let h_m = h;
      if (h > 3.0) {
        h_m = h / 100.0; // cm to meters
      }
      const bmiVal = w / (h_m * h_m);
      if (bmiVal >= 10 && bmiVal <= 70) {
        bmiInput.value = bmiVal.toFixed(1);
        updateBmiBadge(bmiVal);
      }
    }
  }

  function updateBmiBadge(bmi) {
    if (!bmiBadge) return;
    if (bmi < 18.5) {
      bmiBadge.textContent = "Underweight";
      bmiBadge.className = "badge badge-moderate";
    } else if (bmi < 25) {
      bmiBadge.textContent = "Normal Weight";
      bmiBadge.className = "badge badge-low";
    } else if (bmi < 30) {
      bmiBadge.textContent = "Overweight";
      bmiBadge.className = "badge badge-moderate";
    } else {
      bmiBadge.textContent = "Obese";
      bmiBadge.className = "badge badge-high";
    }
  }

  if (heightInput && weightInput) {
    heightInput.addEventListener("input", updateBmiLive);
    weightInput.addEventListener("input", updateBmiLive);
  }

  if (bmiInput) {
    bmiInput.addEventListener("input", () => {
      const val = parseFloat(bmiInput.value);
      if (!isNaN(val)) updateBmiBadge(val);
    });
  }

  // 2. Advanced Demographics Accordion
  if (collapsibleBtn && collapsibleContent) {
    collapsibleBtn.addEventListener("click", () => {
      const isOpen = collapsibleContent.classList.toggle("open");
      const icon = collapsibleBtn.querySelector(".drawer-icon");
      if (icon) icon.textContent = isOpen ? "▲" : "▼";
    });
  }

  // 3. Preset Buttons
  document.querySelectorAll(".btn-preset").forEach(btn => {
    btn.addEventListener("click", () => {
      const preset = btn.getAttribute("data-preset");
      loadPreset(preset);
    });
  });

  function loadPreset(type) {
    if (type === "healthy") {
      document.getElementById("genderSelect").value = "Female";
      document.getElementById("ageInput").value = 28;
      heightInput.value = 165;
      weightInput.value = 58;
      bmiInput.value = 21.3;
      document.getElementById("hypertensionSelect").value = "0";
      document.getElementById("heartDiseaseSelect").value = "0";
      document.getElementById("smokingSelect").value = "never";
      document.getElementById("hba1cInput").value = 4.8;
      document.getElementById("glucoseInput").value = 85;
      updateBmiBadge(21.3);
    } else if (type === "borderline") {
      document.getElementById("genderSelect").value = "Male";
      document.getElementById("ageInput").value = 56;
      heightInput.value = 172;
      weightInput.value = 87;
      bmiInput.value = 29.4;
      document.getElementById("hypertensionSelect").value = "1";
      document.getElementById("heartDiseaseSelect").value = "1";
      document.getElementById("smokingSelect").value = "former";
      document.getElementById("hba1cInput").value = 6.4;
      document.getElementById("glucoseInput").value = 130;
      updateBmiBadge(29.4);
    } else if (type === "highrisk") {
      document.getElementById("genderSelect").value = "Male";
      document.getElementById("ageInput").value = 62;
      heightInput.value = 170;
      weightInput.value = 98;
      bmiInput.value = 33.9;
      document.getElementById("hypertensionSelect").value = "1";
      document.getElementById("heartDiseaseSelect").value = "1";
      document.getElementById("smokingSelect").value = "current";
      document.getElementById("hba1cInput").value = 8.4;
      document.getElementById("glucoseInput").value = 185;
      updateBmiBadge(33.9);
    }
  }

  // 4. Form Submission & AJAX Inference
  if (form) {
    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      
      const payload = {
        gender: document.getElementById("genderSelect").value,
        age: parseFloat(document.getElementById("ageInput").value),
        bmi: parseFloat(document.getElementById("bmiInput").value),
        hypertension: parseInt(document.getElementById("hypertensionSelect").value),
        heart_disease: parseInt(document.getElementById("heartDiseaseSelect").value),
        smoking_history: document.getElementById("smokingSelect").value,
        hbA1c_level: parseFloat(document.getElementById("hba1cInput").value),
        blood_glucose_level: parseFloat(document.getElementById("glucoseInput").value),
        year: parseInt(document.getElementById("yearInput")?.value || 2019),
        location: document.getElementById("locationSelect")?.value || "Alabama",
        race: document.getElementById("raceSelect")?.value || "Caucasian"
      };

      // Basic client-side sanity validation
      if (isNaN(payload.age) || payload.age < 0 || payload.age > 120) {
        alert("Please enter a valid age between 0 and 120.");
        return;
      }
      if (isNaN(payload.bmi) || payload.bmi < 10 || payload.bmi > 70) {
        alert("Please enter a valid BMI between 10 and 70 (or supply height and weight).");
        return;
      }
      if (isNaN(payload.hbA1c_level) || payload.hbA1c_level < 3.0 || payload.hbA1c_level > 15.0) {
        alert("Please enter a valid HbA1c level between 3.0% and 15.0%.");
        return;
      }
      if (isNaN(payload.blood_glucose_level) || payload.blood_glucose_level < 50 || payload.blood_glucose_level > 400) {
        alert("Please enter a valid Blood Glucose level between 50 and 400 mg/dL.");
        return;
      }

      // UI State: Show Loading Spinner
      showLoadingState();

      try {
        const response = await fetch("/api/predict", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(payload)
        });

        const data = await response.json();
        if (!response.ok || data.status !== "success") {
          throw new Error(data.message || "Failed to calculate prediction.");
        }

        lastPredictionResult = data;
        renderResults(data);
      } catch (err) {
        hideLoadingState();
        alert("Prediction Error: " + err.message);
      }
    });
  }

  // Reset form handler
  document.getElementById("resetFormBtn")?.addEventListener("click", () => {
    form.reset();
    if (bmiBadge) bmiBadge.textContent = "";
    document.getElementById("resultsPlaceholder").style.display = "block";
    document.getElementById("resultsContainer").style.display = "none";
    document.getElementById("spinnerContainer").style.display = "none";
    lastPredictionResult = null;
  });

  // Retest button
  if (retestBtn) {
    retestBtn.addEventListener("click", () => {
      document.getElementById("resultsPlaceholder").style.display = "block";
      document.getElementById("resultsContainer").style.display = "none";
      window.scrollTo({ top: 100, behavior: "smooth" });
    });
  }

  // Print button
  if (printBtn) {
    printBtn.addEventListener("click", () => {
      window.print();
    });
  }

  // Listen to language change to dynamically update active result cards
  window.addEventListener("languageChanged", (e) => {
    if (lastPredictionResult) {
      renderResults(lastPredictionResult);
    }
  });

  // Listen to theme change to update Chart.js colors
  window.addEventListener("themeChanged", () => {
    if (lastPredictionResult && factorsChartInstance) {
      renderContributingChart(lastPredictionResult.top_contributing_factors);
    }
  });

  // Auto-load sample or result if specified in URL query (for automated previews & report screenshots)
  const urlParams = new URLSearchParams(window.location.search);
  const sampleParam = urlParams.get("sample");
  if (sampleParam) {
    loadPreset(sampleParam);
    if (urlParams.get("result") === "1") {
      setTimeout(() => {
        if (form) form.dispatchEvent(new Event("submit"));
      }, 200);
    }
  }
});

function showLoadingState() {
  document.getElementById("resultsPlaceholder").style.display = "none";
  document.getElementById("resultsContainer").style.display = "none";
  document.getElementById("spinnerContainer").style.display = "block";
}

function hideLoadingState() {
  document.getElementById("spinnerContainer").style.display = "none";
}

function renderResults(data) {
  hideLoadingState();
  const container = document.getElementById("resultsContainer");
  container.style.display = "block";

  const isBn = (localStorage.getItem("app_language") || "en") === "bn";

  // 1. Animated Circular Gauge
  const percentage = data.probability_percent;
  const gaugeBar = document.getElementById("gaugeBar");
  const gaugePercentText = document.getElementById("gaugePercentText");
  const riskBadge = document.getElementById("riskBadge");
  const summaryText = document.getElementById("riskSummaryText");

  // Total circumference is 2 * PI * 80 ≈ 502.65
  const circumference = 502.65;
  const offset = circumference - (circumference * (percentage / 100));

  if (gaugeBar) {
    gaugeBar.style.stroke = data.risk_color;
    // Animate stroke
    setTimeout(() => {
      gaugeBar.style.strokeDashoffset = offset;
    }, 50);
  }

  // Animate number count-up
  animateCountUp(gaugePercentText, percentage);

  // Risk Badge and Summary Text
  if (riskBadge) {
    riskBadge.textContent = isBn ? data.risk_level_bn : data.risk_badge;
    riskBadge.style.backgroundColor = `${data.risk_color}22`;
    riskBadge.style.borderColor = `${data.risk_color}55`;
    riskBadge.style.color = data.risk_color;
  }

  if (summaryText) {
    summaryText.textContent = isBn ? data.summary_bn : data.summary;
  }

  // 2. Contributing Factors Chart
  renderContributingChart(data.top_contributing_factors);

  // 3. Personalized Tips
  const tipsList = document.getElementById("personalizedTipsList");
  if (tipsList) {
    tipsList.innerHTML = "";
    data.personalized_tips.forEach(tip => {
      const li = document.createElement("li");
      li.textContent = isBn ? tip.bn : tip.en;
      tipsList.appendChild(li);
    });
  }

  // Scroll smoothly to results card on mobile
  if (window.innerWidth < 992) {
    container.scrollIntoView({ behavior: "smooth", block: "start" });
  }
}

function animateCountUp(element, targetVal) {
  if (!element) return;
  let current = 0;
  const duration = 1000;
  const stepTime = 20;
  const steps = duration / stepTime;
  const increment = targetVal / steps;

  const timer = setInterval(() => {
    current += increment;
    if (current >= targetVal) {
      current = targetVal;
      clearInterval(timer);
    }
    element.textContent = `${current.toFixed(1)}%`;
  }, stepTime);
}

function renderContributingChart(factors) {
  const ctx = document.getElementById("factorsChart");
  if (!ctx) return;

  const isDark = document.body.classList.contains("dark-mode");
  const isBn = (localStorage.getItem("app_language") || "en") === "bn";
  const textColor = isDark ? "#cbd5e1" : "#475569";
  const gridColor = isDark ? "#223259" : "#e2e8f0";

  const labels = factors.slice(0, 5).map(f => isBn ? (f.factor_bn || f.factor) : f.factor);
  const weights = factors.slice(0, 5).map(f => f.impact_weight);
  const backgroundColors = factors.slice(0, 5).map(f => {
    if (f.severity === "high") return "#ef4444";
    if (f.severity === "medium") return "#f59e0b";
    return "#10b981";
  });

  if (factorsChartInstance) {
    factorsChartInstance.destroy();
  }

  factorsChartInstance = new Chart(ctx, {
    type: "bar",
    data: {
      labels: labels,
      datasets: [{
        label: isBn ? "প্রভাবক গুরুত্ব (%)" : "Biomarker Influence Weight (%)",
        data: weights,
        backgroundColor: backgroundColors,
        borderRadius: 6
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
            label: (ctx) => {
              const item = factors[ctx.dataIndex];
              const statusStr = isBn ? (item.status_bn || item.status) : item.status;
              return `${statusStr} (${item.value})`;
            }
          }
        }
      },
      scales: {
        x: {
          beginAtZero: true,
          max: 40,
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
