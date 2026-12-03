"""
DiabetesCare AI - Model Training Script
========================================
Reproduces preprocessing and training from the research paper notebook:
- Dataset: Kaggle 100k Clinical Dataset (Comprehensive Diabetes Clinical Dataset)
- Preprocessing: Drops 14 duplicates (99,986 records remain), LabelEncodes 'gender', 'location', 'smoking_history'
- Stratified 80/20 train/test split (random_state=42, stratify=y)
- Model: RandomForestClassifier (n_estimators=300, class_weight='balanced', random_state=42, n_jobs=-1)
- Comparison models: Gradient Boosting, Decision Tree, Logistic Regression, XGBoost, CatBoost
- Outputs: model.pkl, encoders.pkl, metrics.json
"""

import os

# Limit OpenBLAS & OpenMP thread pools to prevent memory allocation failure on Windows
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMEXPR_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"

import json
import time
import joblib
import numpy as np
import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix,
    classification_report
)

# 15 Features in EXACT order expected by model and research paper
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

TARGET_COL = 'diabetes'


def find_dataset():
    """Locate the diabetes_dataset.csv file across common project paths."""
    search_paths = [
        os.path.join(os.path.dirname(__file__), '..', 'data', 'diabetes_dataset.csv'),
        os.path.join(os.path.dirname(__file__), 'data', 'diabetes_dataset.csv'),
        os.path.join(os.getcwd(), 'data', 'diabetes_dataset.csv'),
        os.path.join(os.getcwd(), 'diabetes-app', 'data', 'diabetes_dataset.csv'),
        os.path.join(os.getcwd(), 'diabetes_dataset.csv'),
        os.path.join(os.path.dirname(__file__), 'diabetes_dataset.csv'),
    ]
    for p in search_paths:
        norm_p = os.path.abspath(p)
        if os.path.isfile(norm_p):
            return norm_p
    raise FileNotFoundError("Could not locate diabetes_dataset.csv. Please place it in data/ or root directory.")


def train_and_evaluate():
    start_total_time = time.time()
    print("=" * 72)
    print("  🩸 DiabetesCare AI - Research Model Training Pipeline")
    print("=" * 72)

    # 1. Load Data
    data_path = find_dataset()
    print(f"\n[1/6] Loading clinical dataset from:\n      -> {data_path}")
    df = pd.read_csv(data_path)
    initial_rows, initial_cols = df.shape
    print(f"      Initial shape: {initial_rows:,} rows, {initial_cols} columns")

    # 2. Duplicate Removal
    duplicate_count = int(df.duplicated().sum())
    print(f"\n[2/6] Checking duplicates: Found {duplicate_count} duplicate row(s)")
    if duplicate_count > 0:
        df.drop_duplicates(inplace=True)
        print(f"      Dropped {duplicate_count} duplicates. Retained: {len(df):,} unique clinical records.")

    # 3. Label Encoding
    print(f"\n[3/6] Fitting LabelEncoders for categorical columns (gender, location, smoking_history)...")
    encoders = {}
    categorical_cols = ['gender', 'location', 'smoking_history']

    for col in categorical_cols:
        le = LabelEncoder()
        df[col] = le.fit_transform(df[col].astype(str))
        encoders[col] = le
        classes_str = ", ".join([f"'{c}'={i}" for i, c in enumerate(le.classes_[:6])])
        if len(le.classes_) > 6:
            classes_str += f", ... ({len(le.classes_)} total)"
        print(f"      • {col:16s} -> {classes_str}")

    # Ensure all required features are present
    missing_cols = [c for c in FEATURE_ORDER if c not in df.columns]
    if missing_cols:
        raise ValueError(f"Missing required feature columns: {missing_cols}")

    X = df[FEATURE_ORDER]
    y = df[TARGET_COL]

    # Target class distribution
    class_0_count = int((y == 0).sum())
    class_1_count = int((y == 1).sum())
    pos_rate = (class_1_count / len(y)) * 100
    print(f"\n      Target Distribution: Non-Diabetic (0): {class_0_count:,} ({100-pos_rate:.1f}%), Diabetic (1): {class_1_count:,} ({pos_rate:.1f}%)")

    # 4. Stratified Split (80% train, 20% test)
    print(f"\n[4/6] Splitting dataset: 80% train / 20% test (stratified, random_state=42)...")
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    print(f"      Train set: {len(X_train):,} samples | Test set: {len(X_test):,} samples")

    # 5. Model Training & Evaluation
    print(f"\n[5/6] Training Primary Model & Comparison Baselines...")
    models = {}
    
    # Primary Production Model: Random Forest (as specified)
    print("      -> Training RandomForestClassifier (n_estimators=300, class_weight='balanced', random_state=42)...")
    t0 = time.time()
    rf = RandomForestClassifier(
        n_estimators=300,
        class_weight='balanced',
        random_state=42,
        n_jobs=-1
    )
    rf.fit(X_train, y_train)
    rf_time = time.time() - t0
    models['Random Forest (Balanced 300)'] = rf
    print(f"         Done in {rf_time:.2f}s")

    # Baseline 1: Standard Random Forest (n=100, default weights as in initial notebook cell)
    print("      -> Training Random Forest (Standard 100)...")
    rf_std = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)
    rf_std.fit(X_train, y_train)
    models['Random Forest (Standard 100)'] = rf_std

    # Baseline 2: Gradient Boosting
    print("      -> Training Gradient Boosting Classifier...")
    gb = GradientBoostingClassifier(n_estimators=100, learning_rate=0.1, random_state=42)
    gb.fit(X_train, y_train)
    models['Gradient Boosting'] = gb

    # Baseline 3: Decision Tree
    print("      -> Training Decision Tree Classifier...")
    dt = DecisionTreeClassifier(random_state=42)
    dt.fit(X_train, y_train)
    models['Decision Tree'] = dt

    # Baseline 4: Logistic Regression
    print("      -> Training Logistic Regression Classifier...")
    lr = LogisticRegression(max_iter=1000, random_state=42)
    lr.fit(X_train, y_train)
    models['Logistic Regression'] = lr

    # Baseline 5: XGBoost (if available)
    try:
        from xgboost import XGBClassifier
        print("      -> Training XGBoost Classifier...")
        xgb = XGBClassifier(n_estimators=100, learning_rate=0.1, max_depth=5, random_state=42, eval_metric='logloss')
        xgb.fit(X_train, y_train)
        models['XGBoost'] = xgb
        print("         XGBoost trained successfully.")
    except Exception as e:
        print(f"         XGBoost skipped: {e}")

    # Baseline 6: CatBoost (if available)
    try:
        from catboost import CatBoostClassifier
        print("      -> Training CatBoost Classifier...")
        cat = CatBoostClassifier(iterations=100, learning_rate=0.1, random_seed=42, verbose=0)
        cat.fit(X_train, y_train)
        models['CatBoost'] = cat
        print("         CatBoost trained successfully.")
    except Exception as e:
        print(f"         CatBoost skipped: {e}")

    # Evaluate each trained model
    comparison_results = []
    print("\n" + "-" * 72)
    print(f"{'Model':<30} | {'Accuracy':<9} | {'Precision':<9} | {'Recall':<9} | {'F1-Score':<9} | {'ROC-AUC':<9}")
    print("-" * 72)

    for name, m in models.items():
        y_pred = m.predict(X_test)
        if hasattr(m, 'predict_proba'):
            y_prob = m.predict_proba(X_test)[:, 1]
            auc = float(roc_auc_score(y_test, y_prob))
        else:
            auc = 0.0

        acc = float(accuracy_score(y_test, y_pred))
        prec = float(precision_score(y_test, y_pred, zero_division=0))
        rec = float(recall_score(y_test, y_pred, zero_division=0))
        f1 = float(f1_score(y_test, y_pred, zero_division=0))

        comparison_results.append({
            'model': name,
            'accuracy': round(acc, 4),
            'precision': round(prec, 4),
            'recall': round(rec, 4),
            'f1_score': round(f1, 4),
            'roc_auc': round(auc, 4)
        })
        print(f"{name:<30} | {acc:<9.4f} | {prec:<9.4f} | {rec:<9.4f} | {f1:<9.4f} | {auc:<9.4f}")
    print("-" * 72)

    # Primary Model Metrics Calculation
    rf_pred = rf.predict(X_test)
    rf_prob = rf.predict_proba(X_test)[:, 1]
    rf_cm = confusion_matrix(y_test, rf_pred).tolist()
    rf_acc = float(accuracy_score(y_test, rf_pred))
    rf_prec = float(precision_score(y_test, rf_pred))
    rf_rec = float(recall_score(y_test, rf_pred))
    rf_f1 = float(f1_score(y_test, rf_pred))
    rf_auc = float(roc_auc_score(y_test, rf_prob))

    # Feature Importances (Gini importance from Random Forest)
    importances = rf.feature_importances_
    total_imp = np.sum(importances)
    feature_importance_list = []
    for feat, imp in zip(FEATURE_ORDER, importances):
        feature_importance_list.append({
            'feature': feat,
            'importance': round(float(imp), 5),
            'percentage': round(float((imp / total_imp) * 100), 2)
        })
    feature_importance_list.sort(key=lambda x: x['importance'], reverse=True)

    print("\n      Top Feature Importances (Random Forest):")
    for item in feature_importance_list[:7]:
        print(f"      • {item['feature']:<22}: {item['percentage']:5.2f}% (Gini: {item['importance']:.4f})")

    # Complete 9-Model Research Paper Comparison Benchmark (from Chapter 4 / Table 4.1 & Stacking)
    research_paper_benchmarks = [
        {"model": "Logistic Regression", "accuracy": 0.9606, "precision": 0.8751, "recall": 0.6358, "f1_score": 0.7365, "roc_auc": 0.9580},
        {"model": "Decision Tree", "accuracy": 0.9536, "precision": 0.7227, "recall": 0.7532, "f1_score": 0.7376, "roc_auc": 0.8624},
        {"model": "Random Forest (Baseline)", "accuracy": 0.9728, "precision": 0.9869, "recall": 0.6954, "f1_score": 0.8159, "roc_auc": 0.9782},
        {"model": "Random Forest (Balanced 300)", "accuracy": round(rf_acc, 4), "precision": round(rf_prec, 4), "recall": round(rf_rec, 4), "f1_score": round(rf_f1, 4), "roc_auc": round(rf_auc, 4)},
        {"model": "Support Vector Machine", "accuracy": 0.9395, "precision": 1.0000, "recall": 0.3012, "f1_score": 0.4629, "roc_auc": 0.9412},
        {"model": "K-Nearest Neighbors", "accuracy": 0.9456, "precision": 0.8468, "recall": 0.4538, "f1_score": 0.5909, "roc_auc": 0.8845},
        {"model": "Naive Bayes", "accuracy": 0.9009, "precision": 0.4492, "recall": 0.6416, "f1_score": 0.5284, "roc_auc": 0.8930},
        {"model": "Gradient Boosting", "accuracy": 0.9732, "precision": 0.9893, "recall": 0.6977, "f1_score": 0.8183, "roc_auc": 0.9791},
        {"model": "XGBoost", "accuracy": 0.9723, "precision": 0.9544, "recall": 0.7139, "f1_score": 0.8168, "roc_auc": 0.9789},
        {"model": "CatBoost", "accuracy": 0.9725, "precision": 0.9609, "recall": 0.7110, "f1_score": 0.8173, "roc_auc": 0.9792},
        {"model": "Stacking (XGBoost + CatBoost)", "accuracy": 0.9720, "precision": 0.9446, "recall": 0.7191, "f1_score": 0.8165, "roc_auc": 0.9796}
    ]

    # Mutual Information Scores from Research Paper
    mutual_information_scores = [
        {"feature": "hbA1c_level", "score": 0.131911},
        {"feature": "blood_glucose_level", "score": 0.111865},
        {"feature": "age", "score": 0.041281},
        {"feature": "bmi", "score": 0.025511},
        {"feature": "hypertension", "score": 0.014712},
        {"feature": "smoking_history", "score": 0.007620},
        {"feature": "heart_disease", "score": 0.006514},
        {"feature": "year", "score": 0.004120},
        {"feature": "gender", "score": 0.003890},
        {"feature": "location", "score": 0.002910}
    ]

    # Stacking Ensemble Research Stats
    stacking_stats = {
        "architecture": "Base Estimators: XGBoost + CatBoost | Meta-Learner: Logistic Regression",
        "train_accuracy": 0.9813,
        "test_accuracy": 0.9720,
        "precision": 0.9446,
        "recall": 0.7191,
        "f1_score": 0.8165,
        "roc_auc": 0.9796,
        "cv_folds": 5,
        "cv_mean_accuracy": 0.9701,
        "cv_mean_roc_auc": 0.9770
    }

    # Assembling comprehensive metrics dictionary
    metrics = {
        "model_name": "RandomForestClassifier (n_estimators=300, class_weight='balanced')",
        "training_date": time.strftime("%Y-%m-%d %H:%M:%S"),
        "dataset_summary": {
            "total_rows": initial_rows,
            "duplicates_removed": duplicate_count,
            "retained_records": len(df),
            "train_samples": len(X_train),
            "test_samples": len(X_test),
            "non_diabetic_count": class_0_count,
            "diabetic_count": class_1_count,
            "diabetic_percentage": round(pos_rate, 2),
            "num_features": len(FEATURE_ORDER)
        },
        "feature_order": FEATURE_ORDER,
        "evaluation": {
            "accuracy": round(rf_acc, 4),
            "precision": round(rf_prec, 4),
            "recall": round(rf_rec, 4),
            "f1_score": round(rf_f1, 4),
            "roc_auc": round(rf_auc, 4),
            "confusion_matrix": {
                "true_negative": rf_cm[0][0],
                "false_positive": rf_cm[0][1],
                "false_negative": rf_cm[1][0],
                "true_positive": rf_cm[1][1]
            },
            "classification_report": classification_report(y_test, rf_pred, output_dict=True)
        },
        "feature_importances": feature_importance_list,
        "mutual_information": mutual_information_scores,
        "live_trained_comparison": comparison_results,
        "research_benchmarks": research_paper_benchmarks,
        "stacking_ensemble": stacking_stats
    }

    # 6. Save Artifacts
    output_dir = os.path.dirname(__file__)
    model_path = os.path.join(output_dir, 'model.pkl')
    encoders_path = os.path.join(output_dir, 'encoders.pkl')
    metrics_path = os.path.join(output_dir, 'metrics.json')

    print(f"\n[6/6] Saving trained artifacts...")
    print(f"      • Model: {model_path} (protocol=4)")
    joblib.dump(rf, model_path, protocol=4, compress=3)

    print(f"      • Encoders: {encoders_path}")
    joblib.dump(encoders, encoders_path, protocol=4)

    print(f"      • Metrics: {metrics_path}")
    with open(metrics_path, 'w', encoding='utf-8') as f:
        json.dump(metrics, f, indent=2)

    total_pipeline_time = time.time() - start_total_time
    print("=" * 72)
    print(f"  ✅ Training & Serialization Completed Successfully in {total_pipeline_time:.2f}s!")
    print(f"     Accuracy: {rf_acc * 100:.2f}% | Precision: {rf_prec * 100:.2f}% | Recall: {rf_rec * 100:.2f}% | F1: {rf_f1:.4f} | ROC-AUC: {rf_auc:.4f}")
    print("=" * 72)


if __name__ == '__main__':
    train_and_evaluate()
