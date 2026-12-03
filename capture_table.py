"""
Capture Table 5.4 HTML as high-resolution PNG using headless Chrome.
"""

import os
import subprocess

CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
HTML_PATH = r"D:\Diabites Prediction\table_5_4.html"
OUT_PATH = r"D:\Diabites Prediction\report_figures\Table_5_4_Mapping_with_Complex_Engineering_Problem.png"

cmd = [
    CHROME_PATH,
    "--headless=new",
    "--disable-gpu",
    "--no-sandbox",
    "--force-device-scale-factor=2",
    "--window-size=1080,320",
    "--virtual-time-budget=2000",
    f"--screenshot={OUT_PATH}",
    f"file:///{HTML_PATH.replace(os.sep, '/')}"
]

subprocess.run(cmd, check=True)
if os.path.exists(OUT_PATH):
    print(f"✅ Successfully generated Table 5.4 PNG: {OUT_PATH} ({os.path.getsize(OUT_PATH)/1024:.1f} KB)")
else:
    print("❌ Failed to generate Table 5.4 PNG")
