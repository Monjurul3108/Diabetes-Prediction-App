import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

out_dir = r"D:\Diabites Prediction\report_figures"
os.makedirs(out_dir, exist_ok=True)

# 1. Load extracted images from notebook
im_dot = Image.open(os.path.join(out_dir, "cell_164_dot.png")).convert("RGBA")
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

# Scale plots so their grey data grids match in width (550px)
scale_dot = 550.0 / 433.0
scale_wf  = 550.0 / 616.0

dot_resized = im_dot.resize((round(im_dot.width * scale_dot), round(im_dot.height * scale_dot)), Image.Resampling.LANCZOS)
wf_resized  = im_wf.resize((round(im_wf.width * scale_wf), round(im_wf.height * scale_wf)), Image.Resampling.LANCZOS)

# Canvas geometry
W = 1050
pad_top = 25
gap_between = 40
pad_bottom = 35

x_axes_start = 320
x_pos_dot = x_axes_start - round(237 * scale_dot) # = 19
x_pos_wf  = x_axes_start - round(264 * scale_wf)  # = 84

# =========================================================================
# Picture 1: Complete Page 48 Combined with Caption Fig. (4.16)
# =========================================================================
gap_caption = 20
h_caption = 35

H_with_caption = pad_top + dot_resized.height + gap_between + wf_resized.height + gap_caption + h_caption + pad_bottom
canvas_1 = Image.new("RGB", (W, H_with_caption), (255, 255, 255))
draw_1 = ImageDraw.Draw(canvas_1)

# Paste Top Plot (Dot / Beeswarm)
canvas_1.paste(dot_resized, (x_pos_dot, pad_top), dot_resized)

# Paste Bottom Plot (Waterfall)
y_wf = pad_top + dot_resized.height + gap_between
canvas_1.paste(wf_resized, (x_pos_wf, y_wf), wf_resized)

# Draw Caption centered at grid center (x = 595)
prefix = "Fig. (4.16) : "
title = "Design of the SHAP Dependence Plot"

bbox_p = draw_1.textbbox((0, 0), prefix, font=label_bold_font)
pw = bbox_p[2] - bbox_p[0]
bbox_t = draw_1.textbbox((0, 0), title, font=caption_font)
tw = bbox_t[2] - bbox_t[0]

total_w = pw + tw
start_x = 595 - (total_w // 2)
y_caption = y_wf + wf_resized.height + gap_caption

draw_1.text((start_x, y_caption), prefix, fill=(0, 0, 0), font=label_bold_font)
draw_1.text((start_x + pw, y_caption), title, fill=(0, 0, 0), font=caption_font)

path_pic1 = os.path.join(out_dir, "Figure_Page_48_SHAP_Aligned_Combined.png")
canvas_1.save(path_pic1, dpi=(300, 300))
print(f"Picture 1 Saved: {path_pic1}")

# =========================================================================
# Picture 2: Complete Page 48 Combined Clean (Without Caption)
# =========================================================================
H_clean = pad_top + dot_resized.height + gap_between + wf_resized.height + pad_bottom
canvas_2 = Image.new("RGB", (W, H_clean), (255, 255, 255))

canvas_2.paste(dot_resized, (x_pos_dot, pad_top), dot_resized)
canvas_2.paste(wf_resized, (x_pos_wf, y_wf), wf_resized)

path_pic2 = os.path.join(out_dir, "Figure_Page_48_SHAP_Combined_Clean.png")
canvas_2.save(path_pic2, dpi=(300, 300))
print(f"Picture 2 Saved: {path_pic2}")

# =========================================================================
# Extra: Individual Aligned Files (Saved for safety if needed)
# =========================================================================
canvas_top = Image.new("RGB", (W, dot_resized.height + 40), (255, 255, 255))
canvas_top.paste(dot_resized, (x_pos_dot, 20), dot_resized)
canvas_top.save(os.path.join(out_dir, "Figure_Page_48_Top_Summary_Dot_Aligned.png"), dpi=(300, 300))

canvas_bot = Image.new("RGB", (W, wf_resized.height + 40), (255, 255, 255))
canvas_bot.paste(wf_resized, (x_pos_wf, 20), wf_resized)
canvas_bot.save(os.path.join(out_dir, "Figure_Page_48_Bottom_Waterfall_Aligned.png"), dpi=(300, 300))

print("ALL PAGE 48 FIGURES READY!")
