import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch

out_dir = r"D:\Diabites Prediction\report_figures"
os.makedirs(out_dir, exist_ok=True)

# -------------------------------------------------------------------------
# Figure setup: High-Resolution Vertical Canvas (300 DPI)
# -------------------------------------------------------------------------
fig_w = 12.0
fig_h = 17.5
fig, ax = plt.subplots(figsize=(fig_w, fig_h), dpi=300)

ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.axis('off')

# Color Palette (Matching the reference image)
C_BG = "#FFFFFF"
C_STAGE_BORDER = "#B6D0E8"      # Light blue-gray border
C_STAGE_BG = "#FFFFFF"          # White container
C_BADGE = "#0D47A1"             # Deep Navy Blue badge
C_TITLE = "#0A2540"             # Deep Navy text
C_PILL_BG = "#F0F6FD"           # Soft ice-blue for cards
C_PILL_BORDER = "#BBD5EE"       # Border for cards
C_PILL_TEXT = "#1C3144"         # Card text
C_SUB_BG = "#F7FAFD"            # Sub-card background
C_SUB_BORDER = "#D3E3F2"        # Sub-card border
C_SUB_TEXT = "#4A5568"          # Secondary text
C_ARROW = "#1976D2"             # Downward arrow blue
C_BANNER_BG = "#F0F7FD"         # Bottom banner bg
C_BANNER_BORDER = "#1976D2"     # Bottom banner border
C_BANNER_TEXT = "#0D47A1"       # Bottom banner text

# Helper: Draw rounded box
def draw_rounded_box(ax, x, y, w, h, bg, border, lw=1.2, radius=1.0):
    box = FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0,rounding_size={radius}",
        facecolor=bg, edgecolor=border, linewidth=lw, zorder=2
    )
    ax.add_patch(box)
    return box

# Helper: Draw badge
def draw_badge(ax, x, y, num_str, title_str, radius=0.6):
    bw = 3.2
    bh = 2.4
    # Badge rectangle
    badge = FancyBboxPatch(
        (x, y), bw, bh,
        boxstyle=f"round,pad=0,rounding_size={radius}",
        facecolor=C_BADGE, edgecolor=C_BADGE, zorder=3
    )
    ax.add_patch(badge)
    ax.text(x + bw/2, y + bh/2, num_str, color="white", fontsize=11, fontweight="bold",
            ha="center", va="center", zorder=4)
    
    # Title
    ax.text(x + bw + 1.2, y + bh/2, title_str, color=C_TITLE, fontsize=12.5, fontweight="bold",
            ha="left", va="center", zorder=4)

# Helper: Draw sub-box / pill
def draw_pill(ax, x, y, w, h, text, subtext=None, radius=0.5):
    draw_rounded_box(ax, x, y, w, h, C_PILL_BG, C_PILL_BORDER, lw=1.0, radius=radius)
    if subtext:
        ax.text(x + w/2, y + h*0.62, text, color=C_PILL_TEXT, fontsize=9.5, fontweight="bold",
                ha="center", va="center", zorder=4)
        ax.text(x + w/2, y + h*0.28, subtext, color=C_SUB_TEXT, fontsize=8.0, fontweight="medium",
                ha="center", va="center", zorder=4)
    else:
        ax.text(x + w/2, y + h/2, text, color=C_PILL_TEXT, fontsize=9.5, fontweight="bold",
                ha="center", va="center", zorder=4)

# Helper: Draw arrow between stages
def draw_arrow(ax, x_center, y_start, y_end):
    ax.annotate(
        "", xy=(x_center, y_end), xytext=(x_center, y_start),
        arrowprops=dict(arrowstyle="-|>", color=C_ARROW, lw=1.5, mutation_scale=12),
        zorder=5
    )

# -------------------------------------------------------------------------
# Define Geometry for 8 Stages
# -------------------------------------------------------------------------
box_w = 90.0
box_x = 5.0

# Heights and Y-positions for each stage
# Top margin: 97 down to bottom banner at ~3
# Stage heights:
# Stage 1: 7.2
# Stage 2: 9.8
# Stage 3: 8.5
# Stage 4: 9.8
# Stage 5: 12.5
# Stage 6: 12.0
# Stage 7: 9.8
# Stage 8: 8.5
# Gap between stages: 1.8 (arrow in between)

# Let's compute y-positions systematically:
stages_def = [
    {"num": "1", "title": "Data Input", "h": 7.5},
    {"num": "2", "title": "Data Preprocessing", "h": 9.5},
    {"num": "3", "title": "Class Imbalance Handling", "h": 8.0},
    {"num": "4", "title": "Clinical Feature Engineering", "h": 9.5},
    {"num": "5", "title": "Model Development & Benchmarking", "h": 12.2},
    {"num": "6", "title": "Model Evaluation & Calibration", "h": 11.5},
    {"num": "7", "title": "Model Explainability & Prescription", "h": 9.5},
    {"num": "8", "title": "Final Clinical Output & Deployment", "h": 8.0},
]

total_h_stages = sum(s["h"] for s in stages_def)
# Total height = 75.7. Available = ~88. Gap = (88 - 75.7)/8 ≈ 1.54
gap = 1.45
start_y = 97.5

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
s1_y = y_positions[idx]
s1_h = stages_def[idx]["h"]
draw_rounded_box(ax, box_x, s1_y, box_w, s1_h, C_STAGE_BG, C_STAGE_BORDER)
draw_badge(ax, box_x + 1.5, s1_y + s1_h - 3.2, "1", "Data Input")

# Content inside Stage 1: Clean centered info card
draw_rounded_box(ax, box_x + 4.0, s1_y + 0.8, box_w - 8.0, 3.2, C_SUB_BG, C_SUB_BORDER, radius=0.6)
ax.text(box_x + box_w/2, s1_y + 2.7, "Dataset: Clinical & Demographic Diabetes Surveillance Cohort",
        color=C_TITLE, fontsize=10.0, fontweight="bold", ha="center", va="center", zorder=4)
ax.text(box_x + box_w/2, s1_y + 1.4, "100,000 Adult Patient Records   |   16 Clinical & Lifestyle Attributes   |   Binary Target: Diabetes (0 / 1)",
        color=C_SUB_TEXT, fontsize=8.6, fontweight="medium", ha="center", va="center", zorder=4)

draw_arrow(ax, 50.0, s1_y, s1_y - gap)

# =========================================================================
# STAGE 2: Data Preprocessing
# =========================================================================
idx = 1
s2_y = y_positions[idx]
s2_h = stages_def[idx]["h"]
draw_rounded_box(ax, box_x, s2_y, box_w, s2_h, C_STAGE_BG, C_STAGE_BORDER)
draw_badge(ax, box_x + 1.5, s2_y + s2_h - 3.2, "2", "Data Preprocessing")

# 4 Pills in Stage 2
p_w = (box_w - 5.0 - 3*1.5) / 4.0
p_h = 4.2
p_y = s2_y + 1.2
pills_2 = [
    ("Missing Value &", "Outlier Audit"),
    ("Categorical", "Encoding (Label/OHE)"),
    ("Robust Scaling &", "Standardization"),
    ("Stratified 80:20", "Train-Test Split")
]
for i, (t1, t2) in enumerate(pills_2):
    px = box_x + 2.5 + i * (p_w + 1.5)
    draw_rounded_box(ax, px, p_y, p_w, p_h, C_PILL_BG, C_PILL_BORDER, radius=0.5)
    ax.text(px + p_w/2, p_y + p_h*0.62, t1, color=C_PILL_TEXT, fontsize=9.2, fontweight="bold", ha="center", va="center", zorder=4)
    ax.text(px + p_w/2, p_y + p_h*0.30, t2, color=C_PILL_TEXT, fontsize=9.2, fontweight="bold", ha="center", va="center", zorder=4)

draw_arrow(ax, 50.0, s2_y, s2_y - gap)

# =========================================================================
# STAGE 3: Class Imbalance Handling
# =========================================================================
idx = 2
s3_y = y_positions[idx]
s3_h = stages_def[idx]["h"]
draw_rounded_box(ax, box_x, s3_y, box_w, s3_h, C_STAGE_BG, C_STAGE_BORDER)
draw_badge(ax, box_x + 1.5, s3_y + s3_h - 3.2, "3", "Class Imbalance Handling")

draw_rounded_box(ax, box_x + 4.0, s3_y + 0.8, box_w - 8.0, 3.6, C_SUB_BG, C_SUB_BORDER, radius=0.6)
ax.text(box_x + box_w/2, s3_y + 2.9, "Leak-Free Train-Only SMOTE Pipeline",
        color=C_TITLE, fontsize=10.2, fontweight="bold", ha="center", va="center", zorder=4)
ax.text(box_x + box_w/2, s3_y + 1.5, "Applied strictly to training folds (80,000 samples)   |   Synthetic minority sample generation   |   Zero test contamination",
        color=C_SUB_TEXT, fontsize=8.5, fontweight="medium", ha="center", va="center", zorder=4)

draw_arrow(ax, 50.0, s3_y, s3_y - gap)

# =========================================================================
# STAGE 4: Clinical Feature Engineering
# =========================================================================
idx = 3
s4_y = y_positions[idx]
s4_h = stages_def[idx]["h"]
draw_rounded_box(ax, box_x, s4_y, box_w, s4_h, C_STAGE_BG, C_STAGE_BORDER)
draw_badge(ax, box_x + 1.5, s4_y + s4_h - 3.2, "4", "Clinical Feature Engineering")

pills_4 = [
    ("Metabolic Risk", "Factor (BMI×HbA1c×Glu)"),
    ("Clinical Risk Score", "(Multimorbid Burden)"),
    ("Categorical Grouping", "(Age & BMI Groups)"),
    ("Statistical Selection", "(Chi-Square & RFE)")
]
for i, (t1, t2) in enumerate(pills_4):
    px = box_x + 2.5 + i * (p_w + 1.5)
    draw_rounded_box(ax, px, p_y - (s2_y - s4_y), p_w, p_h, C_PILL_BG, C_PILL_BORDER, radius=0.5)
    ax.text(px + p_w/2, s4_y + 1.2 + p_h*0.62, t1, color=C_PILL_TEXT, fontsize=9.0, fontweight="bold", ha="center", va="center", zorder=4)
    ax.text(px + p_w/2, s4_y + 1.2 + p_h*0.30, t2, color=C_PILL_TEXT, fontsize=8.2, fontweight="bold", ha="center", va="center", zorder=4)

draw_arrow(ax, 50.0, s4_y, s4_y - gap)

# =========================================================================
# STAGE 5: Model Development & Benchmarking
# =========================================================================
idx = 4
s5_y = y_positions[idx]
s5_h = stages_def[idx]["h"]
draw_rounded_box(ax, box_x, s5_y, box_w, s5_h, C_STAGE_BG, C_STAGE_BORDER)
draw_badge(ax, box_x + 1.5, s5_y + s5_h - 3.2, "5", "Model Development & Benchmarking")

# 6 Model Pills
m_w = (box_w - 5.0 - 5*1.2) / 6.0
m_h = 2.8
m_y = s5_y + 4.8
models_5 = ["Logistic\nRegression", "Decision\nTree", "Random\nForest", "Extra\nTrees", "XGBoost\nClassifier", "CatBoost\nClassifier"]
for i, name in enumerate(models_5):
    mx = box_x + 2.5 + i * (m_w + 1.2)
    draw_rounded_box(ax, mx, m_y, m_w, m_h, C_PILL_BG, C_PILL_BORDER, radius=0.4)
    lines = name.split('\n')
    ax.text(mx + m_w/2, m_y + m_h*0.64, lines[0], color=C_PILL_TEXT, fontsize=8.8, fontweight="bold", ha="center", va="center", zorder=4)
    ax.text(mx + m_w/2, m_y + m_h*0.28, lines[1], color=C_PILL_TEXT, fontsize=8.8, fontweight="bold", ha="center", va="center", zorder=4)

# Sub-card: Stacking
draw_rounded_box(ax, box_x + 2.5, s5_y + 0.9, box_w - 5.0, 3.2, C_SUB_BG, C_SUB_BORDER, radius=0.5)
ax.text(box_x + box_w/2, s5_y + 2.8, "Two-Level Stacking Meta-Ensemble (RF + ET + XGBoost + CatBoost with L2 Meta-Learner)",
        color=C_TITLE, fontsize=9.8, fontweight="bold", ha="center", va="center", zorder=4)
ax.text(box_x + box_w/2, s5_y + 1.5, "5-Fold Stratified Cross-Validation Pipeline   |   GridSearchCV Hyperparameter Optimization",
        color=C_SUB_TEXT, fontsize=8.5, fontweight="medium", ha="center", va="center", zorder=4)

draw_arrow(ax, 50.0, s5_y, s5_y - gap)

# =========================================================================
# STAGE 6: Model Evaluation & Calibration
# =========================================================================
idx = 5
s6_y = y_positions[idx]
s6_h = stages_def[idx]["h"]
draw_rounded_box(ax, box_x, s6_y, box_w, s6_h, C_STAGE_BG, C_STAGE_BORDER)
draw_badge(ax, box_x + 1.5, s6_y + s6_h - 3.2, "6", "Model Evaluation & Calibration")

# 5 Metric Pills
met_w = (box_w - 5.0 - 4*1.4) / 5.0
met_h = 3.0
met_y = s6_y + 4.4
metrics_6 = [
    ("Accuracy", "(97.52%)"),
    ("Precision", "(98.93%)"),
    ("Recall", "(71.39%)"),
    ("F1-Score", "(81.83%)"),
    ("ROC-AUC", "(0.988)")
]
for i, (m_label, m_val) in enumerate(metrics_6):
    mx = box_x + 2.5 + i * (met_w + 1.4)
    draw_rounded_box(ax, mx, met_y, met_w, met_h, C_PILL_BG, C_PILL_BORDER, radius=0.4)
    ax.text(mx + met_w/2, met_y + met_h*0.65, m_label, color=C_PILL_TEXT, fontsize=9.2, fontweight="bold", ha="center", va="center", zorder=4)
    ax.text(mx + met_w/2, met_y + met_h*0.28, m_val, color=C_BADGE, fontsize=8.8, fontweight="bold", ha="center", va="center", zorder=4)

# Sub-card: Calibration
draw_rounded_box(ax, box_x + 2.5, s6_y + 0.8, box_w - 5.0, 2.9, C_SUB_BG, C_SUB_BORDER, radius=0.5)
ax.text(box_x + box_w/2, s6_y + 2.5, "Patient-Safety Asymmetric Decision Threshold Calibration & Confusion Matrix Analysis",
        color=C_TITLE, fontsize=9.5, fontweight="bold", ha="center", va="center", zorder=4)
ax.text(box_x + box_w/2, s6_y + 1.3, "Minimizing Clinically Harmful False Negatives   |   Evaluated on 19,998 Stratified Holdout Records",
        color=C_SUB_TEXT, fontsize=8.5, fontweight="medium", ha="center", va="center", zorder=4)

draw_arrow(ax, 50.0, s6_y, s6_y - gap)

# =========================================================================
# STAGE 7: Model Explainability & Prescription
# =========================================================================
idx = 6
s7_y = y_positions[idx]
s7_h = stages_def[idx]["h"]
draw_rounded_box(ax, box_x, s7_y, box_w, s7_h, C_STAGE_BG, C_STAGE_BORDER)
draw_badge(ax, box_x + 1.5, s7_y + s7_h - 3.2, "7", "Model Explainability & Prescription")

pills_7 = [
    ("Tree-SHAP", "Summary Dot Plot"),
    ("Global Feature", "Bar Ranking"),
    ("Local Waterfall", "Attribution"),
    ("SHAP Dependence &", "Interaction Plot")
]
for i, (t1, t2) in enumerate(pills_7):
    px = box_x + 2.5 + i * (p_w + 1.5)
    py = s7_y + 1.2
    draw_rounded_box(ax, px, py, p_w, p_h, C_PILL_BG, C_PILL_BORDER, radius=0.5)
    ax.text(px + p_w/2, py + p_h*0.62, t1, color=C_PILL_TEXT, fontsize=9.2, fontweight="bold", ha="center", va="center", zorder=4)
    ax.text(px + p_w/2, py + p_h*0.30, t2, color=C_PILL_TEXT, fontsize=9.2, fontweight="bold", ha="center", va="center", zorder=4)

draw_arrow(ax, 50.0, s7_y, s7_y - gap)

# =========================================================================
# STAGE 8: Final Clinical Output & Deployment
# =========================================================================
idx = 7
s8_y = y_positions[idx]
s8_h = stages_def[idx]["h"]
draw_rounded_box(ax, box_x, s8_y, box_w, s8_h, C_STAGE_BG, C_STAGE_BORDER)
draw_badge(ax, box_x + 1.5, s8_y + s8_h - 3.2, "8", "Final Clinical Output & Deployment")

draw_rounded_box(ax, box_x + 4.0, s8_y + 0.8, box_w - 8.0, 3.6, C_SUB_BG, C_SUB_BORDER, radius=0.6)
ax.text(box_x + box_w/2, s8_y + 2.9, "Explainable High-Sensitivity Diabetes Clinical Decision Support (CDSS)",
        color=C_TITLE, fontsize=10.2, fontweight="bold", ha="center", va="center", zorder=4)
ax.text(box_x + box_w/2, s8_y + 1.5, "Interactive Web Application   |   Real-Time Risk Categorization   |   Actionable Preventive Guidance & Tips",
        color=C_SUB_TEXT, fontsize=8.6, fontweight="medium", ha="center", va="center", zorder=4)

# =========================================================================
# BOTTOM BANNER: Framework Summary
# =========================================================================
banner_h = 3.2
banner_y = s8_y - gap - banner_h
draw_rounded_box(ax, box_x, banner_y, box_w, banner_h, C_BANNER_BG, C_BANNER_BORDER, lw=1.5, radius=0.8)
ax.text(box_x + box_w/2, banner_y + banner_h/2, "Explainable and Clinically Interpretable Diabetes Risk Prediction Framework",
        color=C_BANNER_TEXT, fontsize=12.5, fontweight="bold", ha="center", va="center", zorder=4)

plt.tight_layout()
out_png = os.path.join(out_dir, "Proposed_Methodology_System_Design.png")
fig.savefig(out_png, dpi=300, bbox_inches='tight', pad_inches=0.15)
plt.close(fig)
print(f"Generated: {out_png}")
