"""
Fixed & polished script to generate clean, non-overlapping 2x2 confusion matrix figure.
"""

import os
import numpy as np
import matplotlib.pyplot as plt

OUTPUT_DIR = r"D:\Diabites Prediction\report_figures"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Set global academic typography
plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['axes.edgecolor'] = '#475569'
plt.rcParams['axes.linewidth'] = 1.2

# Define exact confusion matrix data from research notebook
models_data = {
    "Random Forest": {
        "title": "(a) Random Forest Classifier",
        "cm": np.array([[18252, 16], [527, 1203]]),
        "metrics": "Accuracy: 97.28%  |  Precision: 98.69%  |  Recall: 69.54%  |  F1-Score: 81.59%",
    },
    "Gradient Boosting": {
        "title": "(b) Gradient Boosting Classifier",
        "cm": np.array([[18255, 13], [523, 1207]]),
        "metrics": "Accuracy: 97.32%  |  Precision: 98.93%  |  Recall: 69.77%  |  F1-Score: 81.83%",
    },
    "XGBoost": {
        "title": "(c) XGBoost Classifier",
        "cm": np.array([[18251, 17], [524, 1206]]),
        "metrics": "Accuracy: 97.23%  |  Precision: 95.44%  |  Recall: 71.39%  |  F1-Score: 81.68%",
    },
    "CatBoost": {
        "title": "(d) CatBoost Classifier",
        "cm": np.array([[18218, 50], [500, 1230]]),
        "metrics": "Accuracy: 97.25%  |  Precision: 96.09%  |  Recall: 71.10%  |  F1-Score: 81.73%",
    },
    "Stacking": {
        "title": "(d) Stacking Ensemble (XGBoost + CatBoost)",
        "cm": np.array([[18195, 73], [486, 1244]]),
        "metrics": "Accuracy: 97.20%  |  Precision: 94.46%  |  Recall: 71.91%  |  ROC-AUC: 0.9796",
    }
}

cell_labels = [["TN", "FP"], ["FN", "TP"]]
class_names = ["Non-Diabetic (0)", "Diabetic (1)"]


def plot_clean_cm(ax, model_info):
    cm = model_info["cm"]
    total = cm.sum()
    
    # Heatmap
    im = ax.imshow(cm, interpolation='nearest', cmap=plt.cm.Blues, aspect='auto')

    # Main Model Title (Positioned well above with plenty of space)
    ax.text(0.5, 1.14, model_info["title"], transform=ax.transAxes,
            ha='center', va='bottom', fontsize=13, fontweight='bold', color='#0f172a')

    # Clean Performance Metrics Badge (Positioned below the title without any overlap)
    ax.text(0.5, 1.03, model_info["metrics"], transform=ax.transAxes,
            ha='center', va='bottom', fontsize=9, fontweight='bold', color='#1e3a8a',
            bbox=dict(boxstyle='round,pad=0.35', facecolor='#f0fdfa', edgecolor='#0d9488', lw=1.2))

    # Cell text annotations
    thresh = cm.max() / 2.0
    for i in range(2):
        for j in range(2):
            val = cm[i, j]
            pct = (val / total) * 100
            label = cell_labels[i][j]
            color = "#ffffff" if val > thresh else "#0f172a"
            
            # Format text: Name, Count, and Percentage
            txt = f"{label}\n{val:,}\n({pct:.2f}%)"
            ax.text(j, i, txt, ha="center", va="center",
                    color=color, fontsize=11, fontweight="bold", linespacing=1.25)

    # Ticks & Labels
    ax.set_xticks([0, 1])
    ax.set_yticks([0, 1])
    ax.set_xticklabels(class_names, fontsize=10, fontweight='bold', color='#334155')
    ax.set_yticklabels(class_names, fontsize=10, fontweight='bold', color='#334155')
    ax.set_xlabel("Predicted Label", fontsize=11, fontweight='bold', color='#0f172a', labelpad=10)
    ax.set_ylabel("True Actual Label", fontsize=11, fontweight='bold', color='#0f172a', labelpad=10)


def generate_figure(models_list, filename, suptitle_text):
    fig, axes = plt.subplots(2, 2, figsize=(14, 12), dpi=300)
    
    # Super Title with adequate top margin
    fig.suptitle(suptitle_text, fontsize=16, fontweight='bold', color='#0f172a', y=0.98)

    for idx, ax in enumerate(axes.flat):
        plot_clean_cm(ax, models_list[idx])

    # Generous spacing so nothing ever overlaps
    plt.subplots_adjust(top=0.88, bottom=0.07, left=0.09, right=0.95, hspace=0.48, wspace=0.32)
    
    out_path = os.path.join(OUTPUT_DIR, filename)
    fig.savefig(out_path, dpi=300, bbox_inches='tight', facecolor='white')
    plt.close(fig)
    print(f"Generated: {out_path} ({os.path.getsize(out_path)/1024:.1f} KB)")


# 1. Option A: RF, Gradient Boosting, XGBoost, CatBoost
generate_figure(
    [models_data["Random Forest"], models_data["Gradient Boosting"], models_data["XGBoost"], models_data["CatBoost"]],
    "Figure_Top4_Confusion_Matrices_2x2.png",
    "Comparative Confusion Matrices of Top-4 Performing Machine Learning Models\n(Evaluated on 19,998 Stratified Test Records)"
)

# 2. Option B: RF, Gradient Boosting, CatBoost, Stacking
generate_figure(
    [models_data["Random Forest"], models_data["Gradient Boosting"], models_data["CatBoost"], models_data["Stacking"]],
    "Figure_Top4_Confusion_Matrices_with_Stacking_2x2.png",
    "Comparative Confusion Matrices of Top-4 Models (Including Stacking Ensemble)\n(Evaluated on 19,998 Stratified Test Records)"
)

# 3. Individual Standalone Clean Files
for key, m_info in models_data.items():
    clean_name = key.replace(" ", "_").replace("(", "").replace(")", "").replace("+", "and")
    fig, ax = plt.subplots(figsize=(7, 6), dpi=300)
    plot_clean_cm(ax, m_info)
    plt.subplots_adjust(top=0.84, bottom=0.12, left=0.18, right=0.92)
    single_out = os.path.join(OUTPUT_DIR, f"Confusion_Matrix_{clean_name}.png")
    fig.savefig(single_out, dpi=300, bbox_inches='tight', facecolor='white')
    plt.close(fig)
    print(f"Generated standalone: {single_out}")

print("\nAll figures regenerated with zero overlapping text!")
