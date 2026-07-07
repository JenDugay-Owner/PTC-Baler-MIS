"""
PBO-MIS
Application Entry Point

Initializes:

- Qt Application
- Database
- Main Window

Python : 3.14
GUI    : PySide6
"""

import sys

from PySide6.QtWidgets import QApplication

# ---------------------------------------------------------
# Register ORM Models
# ---------------------------------------------------------
#
# Import all SQLAlchemy models BEFORE initializing the
# database so that Base.metadata is aware of every table.
#
# Additional models should be imported here as they are
# created (Partner, Trainer, MOA, etc.).
#
from app.models.qualification import Qualification  # noqa: F401

# ---------------------------------------------------------
# Database
# ---------------------------------------------------------

from app.core.database import initialize_database

# ---------------------------------------------------------
# Main Window
# ---------------------------------------------------------

from app.ui.main_window import MainWindow


def create_application() -> QApplication:
    """
    Create and configure the Qt application.
    """

    app = QApplication(sys.argv)

    app.setApplicationName("PBO-MIS")
    app.setApplicationVersion("1.0")
    app.setOrganizationName("TESDA Provincial Training Center - Baler")

    return app


def main() -> int:
    """
    Application startup sequence.
    """

    # -----------------------------------------------------
    # Create database and tables (if they do not exist)
    # -----------------------------------------------------

    initialize_database()

    # -----------------------------------------------------
    # Start Qt
    # -----------------------------------------------------

    app = create_application()

    # -----------------------------------------------------
    # Create Main Window
    # -----------------------------------------------------

    window = MainWindow()
    window.show()

    # -----------------------------------------------------
    # Run Application
    # -----------------------------------------------------

    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())