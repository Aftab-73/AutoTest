"""Centralized logging configuration"""

import logging
import os
import sys
from pathlib import Path

# ===== CONFIG =====
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
LOG_FILE = "logs/autotest-pro.log"

# ===== ENSURE LOGS DIRECTORY EXISTS =====
log_dir = Path(LOG_FILE).parent
log_dir.mkdir(exist_ok=True)

# ===== CREATE LOGGER =====
logger = logging.getLogger("AutoTestPro")
logger.setLevel(getattr(logging, LOG_LEVEL))

# ===== FILE HANDLER (UTF-8) =====
fh = logging.FileHandler(LOG_FILE, encoding='utf-8')
fh.setLevel(logging.DEBUG)

# ===== CONSOLE HANDLER (UTF-8 with error handling) =====
ch = logging.StreamHandler(stream=sys.stdout)
ch.setLevel(logging.INFO)

# ===== FORMATTER =====
formatter = logging.Formatter(
    '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

fh.setFormatter(formatter)
ch.setFormatter(formatter)

# ===== ADD HANDLERS =====
logger.addHandler(fh)
logger.addHandler(ch)

# ===== EXPORT =====
__all__ = ["logger"]