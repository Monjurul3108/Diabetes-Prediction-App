import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

out_dir = r"D:\Diabites Prediction\report_figures"
os.makedirs(out_dir, exist_ok=True)

# 1. Load original images
im_bar_orig = Image.open(os.path.join(out_dir, "cell_165_bar.png")).convert("RGBA")
im_dep_orig = Image.open(os.path.join(out_dir, "cell_167_dep.png")).convert("RGBA")
im_wf_orig  = Image.open(os.path.join(out_dir, "cell_166_wf.png")).convert("RGBA")

# Crop any tiny 1-px transparent / white fringes
def get_content_crop(im):
    arr = np.array(im.convert("RGB"))
    non_white = (arr[:, :, 0] < 252) | (arr[:, :, 1] < 252) | (arr[:, :, 2] < 252)
    rows = np.where(non_white.any(axis=1))[0]
    cols = np.where(non_white.any(axis=0))[0]
    # Add 4px padding
    y1 = max(0, rows[0] - 4)
    y2 = min(im.height, rows[-1] + 5)
    x1 = max(0, cols[0] - 4)
    x2 = min(im.width, cols[-1] + 5)
    return im.crop((x1, y1, x2, y2)), (x1, y1, x2, y2)

im_bar_crop, bar_box = get_content_crop(im_bar_orig)
im_dep_crop, dep_box = get_content_crop(im_dep_orig)
im_wf_crop, wf_box = get_content_crop(im_wf_orig)

# Fonts
font_bold_path = "C:/Windows/Fonts/timesbd.ttf"
font_reg_path = "C:/Windows/Fonts/times.ttf"

def get_font(size, bold=False):
    path = font_bold_path if bold else font_reg_path
    try:
        return ImageFont.truetype(path, size)
    except:
        return ImageFont.load_default()

print(f"Bar cropped: {im_bar_crop.size}, Dep cropped: {im_dep_crop.size}")
