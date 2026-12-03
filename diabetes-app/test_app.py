"""
DiabetesCare AI - Automated Test Suite
======================================
Tests:
1. Flask routes (/, /predict, /insights, /about)
2. API endpoints (/api/health, /api/locations, /api/metrics)
3. Prediction endpoint (/api/predict) with 3 sample cases:
   - Healthy sample (young, low glucose, normal HbA1c, no comorbidities)
   - Borderline sample (middle-aged, prediabetic HbA1c, overweight, hypertension)
   - High-Risk sample (older, diabetic HbA1c, high glucose, obese, multiple comorbidities)
4. Range validation & error handling
"""

import os
import sys

# Limit OpenBLAS & OpenMP thread pools to prevent memory allocation failure on Windows
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMEXPR_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
import json
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from app import app


class DiabetesCareTestCase(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        self.client = app.test_client()

    def test_pages(self):
        """Test web page routes return 200 OK and expected HTML."""
        routes = ["/", "/predict", "/insights", "/about"]
        for route in routes:
            resp = self.client.get(route)
            self.assertEqual(resp.status_code, 200, f"Route {route} failed with {resp.status_code}")
            self.assertIn(b"DiabetesCare AI", resp.data)
        print("✅ All 4 Web Page routes (/, /predict, /insights, /about) returned 200 OK.")

    def test_api_health(self):
        """Test /api/health endpoint."""
        resp = self.client.get("/api/health")
        self.assertEqual(resp.status_code, 200)
        data = resp.get_json()
        self.assertEqual(data["status"], "healthy")
        self.assertTrue(data["model_loaded"])
        self.assertTrue(data["encoders_loaded"])
        self.assertEqual(data["feature_count"], 15)
        print("✅ /api/health verified: Model and Encoders loaded, 15 features active.")

    def test_api_locations(self):
        """Test /api/locations endpoint."""
        resp = self.client.get("/api/locations")
        self.assertEqual(resp.status_code, 200)
        data = resp.get_json()
        self.assertEqual(data["status"], "success")
        self.assertEqual(len(data["locations"]), 55)
        print(f"✅ /api/locations verified: {len(data['locations'])} states/territories loaded.")

    def test_api_metrics(self):
        """Test /api/metrics endpoint."""
        resp = self.client.get("/api/metrics")
        self.assertEqual(resp.status_code, 200)
        data = resp.get_json()
        self.assertIn("evaluation", data)
        self.assertIn("feature_importances", data)
        self.assertIn("research_benchmarks", data)
        print(f"✅ /api/metrics verified: Primary RF Accuracy: {data['evaluation']['accuracy']*100:.2f}%, Top feature: {data['feature_importances'][0]['feature']} ({data['feature_importances'][0]['percentage']}%)")

    def test_sample_case_1_healthy(self):
        """Case 1: Healthy Patient (Expected: Low Risk < 30%)."""
        payload = {
            "gender": "Female",
            "age": 28,
            "bmi": 21.3,
            "hypertension": 0,
            "heart_disease": 0,
            "smoking_history": "never",
            "hbA1c_level": 4.8,
            "blood_glucose_level": 85,
            "year": 2019,
            "location": "California",
            "race": "Caucasian"
        }
        resp = self.client.post("/api/predict", data=json.dumps(payload), content_type="application/json")
        self.assertEqual(resp.status_code, 200)
        data = resp.get_json()
        self.assertEqual(data["status"], "success")
        self.assertEqual(data["prediction"], 0)
        self.assertEqual(data["risk_level"], "Low")
        self.assertLess(data["probability_percent"], 30.0)
        self.assertGreaterEqual(len(data["personalized_tips"]), 4)
        print(f"✅ Sample 1 [Healthy]: Risk={data['risk_level']}, Prob={data['probability_percent']}%, Factors={len(data['top_contributing_factors'])}, Tips={len(data['personalized_tips'])}")

    def test_sample_case_2_borderline(self):
        """Case 2: Borderline Patient (Expected: Moderate Risk 30% - 60%)."""
        payload = {
            "gender": "Male",
            "age": 56,
            "bmi": 29.4,
            "hypertension": 1,
            "heart_disease": 1,
            "smoking_history": "former",
            "hbA1c_level": 6.4,
            "blood_glucose_level": 130,
            "year": 2019,
            "location": "Texas",
            "race": "Caucasian"
        }
        resp = self.client.post("/api/predict", data=json.dumps(payload), content_type="application/json")
        self.assertEqual(resp.status_code, 200)
        data = resp.get_json()
        self.assertEqual(data["status"], "success")
        self.assertEqual(data["risk_level"], "Moderate")
        self.assertTrue(30.0 <= data["probability_percent"] <= 60.0)
        self.assertGreaterEqual(len(data["personalized_tips"]), 4)
        print(f"✅ Sample 2 [Borderline]: Risk={data['risk_level']}, Prob={data['probability_percent']}%, Factors={len(data['top_contributing_factors'])}, Tips={len(data['personalized_tips'])}")

    def test_sample_case_3_high_risk(self):
        """Case 3: High Risk Patient (Expected: High Risk > 60%)."""
        payload = {
            "gender": "Male",
            "age": 62,
            "bmi": 33.9,
            "hypertension": 1,
            "heart_disease": 1,
            "smoking_history": "current",
            "hbA1c_level": 8.4,
            "blood_glucose_level": 185,
            "year": 2019,
            "location": "New York",
            "race": "AfricanAmerican"
        }
        resp = self.client.post("/api/predict", data=json.dumps(payload), content_type="application/json")
        self.assertEqual(resp.status_code, 200)
        data = resp.get_json()
        self.assertEqual(data["status"], "success")
        self.assertEqual(data["prediction"], 1)
        self.assertEqual(data["risk_level"], "High")
        self.assertGreater(data["probability_percent"], 60.0)
        self.assertGreaterEqual(len(data["personalized_tips"]), 4)
        print(f"✅ Sample 3 [High-Risk]: Risk={data['risk_level']}, Prob={data['probability_percent']}%, Factors={len(data['top_contributing_factors'])}, Tips={len(data['personalized_tips'])}")

    def test_validation_errors(self):
        """Test validation error responses for out-of-range inputs."""
        # Age out of range
        resp = self.client.post("/api/predict", data=json.dumps({"age": 150, "gender": "Male"}), content_type="application/json")
        self.assertEqual(resp.status_code, 400)
        
        # BMI out of range
        resp = self.client.post("/api/predict", data=json.dumps({"age": 40, "gender": "Male", "bmi": 5}), content_type="application/json")
        self.assertEqual(resp.status_code, 400)

        # HbA1c out of range
        resp = self.client.post("/api/predict", data=json.dumps({"age": 40, "gender": "Male", "bmi": 25, "hbA1c_level": 20}), content_type="application/json")
        self.assertEqual(resp.status_code, 400)
        print("✅ Validation error handling verified (proper 400 responses on invalid ranges).")


if __name__ == "__main__":
    unittest.main()
