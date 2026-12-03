import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch

out_dir = r"D:\Diabites Prediction\report_figures"
os.makedirs(out_dir, exist_ok=True)

# -------------------------------------------------------------------------
# High-Resolution Setup (300 DPI, Professional A4 Academic Ratio)
# -------------------------------------------------------------------------
fig_w = 11.5
fig_h = 17.0
fig, ax = plt.subplots(figsize=(fig_w, fig_h), dpi=300)

ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.axis('off')

# Font Setup
plt.rcParams['font.family'] = 'Segoe UI'

# Exact Palette from Reference Image
C_STAGE_BORDER = "#B0CBEA"      # Crisp light blue-grey border
C_STAGE_BG = "#FFFFFF"          # Pure white container
C_BADGE = "#0D47A1"             # Deep Navy Blue badge (#0D47A1 / #1565C0)
C_TITLE = "#0A2540"             # Deep Navy text (#0A2540)
C_PILL_BG = "#F0F6FD"           # Soft ice-blue for cards (#F0F6FD)
C_PILL_BORDER = "#B4D0EC"       # Subtle border for cards
C_PILL_TEXT = "#102A43"         # Deep Slate text
C_SUB_BG = "#F8FAFD"            # Sub-card background
C_SUB_BORDER = "#CFE0F2"        # Sub-card border
C_SUB_TEXT = "#486581"          # Secondary description text
C_ARROW = "#1976D2"             # Downward arrow blue
C_BANNER_BG = "#F0F6FD"         # Bottom banner bg
C_BANNER_BORDER = "#1976D2"     # Bottom banner border
C_BANNER_TEXT = "#0D47A1"       # Bottom banner text

# Helper: Rounded box
def draw_rounded_box(ax, x, y, w, h, bg, border, lw=1.2, radius=1.0):
    box = FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0,rounding_size={radius}",
        facecolor=bg, edgecolor=border, linewidth=lw, zorder=2
    )
    ax.add_patch(box)
    return box

# Helper: Header with Badge & Title
def draw_header(ax, x, y, num_str, title_str):
    bw = 3.2
    bh = 2.4
    # Badge
    badge = FancyBboxPatch(
        (x, y), bw, bh,
        boxstyle="round,pad=0,rounding_size=0.5",
        facecolor=C_BADGE, edgecolor=C_BADGE, zorder=3
    )
    ax.add_patch(badge)
    ax.text(x + bw/2, y + bh/2, num_str, color="white", fontsize=11, fontweight="bold",
            ha="center", va="center", zorder=4, family="Segoe UI")
    
    # Title
    ax.text(x + bw + 1.2, y + bh/2, title_str, color=C_TITLE, fontsize=12.5, fontweight="bold",
            ha="left", va="center", zorder=4, family="Segoe UI")

# Helper: Downward Arrow
def draw_arrow(ax, x_center, y_start, y_end):
    ax.annotate(
        "", xy=(x_center, y_end), xytext=(x_center, y_start),
        arrowprops=dict(arrowstyle="-|>", color=C_ARROW, lw=1.8, mutation_scale=14),
        zorder=5
    )

# Geometry
box_w = 90.0
box_x = 5.0

stages_def = [
    {"num": "1", "title": "Data Input", "h": 7.4},
    {"num": "2", "title": "Data Preprocessing", "h": 9.4},
    {"num": "3", "title": "Class Imbalance Handling", "h": 7.8},
    {"num": "4", "title": "Clinical Feature Engineering", "h": 9.4},
    {"num": "5", "title": "Model Development & Benchmarking", "h": 12.0},
    {"num": "6", "title": "Model Evaluation & Calibration", "h": 11.2},
    {"num": "7", "title": "Model Explainability & Prescription", "h": 9.4},
    {"num": "8", "title": "Final Clinical Output", "h": 7.8},
]

gap = 1.45
start_y = 97.8

y_positions = []
curr_y = start_y
for s in stages_def:
    curr_y -= s["h"]
    y_positions.append(curr_y)
    curr_y -= gap

# =========================================================================
# STAGE 1: Data Input
# =========================================================================
idx = 0
y = y_positions[idx]
h = stages_def[idx]["h"]
draw_rounded_box(ax, box_x, y, box_w, h, C_STAGE_BG, C_STAGE_BORDER, lw=1.3, radius=0.8)
draw_header(ax, box_x + 1.6, y + h - 3.1, "1", "Data Input")

draw_rounded_box(ax, box_x + 3.0, y + 0.8, box_w - 6.0, 3.1, C_SUB_BG, C_SUB_BORDER, lw=1.0, radius=0.6)
ax.text(box_x + box_w/2, y + 2.7, "Dataset: Clinical & Demographic Diabetes Surveillance Cohort",
        color=C_TITLE, fontsize=9.8, fontweight="bold", ha="center", va="center", zorder=4, family="Segoe UI")
ax.text(box_x + box_w/2, y + 1.4, "100,000 Adult Patient Records   |   16 Clinical & Lifestyle Attributes   |   Binary Target: Diabetes (0 / 1)",
        color=C_SUB_TEXT, fontsize=8.4, fontweight="normal", ha="center", va="center", zorder=4, family="Segoe UI")

draw_arrow(ax, 50.0, y, y - gap)

# =========================================================================
# STAGE 2: Data Preprocessing
# =========================================================================
idx = 1
y = y_positions[idx]
h = stages_def[idx]["h"]
draw_rounded_box(ax, box_x, y, box_w, h, C_STAGE_BG, C_STAGE_BORDER, lw=1.3, radius=0.8)
draw_header(ax, box_x + 1.6, y + h - 3.1, "2", "Data Preprocessing")

p_w = (box_w - 5.0 - 3*1.5) / 4.0
p_h = 4.2
p_y = y + 1.2
pills_2 = [
    ("Missing Value &", "Outlier Audit"),
    ("Categorical", "Encoding (Label/OHE)"),
    ("Z-Score Robust", "Standardization"),
    ("Stratified 80:20", "Train-Test Split")
]
for i, (t1, t2) in enumerate(pills_2):
    px = box_x + 2.5 + i * (p_w + 1.5)
    draw_rounded_box(ax, px, p_y, p_w, p_h, C_PILL_BG, C_PILL_BORDER, lw=1.0, radius=0.5)
    ax.text(px + p_w/2, p_y + p_h*0.62, t1, color=C_PILL_TEXT, fontsize=9.0, fontweight="bold", ha="center", va="center", zorder=4, family="Segoe UI")
    ax.text(px + p_w/2, p_y + p_h*0.30, t2, color=C_PILL_TEXT, fontsize=9.0, fontweight="bold", ha="center", va="center", zorder=4, family="Segoe UI")

draw_arrow(ax, 50.0, y, y - gap)

# =========================================================================
# STAGE 3: Class Imbalance Handling
# =========================================================================
idx = 2
y = y_positions[idx]
h = stages_def[idx]["h"]
draw_rounded_box(ax, box_x, y, box_w, h, C_STAGE_BG, C_STAGE_BORDER, lw=1.3, radius=0.8)
draw_header(ax, box_x + 1.6, y + h - 3.1, "3", "Class Imbalance Handling")

draw_rounded_box(ax, box_x + 3.0, y + 0.8, box_w - 6.0, 3.4, C_SUB_BG, C_SUB_BORDER, lw=1.0, radius=0.6)
ax.text(box_x + box_w/2, y + 2.8, "Leak-Free Train-Only SMOTE Pipeline",
        color=C_TITLE, fontsize=10.0, fontweight="bold", ha="center", va="center", zorder=4, family="Segoe UI")
ax.text(box_x + box_w/2, y + 1.5, "Applied strictly to training folds (80,000 samples)   |   Synthetic minority sample generation   |   Zero test contamination",
        color=C_SUB_TEXT, fontsize=8.4, fontweight="normal", ha="center", va="center", zorder=4, family="Segoe UI")

draw_arrow(ax, 50.0, y, y - gap)

# =========================================================================
# STAGE 4: Clinical Feature Engineering
# =========================================================================
idx = 3
y = y_positions[idx]
h = stages_def[idx]["h"]
draw_rounded_box(ax, box_x, y, box_w, h, C_STAGE_BG, C_STAGE_BORDER, lw=1.3, radius=0.8)
draw_header(ax, box_x + 1.6, y + h - 3.1, "4", "Clinical Feature Engineering")

pills_4 = [
    ("Metabolic Risk Index", "(BMI × HbA1c × Glucose)"),
    ("Clinical Health Score", "(Hypertension + Heart)"),
    ("Age-BMI Synergistic", "Interaction Grouping"),
    ("Statistical Selection", "(Chi-Square & RFE)")
]
for i, (t1, t2) in enumerate(pills_4):
    px = box_x + 2.5 + i * (p_w + 1.5)
    draw_rounded_box(ax, px, y + 1.2, p_w, p_h, C_PILL_BG, C_PILL_BORDER, lw=1.0, radius=0.5)
    ax.text(px + p_w/2, y + 1.2 + p_h*0.62, t1, color=C_PILL_TEXT, fontsize=8.8, fontweight="bold", ha="center", va="center", zorder=4, family="Segoe UI")
    ax.text(px + p_w/2, y + 1.2 + p_h*0.30, t2, color=C_PILL_TEXT, fontsize=8.0, fontweight="bold", ha="center", va="center", zorder=4, family="Segoe UI")

draw_arrow(ax, 50.0, y, y - gap)

# =========================================================================
# STAGE 5: Model Development & Benchmarking
# =========================================================================
idx = 4
y = y_positions[idx]
h = stages_def[idx]["h"]
draw_rounded_box(ax, box_x, y, box_w, h, C_STAGE_BG, C_STAGE_BORDER, lw=1.3, radius=0.8)
draw_header(ax, box_x + 1.6, y + h - 3.1, "5", "Model Development & Benchmarking")

m_w = (box_w - 5.0 - 5*1.2) / 6.0
m_h = 2.8
m_y = y + 4.7
models_5 = [
    ("Logistic", "Regression"),
    ("Decision", "Tree"),
    ("Random", "Forest"),
    ("Extra", "Trees"),
    ("XGBoost", "Classifier"),
    ("Stacking", "Meta-Ensemble")
]
for i, (t1, t2) in enumerate(models_5):
    mx = box_x + 2.5 + i * (m_w + 1.2)
    draw_rounded_box(ax, mx, m_y, m_w, m_h, C_PILL_BG, C_PILL_BORDER, lw=1.0, radius=0.4)
    ax.text(mx + m_w/2, m_y + m_h*0.64, t1, color=C_PILL_TEXT, fontsize=8.8, fontweight="bold", ha="center", va="center", zorder=4, family="Segoe UI")
    ax.text(mx + m_w/2, m_y + m_h*0.28, t2, color=C_PILL_TEXT, fontsize=8.8, fontweight="bold", ha="center", va="center", zorder=4, family="Segoe UI")

# Sub-card: Stacking description
draw_rounded_box(ax, box_x + 2.5, y + 0.8, box_w - 5.0, 3.2, C_SUB_BG, C_SUB_BORDER, lw=1.0, radius=0.5)
ax.text(box_x + box_w/2, y + 2.7, "Two-Level Stacking Meta-Ensemble (RF + ET + Boosters with L2 Meta-Learner)",
        color=C_TITLE, fontsize=9.6, fontweight="bold", ha="center", va="center", zorder=4, family="Segoe UI")
ax.text(box_x + box_w/2, y + 1.4, "5-Fold Stratified Cross-Validation Pipeline   |   GridSearchCV Hyperparameter Optimization",
        color=C_SUB_TEXT, fontsize=8.4, fontweight="normal", ha="center", va="center", zorder=4, family="Segoe UI")

draw_arrow(ax, 50.0, y, y - gap)

# =========================================================================
# STAGE 6: Model Evaluation & Calibration
# =========================================================================
idx = 5
y = y_positions[idx]
h = stages_def[idx]["h"]
draw_rounded_box(ax, box_x, y, box_w, h, C_STAGE_BG, C_STAGE_BORDER, lw=1.3, radius=0.8)
draw_header(ax, box_x + 1.6, y + h - 3.1, "6", "Model Evaluation & Calibration")

met_w = (box_w - 5.0 - 4*1.4) / 5.0
met_h = 3.0
met_y = y + 4.3
metrics_6 = [
    ("Accuracy", "(97.52%)"),
    ("ROC-AUC", "(0.9880)"),
    ("F1-Score", "(0.8183)"),
    ("Precision", "(98.93%)"),
    ("Recall", "(71.39%)")
]
for i, (m_label, m_val) in enumerate(metrics_6):
    mx = box_x + 2.5 + i * (met_w + 1.4)
    draw_rounded_box(ax, mx, met_y, met_w, met_h, C_PILL_BG, C_PILL_BORDER, lw=1.0, radius=0.4)
    ax.text(mx + met_w/2, met_y + met_h*0.65, m_label, color=C_PILL_TEXT, fontsize=9.2, fontweight="bold", ha="center", va="center", zorder=4, family="Segoe UI")
    ax.text(mx + met_w/2, met_y + met_h*0.28, m_val, color=C_BADGE, fontsize=8.8, fontweight="bold", ha="center", va="center", zorder=4, family="Segoe UI")

# Sub-card: Patient-safety calibration
draw_rounded_box(ax, box_x + 2.5, y + 0.8, box_w - 5.0, 2.9, C_SUB_BG, C_SUB_BORDER, lw=1.0, radius=0.5)
ax.text(box_x + box_w/2, y + 2.5, "Patient-Safety Asymmetric Decision Threshold Calibration & Confusion Matrix Analysis",
        color=C_TITLE, fontsize=9.4, fontweight="bold", ha="center", va="center", zorder=4, family="Segoe UI")
ax.text(box_x + box_w/2, y + 1.3, "Minimizing Clinically Harmful False Negatives   |   Evaluated on 19,998 Stratified Holdout Test Records",
        color=C_SUB_TEXT, fontsize=8.3, fontweight="normal", ha="center", va="center", zorder=4, family="Segoe UI")

draw_arrow(ax, 50.0, y, y - gap)

# =========================================================================
# STAGE 7: Model Explainability & Prescription
# =========================================================================
idx = 6
y = y_positions[idx]
h = stages_def[idx]["h"]
draw_rounded_box(ax, box_x, y, box_w, h, C_STAGE_BG, C_STAGE_BORDER, lw=1.3, radius=0.8)
draw_header(ax, box_x + 1.6, y + h - 3.1, "7", "Model Explainability & Prescription")

pills_7 = [
    ("Tree-SHAP", "Summary Dot Plot"),
    ("Global Feature", "Bar Ranking"),
    ("Local Waterfall", "Attribution"),
    ("SHAP Dependence &", "Interaction Plot")
]
for i, (t1, t2) in enumerate(pills_7):
    px = box_x + 2.5 + i * (p_w + 1.5)
    py = y + 1.2
    draw_rounded_box(ax, px, py, p_w, p_h, C_PILL_BG, C_PILL_BORDER, lw=1.0, radius=0.5)
    ax.text(px + p_w/2, py + p_h*0.62, t1, color=C_PILL_TEXT, fontsize=9.0, fontweight="bold", ha="center", va="center", zorder=4, family="Segoe UI")
    ax.text(px + p_w/2, py + p_h*0.30, t2, color=C_PILL_TEXT, fontsize=9.0, fontweight="bold", ha="center", va="center", zorder=4, family="Segoe UI")

draw_arrow(ax, 50.0, y, y - gap)

# =========================================================================
# STAGE 8: Final Clinical Output
# =========================================================================
idx = 7
y = y_positions[idx]
h = stages_def[idx]["h"]
draw_rounded_box(ax, box_x, y, box_w, h, C_STAGE_BG, C_STAGE_BORDER, lw=1.3, radius=0.8)
draw_header(ax, box_x + 1.6, y + h - 3.1, "8", "Final Clinical Output")

draw_rounded_box(ax, box_x + 3.0, y + 0.8, box_w - 6.0, 3.4, C_SUB_BG, C_SUB_BORDER, lw=1.0, radius=0.6)
ax.text(box_x + box_w/2, y + 2.8, "Explainable High-Sensitivity Diabetes Clinical Decision Support (CDSS)",
        color=C_TITLE, fontsize=10.0, fontweight="bold", ha="center", va="center", zorder=4, family="Segoe UI")
ax.text(box_x + box_w/2, y + 1.5, "Interactive Web Application   |   Real-Time Risk Categorization   |   Actionable Preventive Guidance & Tips",
        color=C_SUB_TEXT, fontsize=8.4, fontweight="normal", ha="center", va="center", zorder=4, family="Segoe UI")

# =========================================================================
# BOTTOM BANNER: Framework Summary
# =========================================================================
banner_h = 3.2
banner_y = y - gap - banner_h
draw_rounded_box(ax, box_x, banner_y, box_w, banner_h, C_BANNER_BG, C_BANNER_BORDER, lw=1.5, radius=0.8)
ax.text(box_x + box_w/2, banner_y + banner_h/2, "Explainable and Clinically Interpretable Diabetes Risk Prediction Framework",
        color=C_BANNER_TEXT, fontsize=12.2, fontweight="bold", ha="center", va="center", zorder=4, family="Segoe UI")

plt.tight_layout()
out_png = os.path.join(out_dir, "Proposed_Methodology_System_Design.png")
fig.savefig(out_png, dpi=300, bbox_inches='tight', pad_inches=0.15)
plt.close(fig)
print(f"SUCCESS! Created: {out_png}")
