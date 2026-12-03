# 🩸 DiabetesCare AI — Clinical Diabetes Risk Prediction Web Application

> **An Explainable Machine Learning Healthcare Framework for Early Type 2 Diabetes Detection**  
> Based on research evaluated on the 100,000-record Comprehensive Diabetes Clinical Dataset.

---

## 📌 Project Overview

**DiabetesCare AI** is a production-grade full-stack web application designed for preventive clinical decision support. Trained on **99,986 deduplicated patient records** from the Kaggle Comprehensive Diabetes Clinical Dataset, it leverages a **300-estimator balanced Random Forest ensemble** achieving **96.55% accuracy**, **83.62% precision**, **73.88% recall**, and **0.9721 ROC-AUC** (with Stacking Ensemble reaching **0.9796 ROC-AUC** in the research paper).

The system integrates **Explainable AI (XAI)** principles by breaking down individual patient risk into primary physiological drivers (HbA1c, Fasting Blood Glucose, BMI, Age, and Comorbidities) and delivers tailored, evidence-based lifestyle recommendations in both **English and Bengali (বাংলা)**.

---

## 🛠️ Tech Stack

- **Backend:** Python 3.10+, Flask, Scikit-Learn, Pandas, NumPy, Joblib
- **Frontend:** Semantic HTML5, Modern CSS3 (Healthcare Teal/Blue Design System, Dark Mode, Print Stylesheet), Vanilla JavaScript ES6+
- **Data Visualization:** Chart.js (Model comparisons, confusion matrix, contributing factors)
- **Deployment & OS:** Windows 10/11, Linux, macOS compatible

---

## 📁 Project Architecture

```
diabetes-app/
├── data/
│   └── diabetes_dataset.csv          # 100k Kaggle clinical dataset
├── model/
│   ├── train.py                      # Data preprocessing & training pipeline
│   ├── model.pkl                     # Serialized Random Forest model (protocol 4)
│   ├── encoders.pkl                  # Fitted LabelEncoders (gender, location, smoking)
│   └── metrics.json                  # Model performance & benchmark metrics
├── app.py                            # Production Flask web server & REST API
├── templates/
│   ├── base.html                     # Main layout (navbar, theme & language switches)
│   ├── index.html                    # Modern landing page & clinical stats
│   ├── predict.html                  # Assessment form, circular gauge & PDF print
│   ├── insights.html                 # Analytics charts, confusion matrix, benchmarks
│   └── about.html                    # Research paper background & ethical AI policy
├── static/
│   ├── css/
│   │   └── style.css                 # Medical theme, dark mode, responsive & print CSS
│   ├── js/
│   │   ├── i18n.js                   # English & Bengali language engine
│   │   ├── main.js                   # Dark mode toggle & mobile navigation
│   │   ├── predict.js                # Live BMI, API caller, SVG gauge animation
│   │   └── insights.js               # Chart.js rendering for analytics & benchmarks
│   └── images/                       # UI icons and brand assets
├── requirements.txt                  # Pinned dependencies
└── README.md                         # Full documentation & setup guide
```

---

## 🧬 Exact Feature Alignment (15 Input Columns)

The model strictly consumes 15 input features in the exact following column order:

| Index | Feature Column | Data Type | Permitted Values / Clinical Range |
| :---: | :--- | :---: | :--- |
| **0** | `year` | integer | `2015` to `2022` (default: `2019`) |
| **1** | `gender` | categorical | `Female` (0), `Male` (1), `Other` (2) |
| **2** | `age` | float | `0.0` to `120.0` years |
| **3** | `location` | categorical | 55 US States & Territories (alphabetically encoded) |
| **4** | `race:AfricanAmerican`| binary | `0` or `1` |
| **5** | `race:Asian` | binary | `0` or `1` |
| **6** | `race:Caucasian` | binary | `0` or `1` |
| **7** | `race:Hispanic` | binary | `0` or `1` |
| **8** | `race:Other` | binary | `0` or `1` |
| **9** | `hypertension` | binary | `0` (No) or `1` (Yes) |
| **10** | `heart_disease` | binary | `0` (No) or `1` (Yes) |
| **11** | `smoking_history` | categorical | `No Info` (0), `current` (1), `ever` (2), `former` (3), `never` (4), `not current` (5) |
| **12** | `bmi` | float | `10.0` to `70.0` kg/m² (auto-calculated from height & weight) |
| **13** | `hbA1c_level` | float | `3.0` to `15.0` % (Normal: <5.7%, Prediabetes: 5.7–6.4%, Diabetes: ≥6.5%) |
| **14** | `blood_glucose_level` | float | `50` to `400` mg/dL (Normal: 70–99, Impaired: 100–125, Diabetes: ≥126) |

---

## 🚀 Windows Step-by-Step Setup Guide

Follow these simple commands in PowerShell or Command Prompt:

### 1. Open Terminal & Navigate to Project
```powershell
cd "d:\Diabites Prediction\diabetes-app"
```

### 2. Create Python Virtual Environment
```powershell
python -m venv venv
```

### 3. Activate Virtual Environment
In PowerShell:
```powershell
.\venv\Scripts\Activate.ps1
```
*(If PowerShell execution policy blocks activation, run: `Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned`)*  
In Command Prompt (cmd.exe):
```cmd
venv\Scripts\activate.bat
```

### 4. Install Dependencies
```powershell
pip install -r requirements.txt
```

### 5. Train the Model & Generate Artifacts
```powershell
python model/train.py
```
*Output: Loads dataset, drops 14 duplicates, fits LabelEncoders, trains Random Forest + comparison models, and saves `model.pkl`, `encoders.pkl`, and `metrics.json`.*

### 6. Start the Flask Web Application
```powershell
python app.py
```

### 7. Open Application in Web Browser
Open your browser and visit:
👉 **[http://127.0.0.1:5000](http://127.0.0.1:5000)**

---

## 📡 REST API Reference

### `POST /api/predict`
Calculates diabetes risk, probability percentage, biomarker risk drivers, and tailored lifestyle advice.

#### Request Headers
```http
Content-Type: application/json
```

#### Request Payload Example
```json
{
  "gender": "Female",
  "age": 45,
  "bmi": 28.4,
  "hypertension": 1,
  "heart_disease": 0,
  "smoking_history": "former",
  "hbA1c_level": 6.2,
  "blood_glucose_level": 115,
  "year": 2019,
  "location": "California",
  "race": "Caucasian"
}
```

#### Response Example
```json
{
  "status": "success",
  "prediction": 1,
  "probability_percent": 54.3,
  "risk_level": "Moderate",
  "risk_level_bn": "মাঝারি ঝুঁকি",
  "risk_color": "#f59e0b",
  "risk_badge": "Moderate Risk (Borderline)",
  "summary": "Your estimated risk is moderate (54.3%). One or more biomarkers fall into borderline ranges...",
  "top_contributing_factors": [
    {
      "factor": "HbA1c Level",
      "value": "6.2%",
      "status": "Prediabetic Range (5.7–6.4%)",
      "severity": "medium",
      "impact_weight": 20.0
    },
    {
      "factor": "Blood Glucose",
      "value": "115 mg/dL",
      "status": "Impaired Fasting Glucose (100–125 mg/dL)",
      "severity": "medium",
      "impact_weight": 15.0
    }
  ],
  "personalized_tips": [
    {
      "en": "Your numbers reflect prediabetes. Clinical trials show losing 5–7% of body weight and moderate exercise reduces progression to type 2 diabetes by 58%.",
      "bn": "আপনার ফলাফল প্রিডায়াবেটিস নির্দেশ করে। মাত্র ৫-৭% ওজন কমানো এবং নিয়মিত ব্যায়াম ডায়াবেটিসে রূপান্তর ৫৮% কমিয়ে দেয়।"
    }
  ],
  "disclaimer": "Educational and research use only. This prediction is not a clinical medical diagnosis. Consult a licensed physician."
}
```

### `GET /api/metrics`
Returns complete evaluation metrics, 20k test confusion matrix, feature importances, and the 9-model comparison benchmark.

### `GET /api/locations`
Returns an array of all 55 supported US states and territories for dynamic form population.

### `GET /api/health`
Returns health check status and model verification.

---

## 🔬 Research Benchmark Comparison Table

Evaluated on 20,000 stratified test cases from the 100,000 dataset:

| Model / Algorithm | Accuracy | Precision | Recall | F1-Score | ROC-AUC |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Gradient Boosting** | **97.32%** | **0.9893** | 0.6977 | **0.8183** | 0.9791 |
| **Random Forest (Baseline 100)** | 97.28% | 0.9869 | 0.6954 | 0.8159 | 0.9782 |
| **Random Forest (Balanced 300)** | 96.55% | 0.8362 | **0.7388** | 0.7845 | 0.9721 |
| **CatBoost** | 97.25% | 0.9609 | 0.7110 | 0.8173 | 0.9792 |
| **XGBoost** | 97.23% | 0.9544 | 0.7139 | 0.8168 | 0.9789 |
| **Stacking (XGBoost + CatBoost)** | 97.20% | 0.9446 | 0.7191 | 0.8165 | **0.9796** |
| **Logistic Regression** | 96.06% | 0.8751 | 0.6358 | 0.7365 | 0.9580 |
| **Decision Tree** | 95.36% | 0.7227 | 0.7532 | 0.7376 | 0.8624 |
| **K-Nearest Neighbors (KNN)** | 94.56% | 0.8468 | 0.4538 | 0.5909 | 0.8845 |
| **Support Vector Machine (SVM)** | 93.95% | 1.0000 | 0.3012 | 0.4629 | 0.9412 |
| **Gaussian Naive Bayes** | 90.09% | 0.4492 | 0.6416 | 0.5284 | 0.8930 |

---

## ⚠️ Medical & Ethical Disclaimer

**Educational and Research Purposes Only.**  
DiabetesCare AI is an experimental clinical machine learning decision support prototype developed as part of an academic final year design project. **It does not provide medical diagnosis, medical advice, or treatment.** Always seek the guidance of a qualified medical doctor or endocrinologist regarding any medical condition or symptoms.
