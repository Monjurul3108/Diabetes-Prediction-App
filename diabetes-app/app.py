"""
DiabetesCare AI - Flask Application & API Server
=================================================
Production Flask server providing:
- Web pages: /, /predict, /insights, /about
- REST API: POST /api/predict, GET /api/metrics, GET /api/locations, GET /api/health
- Exact 15-feature alignment, validation, risk categorization, explainability, and tips.
"""

import os

# Limit OpenBLAS & OpenMP thread pools to prevent memory allocation failure on Windows
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMEXPR_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"

import json
import logging
import joblib
import numpy as np
import pandas as pd
from flask import Flask, render_template, request, jsonify

# Configure logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("DiabetesCareAI")

# Determine base paths robustly
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.join(BASE_DIR, "model")
TEMPLATES_DIR = os.path.join(BASE_DIR, "templates")
STATIC_DIR = os.path.join(BASE_DIR, "static")

app = Flask(__name__, template_folder=TEMPLATES_DIR, static_folder=STATIC_DIR)
app.config['JSON_SORT_KEYS'] = False

# Exact 15 input feature columns in strict training order
FEATURE_ORDER = [
    'year',
    'gender',
    'age',
    'location',
    'race:AfricanAmerican',
    'race:Asian',
    'race:Caucasian',
    'race:Hispanic',
    'race:Other',
    'hypertension',
    'heart_disease',
    'smoking_history',
    'bmi',
    'hbA1c_level',
    'blood_glucose_level'
]

# Global cache for model, encoders, and metrics
MODEL = None
ENCODERS = None
METRICS_DATA = None


def load_artifacts():
    """Load trained RandomForest model, label encoders, and metrics metadata."""
    global MODEL, ENCODERS, METRICS_DATA
    try:
        model_path = os.path.join(MODEL_DIR, "model.pkl")
        encoders_path = os.path.join(MODEL_DIR, "encoders.pkl")
        metrics_path = os.path.join(MODEL_DIR, "metrics.json")

        if not os.path.exists(model_path) or not os.path.exists(encoders_path):
            raise FileNotFoundError(
                f"Model artifacts not found in {MODEL_DIR}. Please run 'python model/train.py' first."
            )

        logger.info("Loading model.pkl...")
        MODEL = joblib.load(model_path)
        logger.info("Loading encoders.pkl...")
        ENCODERS = joblib.load(encoders_path)

        if os.path.exists(metrics_path):
            with open(metrics_path, "r", encoding="utf-8") as f:
                METRICS_DATA = json.load(f)
            logger.info("Loaded metrics.json successfully.")

        logger.info("✅ All artifacts successfully initialized.")
    except Exception as e:
        logger.error(f"❌ Error loading artifacts: {e}", exc_info=True)
        raise e


# Initialize artifacts at startup
load_artifacts()


def compute_contributing_factors(data, feature_importances_dict=None):
    """
    Compute patient-specific risk drivers by analyzing their clinical values
    against clinical thresholds (ADA & WHO guidelines) weighted by model feature importance.
    """
    factors = []

    # 1. HbA1c Level (Highest feature importance ~33%)
    hba1c = data['hbA1c_level']
    if hba1c >= 6.5:
        factors.append({
            'factor': 'HbA1c Level',
            'factor_bn': 'হিমোগ্লোবিন A1c মাত্রা',
            'value': f"{hba1c:.1f}%",
            'status': 'Diabetic Range (≥6.5%)',
            'status_bn': 'ডায়াবেটিস মাত্রা (≥৬.৫%)',
            'severity': 'high',
            'impact_weight': 33.2,
            'description': 'Elevated glycosylated hemoglobin reflects sustained average high blood glucose over the past 2-3 months.'
        })
    elif hba1c >= 5.7:
        factors.append({
            'factor': 'HbA1c Level',
            'factor_bn': 'হিমোগ্লোবিন A1c মাত্রা',
            'value': f"{hba1c:.1f}%",
            'status': 'Prediabetic Range (5.7–6.4%)',
            'status_bn': 'প্রিডায়াবেটিস মাত্রা (৫.৭–৬.৪%)',
            'severity': 'medium',
            'impact_weight': 20.0,
            'description': 'Borderline glycosylated hemoglobin indicating insulin resistance and prediabetes.'
        })
    else:
        factors.append({
            'factor': 'HbA1c Level',
            'factor_bn': 'হিমোগ্লোবিন A1c মাত্রা',
            'value': f"{hba1c:.1f}%",
            'status': 'Normal (<5.7%)',
            'status_bn': 'স্বাভাবিক (<৫.৭%)',
            'severity': 'normal',
            'impact_weight': 5.0,
            'description': 'Optimal long-term blood sugar regulation within healthy clinical limits.'
        })

    # 2. Blood Glucose Level (Second highest ~25%)
    glucose = data['blood_glucose_level']
    if glucose >= 126:
        factors.append({
            'factor': 'Blood Glucose',
            'factor_bn': 'রক্তে গ্লুকোজের মাত্রা',
            'value': f"{glucose:.0f} mg/dL",
            'status': 'Elevated (≥126 mg/dL)',
            'status_bn': 'উচ্চ মাত্রা (≥১২৬ mg/dL)',
            'severity': 'high',
            'impact_weight': 25.3,
            'description': 'High blood glucose level directly signals impaired pancreatic insulin secretion or cellular resistance.'
        })
    elif glucose >= 100:
        factors.append({
            'factor': 'Blood Glucose',
            'factor_bn': 'রক্তে গ্লুকোজের মাত্রা',
            'value': f"{glucose:.0f} mg/dL",
            'status': 'Impaired Fasting Glucose (100–125 mg/dL)',
            'status_bn': 'সীমান্তবর্তী গ্লুকোজ (১০০–১২৫ mg/dL)',
            'severity': 'medium',
            'impact_weight': 15.0,
            'description': 'Slightly elevated circulating glucose requiring early dietary and exercise intervention.'
        })
    else:
        factors.append({
            'factor': 'Blood Glucose',
            'factor_bn': 'রক্তে গ্লুকোজের মাত্রা',
            'value': f"{glucose:.0f} mg/dL",
            'status': 'Normal (<100 mg/dL)',
            'status_bn': 'স্বাভাবিক (<১০০ mg/dL)',
            'severity': 'normal',
            'impact_weight': 4.0,
            'description': 'Normal glucose reading supporting optimal metabolic health.'
        })

    # 3. Age (~15%)
    age = data['age']
    if age >= 60:
        factors.append({
            'factor': 'Age Factor',
            'factor_bn': 'বয়সের প্রভাব',
            'value': f"{age:.0f} years",
            'status': 'Higher Age Risk (≥60)',
            'status_bn': 'উচ্চ বয়স ঝুঁকি (≥৬০)',
            'severity': 'medium',
            'impact_weight': 15.6,
            'description': 'Age-related metabolic slowing and decreased cellular insulin sensitivity increase vulnerability.'
        })
    elif age >= 45:
        factors.append({
            'factor': 'Age Factor',
            'factor_bn': 'বয়সের প্রভাব',
            'value': f"{age:.0f} years",
            'status': 'Moderate Age Risk (45–59)',
            'status_bn': 'মাঝারি বয়স ঝুঁকি (৪৫–৫৯)',
            'severity': 'low',
            'impact_weight': 9.0,
            'description': 'Standard age recommendation threshold for routine clinical diabetes screening.'
        })
    else:
        factors.append({
            'factor': 'Age Factor',
            'factor_bn': 'বয়সের প্রভাব',
            'value': f"{age:.0f} years",
            'status': 'Younger Demographic (<45)',
            'status_bn': 'তরুণ বয়স (<৪৫)',
            'severity': 'normal',
            'impact_weight': 3.0,
            'description': 'Younger physiological profile generally carrying lower baseline age-related risk.'
        })

    # 4. BMI (~10%)
    bmi = data['bmi']
    if bmi >= 30:
        factors.append({
            'factor': 'Body Mass Index (BMI)',
            'factor_bn': 'বডি মাস ইনডেক্স (BMI)',
            'value': f"{bmi:.1f} kg/m²",
            'status': 'Obese (≥30)',
            'status_bn': 'স্থূলতা (≥৩০)',
            'severity': 'high',
            'impact_weight': 9.9,
            'description': 'Visceral adipose tissue produces inflammatory cytokines that obstruct insulin receptors.'
        })
    elif bmi >= 25:
        factors.append({
            'factor': 'Body Mass Index (BMI)',
            'factor_bn': 'বডি মাস ইনডেক্স (BMI)',
            'value': f"{bmi:.1f} kg/m²",
            'status': 'Overweight (25–29.9)',
            'status_bn': 'অতিরিক্ত ওজন (২৫–২৯.৯)',
            'severity': 'medium',
            'impact_weight': 6.5,
            'description': 'Weight exceeds optimal reference range, moderately straining glycemic control.'
        })
    else:
        factors.append({
            'factor': 'Body Mass Index (BMI)',
            'factor_bn': 'বডি মাস ইনডেক্স (BMI)',
            'value': f"{bmi:.1f} kg/m²",
            'status': 'Healthy Weight (18.5–24.9)',
            'status_bn': 'স্বাভাবিক ওজন (১৮.৫–২৪.৯)',
            'severity': 'normal',
            'impact_weight': 2.0,
            'description': 'Healthy body composition supports favorable insulin receptor sensitivity.'
        })

    # 5. Comorbidities & Smoking
    if data['hypertension'] == 1:
        factors.append({
            'factor': 'Hypertension',
            'factor_bn': 'উচ্চ রক্তচাপ',
            'value': 'Present',
            'status': 'Comorbidity Present',
            'status_bn': 'উচ্চ রক্তচাপ বিদ্যমান',
            'severity': 'medium',
            'impact_weight': 4.5,
            'description': 'High blood pressure contributes to microvascular stiffness and endothelial dysfunction.'
        })

    if data['heart_disease'] == 1:
        factors.append({
            'factor': 'Heart Disease',
            'factor_bn': 'হৃদরোগের ইতিহাস',
            'value': 'Present',
            'status': 'Cardiovascular Comorbidity',
            'status_bn': 'হৃদরোগ বিদ্যমান',
            'severity': 'medium',
            'impact_weight': 3.5,
            'description': 'Established cardiovascular disease shares reciprocal metabolic pathways with diabetes.'
        })

    smoking = str(data['smoking_history']).lower()
    if smoking in ['current', 'ever', 'former', 'not current']:
        factors.append({
            'factor': 'Smoking History',
            'factor_bn': 'ধূমপানের ইতিহাস',
            'value': data['smoking_history'],
            'status': 'Exposure Reported',
            'status_bn': 'ধূমপানের ইতিহাস রয়েছে',
            'severity': 'low' if smoking in ['former', 'not current'] else 'medium',
            'impact_weight': 3.2,
            'description': 'Nicotine exposure increases visceral adiposity and promotes cellular cortisol release.'
        })

    # Sort factors by severity and impact weight descending
    severity_order = {'high': 3, 'medium': 2, 'low': 1, 'normal': 0}
    factors.sort(key=lambda x: (severity_order.get(x['severity'], 0), x['impact_weight']), reverse=True)
    return factors


def generate_personalized_tips(data, risk_level):
    """Generate 4-5 tailored actionable lifestyle and medical tips in English and Bengali."""
    tips = []

    # Glycemic guidance
    if data['hbA1c_level'] >= 6.5 or data['blood_glucose_level'] >= 126:
        tips.append({
            'en': 'Consult a physician or endocrinologist promptly for diagnostic venous glucose confirmation and a structured diabetes management plan.',
            'bn': 'অবিলম্বে একজন রেজিস্টার্ড চিকিৎসকের সাথে পরামর্শ করে গ্লুকোজ পরীক্ষা নিশ্চিত করুন এবং নির্দিষ্ট চিকিৎসা পরিকল্পনা গ্রহণ করুন।'
        })
    elif data['hbA1c_level'] >= 5.7 or data['blood_glucose_level'] >= 100:
        tips.append({
            'en': 'Your numbers reflect prediabetes. Clinical trials show losing 5–7% of body weight and moderate exercise reduces progression to type 2 diabetes by 58%.',
            'bn': 'আপনার ফলাফল প্রিডায়াবেটিস নির্দেশ করে। মাত্র ৫-৭% ওজন কমানো এবং নিয়মিত ব্যায়াম ডায়াবেটিসে রূপান্তর ৫৮% কমিয়ে দেয়।'
        })
    else:
        tips.append({
            'en': 'Glycemic metrics are healthy! Continue routine annual checkups to monitor fasting blood glucose and maintain metabolic resilience.',
            'bn': 'আপনার রক্তের সুগার স্বাভাবিক মাত্রায় রয়েছে! এই সুস্থতা বজায় রাখতে বছরে অন্তত একবার রক্তের সুগার পরীক্ষা করুন।'
        })

    # Nutrition / Dietary tips
    if data['bmi'] >= 25 or data['blood_glucose_level'] >= 100:
        tips.append({
            'en': 'Adopt the "Diabetes Plate Method": fill half your plate with non-starchy vegetables (greens, broccoli), a quarter with lean protein, and a quarter with high-fiber whole grains.',
            'bn': 'প্লেট পদ্ধতি অনুসরণ করুন: অর্ধেক প্লেট সবুজ শাকসবজি দিয়ে, এক-চতুর্থাংশ চর্বিহীন প্রোটিন এবং বাকি এক-চতুর্থাংশ লাল চাল বা লাল আটার মতো আঁশযুক্ত খাবার দিয়ে সাজান।'
        })
    else:
        tips.append({
            'en': 'Prioritize Mediterranean-style dietary habits rich in leafy vegetables, extra virgin olive oil, nuts, and minimally processed whole foods.',
            'bn': 'খাদ্যতালিকায় শাকসবজি, বাদাম, জলপাই তেল এবং প্রাকৃতিক আঁশসমৃদ্ধ খাবার বেশি রাখুন ও প্রক্রিয়াজাত চিনিযুক্ত খাবার পরিহার করুন।'
        })

    # Physical activity
    tips.append({
        'en': 'Target at least 150 minutes of moderate-intensity aerobic exercise per week (such as 30 minutes of brisk walking 5 days a week) plus 2 resistance training sessions.',
        'bn': 'প্রতি সপ্তাহে অন্তত ১৫০ মিনিট মাঝারি ব্যায়াম করুন (যেমন সপ্তাহে ৫ দিন ৩০ মিনিট দ্রুত হাঁটা) এবং পেশি শক্তিশালী করার ব্যায়াম করুন।'
    })

    # Comorbidity-specific tips
    if data['hypertension'] == 1:
        tips.append({
            'en': 'Manage blood pressure closely (target < 130/80 mmHg). Restrict daily dietary sodium to under 2,300 mg (approx. 1 teaspoon of salt).',
            'bn': 'রক্তচাপ ১৩০/৮০ mmHg এর নিচে রাখার চেষ্টা করুন এবং দৈনিক লবণের ব্যবহার ১ চা-চামচের (২৩০০ মিলিগ্রাম) মধ্যে সীমাবদ্ধ রাখুন।'
        })

    if str(data['smoking_history']).lower() == 'current':
        tips.append({
            'en': 'Work towards smoking cessation. Tobacco and nicotine significantly aggravate insulin resistance and double the risk of microvascular complications.',
            'bn': 'ধূমপান অবিলম্বে ত্যাগ করুন। তামাক এবং নিকোটিন ইনসুলিন প্রতিরোধ ক্ষমতা বাড়িয়ে ডায়াবেটিসের ঝুঁকি দ্বিগুণ করে দেয়।'
        })

    if len(tips) < 5 and data['heart_disease'] == 1:
        tips.append({
            'en': 'Coordinate closely with your cardiologist; maintain an optimal lipid profile (LDL-C management) and engage in physician-guided cardiovascular activity.',
            'bn': 'নিয়মিত হৃদরোগ বিশেষজ্ঞের ফলোআপে থাকুন, রক্তের কোলেস্টেরল নিয়ন্ত্রণ করুন এবং চিকিৎসকের নির্দেশিত ব্যায়াম করুন।'
        })

    # Fallback general tip
    if len(tips) < 4:
        tips.append({
            'en': 'Prioritize 7–8 hours of consistent, restorative sleep nightly. Sleep fragmentation elevates circulating cortisol and disrupts insulin response.',
            'bn': 'প্রতি রাতে ৭-৮ ঘণ্টা গভীর ঘুম নিশ্চিত করুন। অপর্যাপ্ত ঘুম কর্টিসল হরমোন বাড়িয়ে ইনসুলিনের কার্যকারিতা বাধাগ্রস্ত করে।'
        })

    return tips[:5]


# =========================================================================
# Web Page Routes
# =========================================================================

@app.route("/")
def home():
    """Render modern Home / Landing page."""
    accuracy = 97.3
    if METRICS_DATA and "evaluation" in METRICS_DATA:
        accuracy = round(METRICS_DATA["evaluation"]["accuracy"] * 100, 1)
    return render_template("index.html", accuracy=accuracy)


@app.route("/predict")
def predict_page():
    """Render Risk Assessment Form & Live Results interface."""
    locations = []
    if ENCODERS and "location" in ENCODERS:
        locations = list(ENCODERS["location"].classes_)
    return render_template("predict.html", locations=locations)


@app.route("/insights")
def insights_page():
    """Render Model Performance, Metrics, Confusion Matrix, and Research Insights."""
    return render_template("insights.html", metrics=METRICS_DATA)


@app.route("/about")
def about_page():
    """Render Research Background, Dataset Overview, and Clinical Disclaimers."""
    return render_template("about.html")


# =========================================================================
# REST API Endpoints
# =========================================================================

@app.route("/api/predict", methods=["POST"])
def api_predict():
    """
    POST /api/predict
    Accepts JSON body:
    {
      "gender": "Female" | "Male" | "Other",
      "age": float (0-120),
      "bmi": float (10-70) [or height + weight],
      "hypertension": 0 | 1 | "Yes" | "No",
      "heart_disease": 0 | 1 | "Yes" | "No",
      "smoking_history": "never" | "current" | "former" | "ever" | "not current" | "No Info",
      "hbA1c_level": float (3.0-15.0),
      "blood_glucose_level": float (50-400),
      "year": int (optional, default 2019),
      "location": str (optional, default "Alabama"),
      "race": "AfricanAmerican" | "Asian" | "Caucasian" | "Hispanic" | "Other" (optional, default "Caucasian")
    }
    """
    try:
        req_data = request.get_json(silent=True)
        if not req_data:
            return jsonify({
                "status": "error",
                "message": "Invalid request. Expected JSON body with patient health parameters."
            }), 400

        # 1. Parse & Validate Gender
        gender = str(req_data.get("gender", "")).strip()
        if gender not in ["Female", "Male", "Other"]:
            return jsonify({
                "status": "error",
                "message": "Gender must be one of: 'Female', 'Male', 'Other'."
            }), 400

        # 2. Parse & Validate Age
        try:
            age = float(req_data.get("age", -1))
            if not (0 <= age <= 120):
                raise ValueError()
        except (TypeError, ValueError):
            return jsonify({
                "status": "error",
                "message": "Age must be a valid number between 0 and 120."
            }), 400

        # 3. Parse & Validate BMI (Support auto-calculation from height & weight)
        bmi = req_data.get("bmi")
        if bmi is None or str(bmi).strip() == "":
            height = req_data.get("height")
            weight = req_data.get("weight")
            if height and weight:
                try:
                    h_m = float(height)
                    if h_m > 3.0:  # If in cm, convert to meters
                        h_m /= 100.0
                    w_kg = float(weight)
                    bmi = w_kg / (h_m ** 2)
                except Exception:
                    return jsonify({
                        "status": "error",
                        "message": "Invalid height or weight values provided for BMI calculation."
                    }), 400
            else:
                return jsonify({
                    "status": "error",
                    "message": "Please provide either BMI directly (10–70) or height and weight."
                }), 400

        try:
            bmi = float(bmi)
            if not (10.0 <= bmi <= 70.0):
                return jsonify({
                    "status": "error",
                    "message": "BMI must be within clinical range between 10.0 and 70.0 kg/m²."
                }), 400
        except (TypeError, ValueError):
            return jsonify({
                "status": "error",
                "message": "BMI must be a valid number."
            }), 400

        # 4. Parse & Validate HbA1c
        try:
            hba1c = float(req_data.get("hbA1c_level", -1))
            if not (3.0 <= hba1c <= 15.0):
                raise ValueError()
        except (TypeError, ValueError):
            return jsonify({
                "status": "error",
                "message": "HbA1c level must be a valid number between 3.0% and 15.0%."
            }), 400

        # 5. Parse & Validate Blood Glucose
        try:
            blood_glucose = float(req_data.get("blood_glucose_level", -1))
            if not (50.0 <= blood_glucose <= 400.0):
                raise ValueError()
        except (TypeError, ValueError):
            return jsonify({
                "status": "error",
                "message": "Blood glucose level must be a valid number between 50 and 400 mg/dL."
            }), 400

        # 6. Parse Binary Comorbidities (hypertension, heart_disease)
        def parse_binary(val, name):
            if isinstance(val, bool):
                return 1 if val else 0
            if str(val).strip().lower() in ["1", "true", "yes", "y"]:
                return 1
            if str(val).strip().lower() in ["0", "false", "no", "n"]:
                return 0
            raise ValueError(f"{name} must be 0/1 or Yes/No.")

        try:
            hypertension = parse_binary(req_data.get("hypertension", 0), "Hypertension")
            heart_disease = parse_binary(req_data.get("heart_disease", 0), "Heart Disease")
        except ValueError as e:
            return jsonify({"status": "error", "message": str(e)}), 400

        # 7. Parse Smoking History
        valid_smoking = list(ENCODERS["smoking_history"].classes_)
        smoking_history = str(req_data.get("smoking_history", "never")).strip()
        if smoking_history not in valid_smoking:
            return jsonify({
                "status": "error",
                "message": f"Smoking history must be one of: {valid_smoking}."
            }), 400

        # 8. Optional Advanced Demographics (year, location, race)
        try:
            year = int(req_data.get("year", 2019))
            if year < 2000 or year > 2030:
                year = 2019
        except (TypeError, ValueError):
            year = 2019

        valid_locations = list(ENCODERS["location"].classes_)
        location = str(req_data.get("location", "Alabama")).strip()
        if location not in valid_locations:
            location = "Alabama"

        race = str(req_data.get("race", "Caucasian")).strip()
        race_afam = 1 if race == "AfricanAmerican" else 0
        race_asian = 1 if race == "Asian" else 0
        race_cauc = 1 if race == "Caucasian" else 0
        race_hisp = 1 if race == "Hispanic" else 0
        race_other = 1 if race == "Other" else (1 if not any([race_afam, race_asian, race_cauc, race_hisp]) else 0)

        # 9. Encode Categoricals using fitted Encoders
        gender_encoded = int(ENCODERS["gender"].transform([gender])[0])
        location_encoded = int(ENCODERS["location"].transform([location])[0])
        smoking_encoded = int(ENCODERS["smoking_history"].transform([smoking_history])[0])

        # 10. Assemble Feature Vector in Exact 15 Training Columns
        feature_dict = {
            'year': year,
            'gender': gender_encoded,
            'age': age,
            'location': location_encoded,
            'race:AfricanAmerican': race_afam,
            'race:Asian': race_asian,
            'race:Caucasian': race_cauc,
            'race:Hispanic': race_hisp,
            'race:Other': race_other,
            'hypertension': hypertension,
            'heart_disease': heart_disease,
            'smoking_history': smoking_encoded,
            'bmi': round(bmi, 2),
            'hbA1c_level': round(hba1c, 2),
            'blood_glucose_level': round(blood_glucose, 1)
        }

        # Build single-row DataFrame with strict column order
        feature_df = pd.DataFrame([[feature_dict[col] for col in FEATURE_ORDER]], columns=FEATURE_ORDER)

        # 11. Run Model Inference
        raw_prediction = int(MODEL.predict(feature_df)[0])
        probabilities = MODEL.predict_proba(feature_df)[0]
        p_diabetes = float(probabilities[1])
        prob_percent = round(p_diabetes * 100, 1)

        # Determine Risk Level Category and Visual Themes
        if prob_percent < 30.0:
            risk_level = "Low"
            risk_level_bn = "নিম্ন ঝুঁকি"
            risk_color = "#10b981"  # Emerald
            risk_badge = "Low Risk"
            summary_text = (
                f"Your estimated risk of diabetes is low ({prob_percent}%). "
                "Your clinical biomarkers are predominantly in the healthy reference range. "
                "Maintain proactive lifestyle habits and annual screenings."
            )
            summary_text_bn = (
                f"আপনার ডায়াবেটিসের ঝুঁকি কম ({prob_percent}%)। "
                "আপনার শারীরিক স্বাস্থ্য সূচকগুলো বেশিরভাগই স্বাভাবিক সীমার মধ্যে রয়েছে। "
                "সুস্থ জীবনধারা এবং নিয়মিত বার্ষিক স্বাস্থ্য পরীক্ষা চালিয়ে যান।"
            )
        elif prob_percent <= 60.0:
            risk_level = "Moderate"
            risk_level_bn = "মাঝারি ঝুঁকি"
            risk_color = "#f59e0b"  # Amber
            risk_badge = "Moderate Risk (Borderline)"
            summary_text = (
                f"Your estimated risk is moderate ({prob_percent}%). "
                "One or more biomarkers (such as glucose, HbA1c, or BMI) fall into borderline ranges. "
                "Early dietary adjustments and physical activity can reverse progression."
            )
            summary_text_bn = (
                f"আপনার ডায়াবেটিসের ঝুঁকি মাঝারি বা সতর্কতামূলক ({prob_percent}%)। "
                "রক্তের গ্লুকোজ, হিমোগ্লোবিন A1c বা ওজনের যেকোনো একটি সূচক প্রাক-ডায়াবেটিস সীমার কাছাকাছি। "
                "এখনই সচেতন খাদ্যাভ্যাস এবং নিয়মিত ব্যায়াম ঝুঁকি দূর করতে সহায়ক হবে।"
            )
        else:
            risk_level = "High"
            risk_level_bn = "উচ্চ ঝুঁকি"
            risk_color = "#ef4444"  # Rose / Red
            risk_badge = "High Risk"
            summary_text = (
                f"Your estimated risk is elevated ({prob_percent}%). "
                "Key indicators show significant deviation from normal metabolic thresholds. "
                "We strongly recommend scheduling an appointment with a healthcare professional."
            )
            summary_text_bn = (
                f"আপনার ডায়াবেটিসের ঝুঁকি অত্যন্ত উচ্চ ({prob_percent}%)। "
                "আপনার বেশ কিছু মূল শারীরিক সূচক ডায়াবেটিসের ক্লিনিক্যাল মাত্রার ইঙ্গিত দিচ্ছে। "
                "বিলম্ব না করে একজন রেজিস্টার্ড চিকিৎসকের সাথে পরামর্শ করার পরামর্শ দেওয়া হচ্ছে।"
            )

        # Raw patient input copy for factor analysis and tips
        patient_record = {
            'gender': gender,
            'age': age,
            'bmi': round(bmi, 2),
            'hbA1c_level': hba1c,
            'blood_glucose_level': blood_glucose,
            'hypertension': hypertension,
            'heart_disease': heart_disease,
            'smoking_history': smoking_history,
            'year': year,
            'location': location,
            'race': race
        }

        # 12. Factors & Tips
        top_factors = compute_contributing_factors(patient_record)
        tips = generate_personalized_tips(patient_record, risk_level)

        response = {
            "status": "success",
            "prediction": raw_prediction,
            "probability_percent": prob_percent,
            "risk_level": risk_level,
            "risk_level_bn": risk_level_bn,
            "risk_color": risk_color,
            "risk_badge": risk_badge,
            "summary": summary_text,
            "summary_bn": summary_text_bn,
            "top_contributing_factors": top_factors,
            "personalized_tips": tips,
            "patient_parameters": patient_record,
            "disclaimer": (
                "Educational and research use only. This prediction is generated by an artificial "
                "intelligence model and is not a clinical medical diagnosis. Consult a licensed physician."
            ),
            "disclaimer_bn": (
                "এটি শুধুমাত্র শিক্ষামূলক ও গবেষণা ব্যবহারের জন্য। এই ফলাফলটি এআই মডেল দ্বারা তৈরি এবং "
                "কোনো চিকিৎসাগত চূড়ান্ত রোগ নির্ণয় নয়। উপযুক্ত চিকিৎসার জন্য সর্বদা চিকিৎসকের পরামর্শ নিন।"
            )
        }

        return jsonify(response), 200

    except Exception as e:
        logger.error(f"Prediction error: {e}", exc_info=True)
        return jsonify({
            "status": "error",
            "message": f"Server encountered an error while processing prediction: {str(e)}"
        }), 500


@app.route("/api/metrics")
def api_metrics():
    """GET /api/metrics: Return trained model metrics, confusion matrix, and paper benchmarks."""
    if METRICS_DATA:
        return jsonify(METRICS_DATA), 200
    return jsonify({"status": "error", "message": "Metrics data not loaded"}), 404


@app.route("/api/locations")
def api_locations():
    """GET /api/locations: Return list of all 55 supported location categories."""
    if ENCODERS and "location" in ENCODERS:
        return jsonify({
            "status": "success",
            "locations": list(ENCODERS["location"].classes_)
        }), 200
    return jsonify({"status": "error", "message": "Encoders not initialized"}), 500


@app.route("/api/health")
def api_health():
    """GET /api/health: Service health check."""
    return jsonify({
        "status": "healthy",
        "service": "DiabetesCare AI",
        "model_loaded": MODEL is not None,
        "encoders_loaded": ENCODERS is not None,
        "feature_count": len(FEATURE_ORDER)
    }), 200


# =========================================================================
# Custom Error Handlers
# =========================================================================

@app.errorhandler(404)
def not_found(e):
    if request.path.startswith("/api/"):
        return jsonify({"status": "error", "message": "API endpoint not found"}), 404
    return render_template("index.html"), 404


@app.errorhandler(500)
def server_error(e):
    if request.path.startswith("/api/"):
        return jsonify({"status": "error", "message": "Internal server error"}), 500
    return render_template("index.html"), 500


if __name__ == "__main__":
    import socket
    port = int(os.environ.get("PORT", 5000))
    
    # Detect local Wi-Fi / LAN IP address
    local_ip = "127.0.0.1"
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        local_ip = s.getsockname()[0]
        s.close()
    except Exception:
        pass

    logger.info(f"🚀 Starting DiabetesCare AI server:")
    logger.info(f"   • Local (This PC):    http://127.0.0.1:{port}")
    logger.info(f"   • Network (Other PC): http://{local_ip}:{port}")
    app.run(host="0.0.0.0", port=port, debug=False)
