"""
Application configuration.

All configurable values for PBO-MIS should be defined here.
"""

from pathlib import Path

# ---------------------------------------------------------------------
# Application Information
# ---------------------------------------------------------------------

APP_NAME = "PBO-MIS"
APP_VERSION = "0.1.0"

# ---------------------------------------------------------------------
# Project Directories
# ---------------------------------------------------------------------

ROOT_DIR = Path(__file__).resolve().parent.parent.parent

APP_DIR = ROOT_DIR / "app"
ASSETS_DIR = ROOT_DIR / "assets"
REPORTS_DIR = ROOT_DIR / "reports"
EXPORTS_DIR = ROOT_DIR / "exports"
BACKUP_DIR = ROOT_DIR / "backup"
LOGS_DIR = ROOT_DIR / "logs"

# ---------------------------------------------------------------------
# Database
# ---------------------------------------------------------------------

DATABASE_FILE = ROOT_DIR / "pbo_mis.db"

DATABASE_URL = f"sqlite:///{DATABASE_FILE}"

# ---------------------------------------------------------------------
# Logging
# ---------------------------------------------------------------------

LOG_FILE = LOGS_DIR / "pbo_mis.log"
LOG_LEVEL = "INFO"