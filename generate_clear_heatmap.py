import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

out_dir = r"D:\Diabites Prediction\report_figures"
os.makedirs(out_dir, exist_ok=True)

# 1. Load dataset & calculate exact correlation matrix
df = pd.read_csv(r"D:\Diabites Prediction\diabetes_dataset.csv")
df.drop_duplicates(inplace=True)

# Numeric columns as in Cell 20
corr = df.select_dtypes(include=['number']).corr()

# Style configuration
plt.rcParams['font.sans-serif'] = 'DejaVu Sans'
plt.rcParams['axes.edgecolor'] = '#cccccc'
plt.rcParams['axes.linewidth'] = 0.8

# -------------------------------------------------------------------------
# Version 1: Ultra-Crisp Academic Heatmap with 45° Angled Labels (RECOMMENDED)
# -------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(15, 11), dpi=300)

# Create heatmap
sns.heatmap(
    corr,
    annot=True,
    fmt=".2f",
    cmap="coolwarm",
    vmin=-0.3,
    vmax=1.0,
    linewidths=1.2,
    linecolor="white",
    cbar_kws={
        "label": "Pearson Correlation Coefficient (r)",
        "shrink": 0.82,
        "aspect": 25,
        "pad": 0.03
    },
    annot_kws={
        "size": 11,
        "weight": "bold",
        "family": "DejaVu Sans"
    },
    ax=ax
)

# Title
ax.set_title("Correlation Heatmap of Clinical and Demographic Features", fontsize=18, fontweight='bold', pad=20)

# Ticks styling
ax.set_xticklabels(ax.get_xticklabels(), rotation=45, ha='right', rotation_mode='anchor', fontsize=12, fontweight='medium')
ax.set_yticklabels(ax.get_yticklabels(), rotation=0, fontsize=12, fontweight='medium')

# Adjust colorbar label
cbar = ax.collections[0].colorbar
cbar.ax.tick_params(labelsize=11)
cbar.set_label("Pearson Correlation Coefficient (r)", fontsize=13, fontweight='bold', labelpad=12)

plt.tight_layout()
path_v1 = os.path.join(out_dir, "Correlation_Heatmap_Clear_Academic.png")
fig.savefig(path_v1, dpi=300, bbox_inches='tight')
plt.close(fig)
print(f"Saved: {path_v1}")

# -------------------------------------------------------------------------
# Version 2: Exact Original Orientation (Vertical 90° Ticks) but High-Resolution
# -------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(14, 11), dpi=300)

sns.heatmap(
    corr,
    annot=True,
    fmt=".2f",
    cmap="coolwarm",
    vmin=-0.3,
    vmax=1.0,
    linewidths=1.0,
    linecolor="white",
    cbar_kws={
        "shrink": 0.85,
        "aspect": 25,
        "pad": 0.03
    },
    annot_kws={
        "size": 10.5,
        "weight": "bold",
        "family": "DejaVu Sans"
    },
    ax=ax
)

ax.set_title("Correlation Heatmap", fontsize=18, fontweight='bold', pad=18)
ax.set_xticklabels(ax.get_xticklabels(), rotation=90, ha='center', fontsize=11, fontweight='medium')
ax.set_yticklabels(ax.get_yticklabels(), rotation=0, fontsize=11, fontweight='medium')

cbar = ax.collections[0].colorbar
cbar.ax.tick_params(labelsize=11)

plt.tight_layout()
path_v2 = os.path.join(out_dir, "Correlation_Heatmap_Original_Style_Clear.png")
fig.savefig(path_v2, dpi=300, bbox_inches='tight')
plt.close(fig)
print(f"Saved: {path_v2}")

print("ALL HEATMAPS GENERATED SUCCESSFULLY!")
