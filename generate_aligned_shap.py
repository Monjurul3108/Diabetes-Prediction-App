import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

out_dir = r"D:\Diabites Prediction\report_figures"
os.makedirs(out_dir, exist_ok=True)

# Load raw extracted images from notebook
im_bar = Image.open(os.path.join(out_dir, "cell_165_bar.png")).convert("RGBA")
im_dep = Image.open(os.path.join(out_dir, "cell_167_dep.png")).convert("RGBA")
im_wf  = Image.open(os.path.join(out_dir, "cell_166_wf.png")).convert("RGBA")

# Font paths
font_bold_path = "C:/Windows/Fonts/timesbd.ttf"
font_regular_path = "C:/Windows/Fonts/times.ttf"

def get_font(size, bold=False):
    path = font_bold_path if bold else font_regular_path
    try:
        return ImageFont.truetype(path, size)
    except:
        return ImageFont.load_default()

print(f"im_bar size: {im_bar.size}")
print(f"im_dep size: {im_dep.size}")
print(f"im_wf size: {im_wf.size}")
