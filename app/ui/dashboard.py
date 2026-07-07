"""
Dashboard Page
PBO-MIS Version 0.1
"""

from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
    QGridLayout,
    QFrame,
)
from PySide6.QtCore import Qt


class DashboardPage(QWidget):
    """
    Main Dashboard Page
    """

    def __init__(self):
        super().__init__()

        self.build_ui()

    def create_card(self, title: str, value: str) -> QFrame:
        """
        Creates a dashboard summary card.
        """

        card = QFrame()
        card.setObjectName("Card")

        layout = QVBoxLayout(card)

        number = QLabel(value)
        number.setAlignment(Qt.AlignCenter)
        number.setStyleSheet("""
            font-size:32px;
            font-weight:bold;
            color:#1976D2;
        """)

        text = QLabel(title)
        text.setAlignment(Qt.AlignCenter)
        text.setStyleSheet("""
            font-size:14px;
        """)

        layout.addWidget(number)
        layout.addWidget(text)

        return card

    def build_ui(self):

        main_layout = QVBoxLayout(self)

        title = QLabel("Welcome to PBO-MIS")
        title.setAlignment(Qt.AlignCenter)

        title.setStyleSheet("""
            font-size:28px;
            font-weight:bold;
            padding:20px;
        """)

        subtitle = QLabel(
            "Partnership-Based Organization Management Information System\n"
            "TESDA Provincial Training Center – Baler"
        )

        subtitle.setAlignment(Qt.AlignCenter)

        subtitle.setStyleSheet("""
            font-size:14px;
            color:gray;
            padding-bottom:20px;
        """)

        grid = QGridLayout()

        grid.addWidget(self.create_card("Qualifications", "18"), 0, 0)
        grid.addWidget(self.create_card("Industry Partners", "54"), 0, 1)
        grid.addWidget(self.create_card("Active MOAs", "36"), 1, 0)
        grid.addWidget(self.create_card("Assigned Trainers", "15"), 1, 1)

        main_layout.addWidget(title)
        main_layout.addWidget(subtitle)
        main_layout.addLayout(grid)
        main_layout.addStretch()