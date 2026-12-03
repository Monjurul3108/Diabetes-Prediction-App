import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

out_dir = r"D:\Diabites Prediction\report_figures"
os.makedirs(out_dir, exist_ok=True)

# 1. Load raw extracted images from notebook
im_bar = Image.open(os.path.join(out_dir, "cell_165_bar.png")).convert("RGBA")
im_dep = Image.open(os.path.join(out_dir, "cell_167_dep.png")).convert("RGBA")
im_wf  = Image.open(os.path.join(out_dir, "cell_166_wf.png")).convert("RGBA")

# Font configuration (Academic Times New Roman)
font_bold_path = "C:/Windows/Fonts/timesbd.ttf"
font_reg_path = "C:/Windows/Fonts/times.ttf"

def get_font(size, bold=False):
    path = font_bold_path if bold else font_reg_path
    try:
        return ImageFont.truetype(path, size)
    except:
        return ImageFont.load_default()

caption_font = get_font(22, bold=False)
label_bold_font = get_font(22, bold=True)

# -------------------------------------------------------------------------
# Helper to draw academic caption with bold prefix "Fig. (4.xx) :"
# -------------------------------------------------------------------------
def draw_academic_caption(draw, fig_num_str, title_str, center_x, y_pos):
    prefix = f"Fig. ({fig_num_str}) : "
    full_str = prefix + title_str
    
    # Measure
    bbox_prefix = draw.textbbox((0, 0), prefix, font=label_bold_font)
    prefix_w = bbox_prefix[2] - bbox_prefix[0]
    
    bbox_title = draw.textbbox((0, 0), title_str, font=caption_font)
    title_w = bbox_title[2] - bbox_title[0]
    
    total_w = prefix_w + title_w
    start_x = center_x - (total_w // 2)
    
    # Draw prefix bold
    draw.text((start_x, y_pos), prefix, fill=(0, 0, 0), font=label_bold_font)
    # Draw title regular
    draw.text((start_x + prefix_w, y_pos), title_str, fill=(0, 0, 0), font=caption_font)
    return y_pos + (bbox_title[3] - bbox_title[1])

# =========================================================================
# 1. OPTION 1: Grid-Flush Aligned Vertical Stack (Both grids match width & position)
# =========================================================================
print("Generating Option 1: Grid-Flush Aligned Vertical Stack...")
scale_flush = 563.0 / 462.0
dep_scaled = im_dep.resize((round(im_dep.width * scale_flush), round(im_dep.height * scale_flush)), Image.Resampling.LANCZOS)

# Canvas width & padding
W_flush = 1000
# Axes rectangle will span x=[240, 803] -> width 563.
# Center of axes = (240 + 803)/2 = 521.5. Center of canvas = 500.
# Let's shift so center of axes is at exactly 500!
# If center of axes is at 500: axes starts at 500 - 563/2 = 218.5 -> round to 219.
# Then axes spans x=[219, 782].
# Bar x_pos: 219 - 216 = 3. Bar leftmost content at 12 + 3 = 15 px.
# Dep x_pos: 219 - round(88 * scale_flush) = 219 - 107 = 112 px.
# Dep rightmost colorbar content: 112 + dep_scaled.width = 112 + 796 = 908 px.
# Canvas width W = 1000 leaves left margin 15px, right margin 92px.
# To make canvas margins perfectly symmetric for the entire content:
# Leftmost is 15px (Bar feature text), rightmost is 908px (Dep colorbar).
# Total content span = 908 - 15 = 893px.
# Let's shift by +38px so left margin is 53px, right margin is 1000 - (908 + 38) = 54px!
x_axes_start = 219 + 38 # = 257
# Axes now spans [257, 820]
# Bar x_pos: 257 - 216 = 41
# Dep x_pos: 257 - 107 = 150
# Bar leftmost content: 41 + 12 = 53 px.
# Dep rightmost content: 150 + 796 = 946 px.
# Canvas width W = 1000: left margin = 53px, right margin = 1000 - 946 = 54px.
# PERFECTLY SYMMETRIC CANVASES!

# Calculate height
pad_top = 25
h_bar = im_bar.height # 740
gap_caption1 = 15
h_caption1 = 35
gap_between = 45
h_dep = dep_scaled.height # 552
gap_caption2 = 15
h_caption2 = 35
pad_bottom = 35

H_flush = pad_top + h_bar + gap_caption1 + h_caption1 + gap_between + h_dep + gap_caption2 + h_caption2 + pad_bottom

canvas_flush = Image.new("RGB", (W_flush, H_flush), (255, 255, 255))
draw_flush = ImageDraw.Draw(canvas_flush)

# Paste Bar Plot
y_bar = pad_top
canvas_flush.paste(im_bar, (41, y_bar), im_bar)

# Caption 1 (Centered under Bar Plot axes or canvas center: axes center is (257 + 820)/2 = 538.5)
y_cap1 = y_bar + h_bar + gap_caption1
draw_academic_caption(draw_flush, "4.14", "Design of the SHAP Summary Plot", center_x=538, y_pos=y_cap1)

# Paste Dep Plot
y_dep = y_cap1 + h_caption1 + gap_between
canvas_flush.paste(dep_scaled, (150, y_dep), dep_scaled)

# Caption 2 (Centered under Dep Plot axes: center is 538)
y_cap2 = y_dep + h_dep + gap_caption2
draw_academic_caption(draw_flush, "4.15", "Design of the SHAP Waterfall Plot", center_x=538, y_pos=y_cap2)

flush_path = os.path.join(out_dir, "Figure_4_14_4_15_SHAP_Grid_Aligned_Combined.png")
canvas_flush.save(flush_path, dpi=(300, 300))
print(f"Saved: {flush_path}")

# =========================================================================
# 2. OPTION 2: Center-Aligned Vertical Stack (Natural Aspect Ratio)
# =========================================================================
print("Generating Option 2: Center-Aligned Vertical Stack (Natural Aspect Ratio)...")
W_center = 1000

# Bar axes center: 497.5 in im_bar.
# Dep axes center: 319 in im_dep.
# Target axes center = 538 (matching symmetrical margin)
x_bar_center = 538 - 497 # = 41
x_dep_center = 538 - 319 # = 219

H_center = pad_top + h_bar + gap_caption1 + h_caption1 + gap_between + im_dep.height + gap_caption2 + h_caption2 + pad_bottom

canvas_center = Image.new("RGB", (W_center, H_center), (255, 255, 255))
draw_center = ImageDraw.Draw(canvas_center)

canvas_center.paste(im_bar, (x_bar_center, y_bar), im_bar)
draw_academic_caption(draw_center, "4.14", "Design of the SHAP Summary Plot", center_x=538, y_pos=y_cap1)

y_dep_natural = y_cap1 + h_caption1 + gap_between
canvas_center.paste(im_dep, (x_dep_center, y_dep_natural), im_dep)

y_cap2_natural = y_dep_natural + im_dep.height + gap_caption2
draw_academic_caption(draw_center, "4.15", "Design of the SHAP Waterfall Plot", center_x=538, y_pos=y_cap2_natural)

center_path = os.path.join(out_dir, "Figure_4_14_4_15_SHAP_Center_Aligned_Combined.png")
canvas_center.save(center_path, dpi=(300, 300))
print(f"Saved: {center_path}")

# =========================================================================
# 3. OPTION 3: Clean Vertical Stack (Without Captions)
# =========================================================================
print("Generating Option 3: Clean Vertical Stack (Without Captions)...")
H_clean = pad_top + h_bar + 35 + dep_scaled.height + pad_bottom
canvas_clean = Image.new("RGB", (W_flush, H_clean), (255, 255, 255))
canvas_clean.paste(im_bar, (41, pad_top), im_bar)
canvas_clean.paste(dep_scaled, (150, pad_top + h_bar + 35), dep_scaled)

clean_path = os.path.join(out_dir, "Figure_4_14_4_15_SHAP_Combined_Clean.png")
canvas_clean.save(clean_path, dpi=(300, 300))
print(f"Saved: {clean_path}")

# =========================================================================
# 4. OPTION 4: Individual Aligned PNGs (For Separate Insertion in Word)
# =========================================================================
print("Generating Option 4: Individual Aligned PNGs...")
# Both images will have the exact same width W=1000, with axes centered at x=538
# Figure 4.14:
canvas_indiv_14 = Image.new("RGB", (1000, im_bar.height + 40), (255, 255, 255))
canvas_indiv_14.paste(im_bar, (41, 20), im_bar)
path_14 = os.path.join(out_dir, "Figure_4_14_SHAP_Summary_Plot_Aligned.png")
canvas_indiv_14.save(path_14, dpi=(300, 300))

# Figure 4.15 (Grid matched width):
canvas_indiv_15_grid = Image.new("RGB", (1000, dep_scaled.height + 40), (255, 255, 255))
canvas_indiv_15_grid.paste(dep_scaled, (150, 20), dep_scaled)
path_15_grid = os.path.join(out_dir, "Figure_4_15_SHAP_Waterfall_Plot_Grid_Aligned.png")
canvas_indiv_15_grid.save(path_15_grid, dpi=(300, 300))

# Figure 4.15 (Natural aspect ratio centered):
canvas_indiv_15_nat = Image.new("RGB", (1000, im_dep.height + 40), (255, 255, 255))
canvas_indiv_15_nat.paste(im_dep, (219, 20), im_dep)
path_15_nat = os.path.join(out_dir, "Figure_4_15_SHAP_Waterfall_Plot_Center_Aligned.png")
canvas_indiv_15_nat.save(path_15_nat, dpi=(300, 300))

print(f"Saved individual aligned figures: {path_14}, {path_15_grid}, {path_15_nat}")

# =========================================================================
# 5. OPTION 5: Side-by-Side Unified Figure
# =========================================================================
print("Generating Option 5: Side-by-Side Unified Figure...")
# Scale both to matching heights (e.g., target height = 650)
h_target = 650
scale_bar_side = h_target / im_bar.height
bar_side = im_bar.resize((round(im_bar.width * scale_bar_side), h_target), Image.Resampling.LANCZOS)

scale_dep_side = h_target / im_dep.height
dep_side = im_dep.resize((round(im_dep.width * scale_dep_side), h_target), Image.Resampling.LANCZOS)

gap_side = 40
W_side = bar_side.width + dep_side.width + gap_side + 60
H_side = h_target + 110

canvas_side = Image.new("RGB", (W_side, H_side), (255, 255, 255))
draw_side = ImageDraw.Draw(canvas_side)

canvas_side.paste(bar_side, (30, 20), bar_side)
canvas_side.paste(dep_side, (30 + bar_side.width + gap_side, 20), dep_side)

draw_academic_caption(draw_side, "4.14", "SHAP Summary Plot", center_x=30 + bar_side.width // 2, y_pos=h_target + 35)
draw_academic_caption(draw_side, "4.15", "SHAP Waterfall Plot", center_x=30 + bar_side.width + gap_side + dep_side.width // 2, y_pos=h_target + 35)

side_path = os.path.join(out_dir, "Figure_4_14_4_15_SHAP_SideBySide.png")
canvas_side.save(side_path, dpi=(300, 300))
print(f"Saved: {side_path}")

# =========================================================================
# 6. OPTION 6: Alternative with True Waterfall Plot (Cell 166)
# =========================================================================
print("Generating Option 6: True Waterfall Plot Combined Figure...")
# im_wf size: (956, 600)
# Scale wf to fit canvas width 1000
scale_wf = 920.0 / im_wf.width
wf_scaled = im_wf.resize((round(im_wf.width * scale_wf), round(im_wf.height * scale_wf)), Image.Resampling.LANCZOS)

H_wf = pad_top + h_bar + gap_caption1 + h_caption1 + gap_between + wf_scaled.height + gap_caption2 + h_caption2 + pad_bottom
canvas_wf = Image.new("RGB", (W_flush, H_wf), (255, 255, 255))
draw_wf = ImageDraw.Draw(canvas_wf)

canvas_wf.paste(im_bar, (41, y_bar), im_bar)
draw_academic_caption(draw_wf, "4.14", "Design of the SHAP Summary Plot", center_x=538, y_pos=y_cap1)

y_wf = y_cap1 + h_caption1 + gap_between
x_wf = (W_flush - wf_scaled.width) // 2
canvas_wf.paste(wf_scaled, (x_wf, y_wf), wf_scaled)
draw_academic_caption(draw_wf, "4.15", "Design of the SHAP Waterfall Plot (Explanation[0])", center_x=538, y_pos=y_wf + wf_scaled.height + gap_caption2)

wf_comb_path = os.path.join(out_dir, "Figure_4_14_4_15_SHAP_True_Waterfall_Combined.png")
canvas_wf.save(wf_comb_path, dpi=(300, 300))
print(f"Saved: {wf_comb_path}")

print("ALL SHAP FIGURES GENERATED SUCCESSFULLY!")
