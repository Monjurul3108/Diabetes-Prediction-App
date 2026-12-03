import os
import pandas as pd
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt

out_dir = r"D:\Diabites Prediction\report_figures"
os.makedirs(out_dir, exist_ok=True)

# 1. Load dataset & calculate correlation matrix
df = pd.read_csv(r"D:\Diabites Prediction\diabetes_dataset.csv")
df.drop_duplicates(inplace=True)

corr = df.select_dtypes(include=['number']).corr()
labels = corr.columns.tolist()
n = len(labels)
matrix = corr.values

print(f"Features ({n}): {labels}")

# Helper to plot crystal clear heatmap
def create_heatmap(labels, matrix, x_rotation=45, title="Correlation Heatmap", filename="Correlation_Heatmap_Clear.png"):
    fig, ax = plt.subplots(figsize=(15, 12), dpi=300)
    
    cmap = mpl.colormaps['coolwarm']
    vmin = -0.3
    vmax = 1.0
    
    im = ax.imshow(matrix, cmap=cmap, vmin=vmin, vmax=vmax, aspect='auto')
    
    # Grid lines between cells
    ax.set_xticks(np.arange(n) - 0.5, minor=True)
    ax.set_yticks(np.arange(n) - 0.5, minor=True)
    ax.grid(which="minor", color="white", linestyle='-', linewidth=1.5)
    ax.tick_params(which="minor", bottom=False, left=False)
    
    # Major ticks
    ax.set_xticks(np.arange(n))
    ax.set_yticks(np.arange(n))
    
    if x_rotation == 45:
        ax.set_xticklabels(labels, rotation=45, ha='right', rotation_mode='anchor', fontsize=12, fontweight='bold')
    else:
        ax.set_xticklabels(labels, rotation=90, ha='center', fontsize=11, fontweight='bold')
        
    ax.set_yticklabels(labels, rotation=0, fontsize=12, fontweight='bold')
    
    # Text annotations in each cell with dynamic contrast
    for i in range(n):
        for j in range(n):
            val = matrix[i, j]
            # Use white text on dark blue or dark red cells, black on light cells
            if val > 0.5 or val < -0.15:
                text_color = "white"
            else:
                text_color = "#151515"
                
            text = f"{val:.2f}"
            ax.text(j, i, text,
                    ha="center", va="center",
                    color=text_color,
                    fontsize=11.5,
                    fontweight="bold")
            
    # Title
    ax.set_title(title, fontsize=18, fontweight='bold', pad=22)
    
    # Colorbar
    cbar = fig.colorbar(im, ax=ax, shrink=0.82, aspect=24, pad=0.03)
    cbar.ax.tick_params(labelsize=11)
    for l in cbar.ax.yaxis.get_ticklabels():
        l.set_weight('bold')
    cbar.set_label("Pearson Correlation Coefficient (r)", fontsize=13, fontweight='bold', labelpad=14)
    
    plt.tight_layout()
    out_path = os.path.join(out_dir, filename)
    fig.savefig(out_path, dpi=300, bbox_inches='tight')
    plt.close(fig)
    print(f"Successfully saved: {out_path}")
    return out_path

# Generate Option 1: 45-degree angled ticks (Easiest to read, professional academic standard)
create_heatmap(
    labels, matrix,
    x_rotation=45,
    title="Correlation Heatmap of Clinical and Demographic Features",
    filename="Correlation_Heatmap_Clear_Academic.png"
)

# Generate Option 2: 90-degree vertical ticks (Exact match to notebook orientation, but ultra-sharp)
create_heatmap(
    labels, matrix,
    x_rotation=90,
    title="Correlation Heatmap",
    filename="Correlation_Heatmap_Original_Style_Clear.png"
)

print("ALL HEATMAPS COMPLETED!")
