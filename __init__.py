"""AutoTest-Pro X - Website Testing & Analysis Tool"""

__version__ = "1.0.0"
__author__ = "Aftab-73"
__description__ = "Comprehensive website testing, performance analysis, and security scanning"

from core.engine import run_full_test
from utils.report_generator import generate_report

__all__ = ["run_full_test", "generate_report"]