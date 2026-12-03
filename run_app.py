"""
DiabetesCare AI - Root Application Runner
==========================================
Convenience entry point to launch the Flask server from the repository root.
"""

import os
import sys

# Limit OpenBLAS & OpenMP thread pools to prevent memory allocation failure on Windows
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMEXPR_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"

# Add diabetes-app to sys.path
app_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "diabetes-app")
sys.path.insert(0, app_dir)

from app import app

if __name__ == "__main__":
    import socket
    port = int(os.environ.get("PORT", 5000))
    local_ip = "127.0.0.1"
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        local_ip = s.getsockname()[0]
        s.close()
    except Exception:
        pass

    print(f"🚀 Launching DiabetesCare AI:")
    print(f"   • Local (This PC):    http://127.0.0.1:{port}")
    print(f"   • Network (Other PC): http://{local_ip}:{port}")
    app.run(host="0.0.0.0", port=port, debug=False)
