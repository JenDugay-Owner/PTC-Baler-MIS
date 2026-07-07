"""
Application theme for PBO-MIS.

This module contains the global Qt stylesheet used by the application.
"""

APP_STYLE = """
QWidget {
    background-color: #F5F7FA;
    color: #263238;
    font-family: "Segoe UI";
    font-size: 10pt;
}

QMainWindow {
    background-color: #F5F7FA;
}

QLabel {
    color: #263238;
}

QLineEdit {
    background: white;
    border: 1px solid #CFD8DC;
    border-radius: 6px;
    padding: 8px;
    min-height: 20px;
}

QLineEdit:focus {
    border: 2px solid #1976D2;
}

QPushButton {
    background-color: #1976D2;
    color: white;
    border: none;
    border-radius: 6px;
    padding: 10px;
    font-weight: bold;
}

QPushButton:hover {
    background-color: #1565C0;
}

QPushButton:pressed {
    background-color: #0D47A1;
}

QFrame#Card {
    background: white;
    border: 1px solid #E0E0E0;
    border-radius: 10px;
}

QStatusBar {
    background: white;
}
"""