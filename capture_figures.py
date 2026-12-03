"""
Capture high-resolution screenshots for FYDP research report figures.
"""

import os
import subprocess
import time

CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
OUTPUT_DIR = r"D:\Diabites Prediction\report_figures"
os.makedirs(OUTPUT_DIR, exist_ok=True)

targets = [
    {
        "name": "Figure_4_13_Application_Homepage.png",
        "url": "http://127.0.0.1:5000/",
        "size": "1366,850",
        "delay": 2000
    },
    {
        "name": "Figure_4_14_User_Interface.png",
        "url": "http://127.0.0.1:5000/insights",
        "size": "1366,950",
        "delay": 3000
    },
    {
        "name": "Figure_4_15_Patient_Information_Input_Form.png",
        "url": "http://127.0.0.1:5000/predict?sample=borderline",
        "size": "1366,950",
        "delay": 2500
    },
    {
        "name": "Figure_4_16_Diabetes_Prediction_Result.png",
        "url": "http://127.0.0.1:5000/predict?sample=highrisk&result=1",
        "size": "1366,1050",
        "delay": 4000
    }
]

for t in targets:
    out_path = os.path.join(OUTPUT_DIR, t["name"])
    print(f"Capturing {t['name']} from {t['url']}...")
    cmd = [
        CHROME_PATH,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        f"--window-size={t['size']}",
        f"--virtual-time-budget={t['delay']}",
        f"--screenshot={out_path}",
        t["url"]
    ]
    subprocess.run(cmd, check=True)
    if os.path.exists(out_path):
        size_kb = os.path.getsize(out_path) / 1024
        print(f"  -> Successfully generated {t['name']} ({size_kb:.1f} KB)")
    else:
        print(f"  -> Failed to generate {t['name']}")

print("\nAll UI screenshots captured successfully!")
