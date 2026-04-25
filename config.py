"""Configuration settings for AutoTest-Pro X"""

import os
from typing import Dict, Any

# ===== REQUESTS CONFIG =====
REQUEST_TIMEOUT = 10
REQUEST_RETRIES = 3
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"

# ===== SECURITY HEADERS TO CHECK =====
SECURITY_HEADERS = [
    "X-Frame-Options",
    "Content-Security-Policy",
    "X-XSS-Protection",
    "X-Content-Type-Options",
    "Strict-Transport-Security"
]

# ===== LOGGING CONFIG =====
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
LOG_FILE = "logs/autotest-pro.log"

# ===== REPORT CONFIG =====
REPORT_PATH = "reports/"
PDF_FILENAME = "report.pdf"

# ===== PERFORMANCE THRESHOLDS =====
PERFORMANCE_THRESHOLDS: Dict[str, float] = {
    "excellent": 2.0,      # < 2 sec
    "good": 5.0,           # < 5 sec
    "acceptable": 10.0,    # < 10 sec
}

# ===== STREAMLIT CONFIG =====
STREAMLIT_PAGE_TITLE = "AutoTest-Pro X"
STREAMLIT_PAGE_ICON = "🚀"
STREAMLIT_LAYOUT = "wide"