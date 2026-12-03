"""
Generate perfectly aligned, publication-quality Target Class Distribution figures.
Both Vertical (aligned) and Side-by-Side layouts.
"""

import os
import matplotlib.pyplot as plt
import numpy as np

OUTPUT_DIR = r"D:\Diabites Prediction\report_figures"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Data values
categories = ['No Diabetes (0)', 'Diabetes (1)']
counts = [91486, 8500]
percentages = [91.50, 8.50]
colors = ['#38b475', '#d9534f']  # Green and Coral-Red matching reference

plt.rcParams['font.family'] = 'DejaVu Sans'

# =========================================================================
# 1. Vertical Layout (Top: Bar Chart, Bottom: Pie Chart, Perfectly Aligned)
# =========================================================================
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7.5, 11), dpi=300)

# --- Top Plot: Bar Chart ---
ax1.set_facecolor('#eaeaea')
ax1.grid(color='white', linestyle='-', linewidth=1.2, zorder=1)
ax1.set_axisbelow(True)

# Spines
for spine in ax1.spines.values():
    spine.set_visible(False)

bars = ax1.bar(categories, counts, color=colors, width=0.58, zorder=3, edgecolor='none')

# Add exact value labels on top of bars
for bar, count in zip(bars, counts):
    height = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2., height + 1800,
             f'{count:,}' if count > 10000 else f'{count}',
             ha='center', va='bottom', fontsize=11, fontweight='bold', color='#111827')

ax1.set_title("Target Class Distribution of Diabetes Cohort", fontsize=13, fontweight='bold', pad=14, color='#111827')
ax1.set_xlabel("Diabetes Status", fontsize=11, fontweight='600', color='#4b5563', labelpad=8)
ax1.set_ylabel("Number of Patients", fontsize=11, fontweight='600', color='#4b5563', labelpad=8)
ax1.set_ylim(0, 102000)
ax1.tick_params(colors='#4b5563', labelsize=9.5)

# --- Bottom Plot: Pie Chart ---
ax2.set_facecolor('#ffffff')
explode = (0, 0.08)  # Explode diabetic slice slightly as in reference

wedges, texts, autotexts = ax2.pie(
    counts,
    explode=explode,
    labels=['No Diabetes', 'Diabetes'],
    autopct='%1.2f%%',
    pctdistance=0.62,
    startangle=90,
    counterclock=False,
    colors=colors,
    wedgeprops=dict(edgecolor='white', linewidth=2.5, antialiased=True)
)

# Style pie text
for text in texts:
    text.set_fontsize(11)
    text.set_fontweight('bold')
    text.set_color('#1f2937')

for autotext in autotexts:
    autotext.set_fontsize(10.5)
    autotext.set_fontweight('bold')
    autotext.set_color('#111827')

ax2.set_title("Target Class Distribution of Diabetes Cohort", fontsize=13, fontweight='bold', pad=14, color='#111827')

# Perfect vertical alignment & spacing
plt.subplots_adjust(top=0.95, bottom=0.06, left=0.15, right=0.85, hspace=0.36)

out_vertical = os.path.join(OUTPUT_DIR, "Figure_4_1_Class_Distribution_Vertical.png")
fig.savefig(out_vertical, dpi=300, bbox_inches='tight', facecolor='white')
plt.close(fig)
print(f"✅ Generated Vertical Aligned Figure: {out_vertical} ({os.path.getsize(out_vertical)/1024:.1f} KB)")


# =========================================================================
# 2. Side-by-Side Layout (Left: Bar Chart, Right: Pie Chart)
# =========================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.5, 6), dpi=300)
fig.suptitle("Target Class Distribution of Diabetes Cohort\n(Total Clinical Records: 99,986)",
             fontsize=14, fontweight='bold', color='#111827', y=0.98)

# Bar Chart
ax1.set_facecolor('#eaeaea')
ax1.grid(color='white', linestyle='-', linewidth=1.2, zorder=1)
ax1.set_axisbelow(True)
for spine in ax1.spines.values():
    spine.set_visible(False)

bars = ax1.bar(categories, counts, color=colors, width=0.55, zorder=3)
for bar, count in zip(bars, counts):
    height = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2., height + 1800,
             f'{count}',
             ha='center', va='bottom', fontsize=11, fontweight='bold', color='#111827')

ax1.set_title("(a) Patient Frequency per Class", fontsize=12, fontweight='bold', pad=10, color='#1f2937')
ax1.set_xlabel("Diabetes Status", fontsize=10.5, fontweight='600', color='#4b5563', labelpad=8)
ax1.set_ylabel("Number of Patients", fontsize=10.5, fontweight='600', color='#4b5563', labelpad=8)
ax1.set_ylim(0, 102000)
ax1.tick_params(colors='#4b5563', labelsize=9.5)

# Pie Chart
wedges, texts, autotexts = ax2.pie(
    counts,
    explode=explode,
    labels=['No Diabetes', 'Diabetes'],
    autopct='%1.2f%%',
    pctdistance=0.62,
    startangle=90,
    counterclock=False,
    colors=colors,
    wedgeprops=dict(edgecolor='white', linewidth=2.5, antialiased=True)
)

for text in texts:
    text.set_fontsize(11)
    text.set_fontweight('bold')
    text.set_color('#1f2937')

for autotext in autotexts:
    autotext.set_fontsize(10.5)
    autotext.set_fontweight('bold')
    autotext.set_color('#111827')

ax2.set_title("(b) Class Proportion Percentage", fontsize=12, fontweight='bold', pad=10, color='#1f2937')

plt.tight_layout(rect=[0, 0.03, 1, 0.92], w_pad=3.0)
out_side = os.path.join(OUTPUT_DIR, "Figure_4_1_Class_Distribution_SideBySide.png")
fig.savefig(out_side, dpi=300, bbox_inches='tight', facecolor='white')
plt.close(fig)
print(f"✅ Generated Side-by-Side Figure: {out_side} ({os.path.getsize(out_side)/1024:.1f} KB)")
