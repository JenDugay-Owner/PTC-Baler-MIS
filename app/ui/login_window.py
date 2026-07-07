"""
Login window for PBO-MIS.
"""

from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QFrame,
)


class LoginWindow(QWidget):
    """Application login window."""

    def __init__(self) -> None:
        super().__init__()

        self.setWindowTitle("PBO-MIS Login")
        self.setFixedSize(450, 420)

        self.build_ui()

    def build_ui(self) -> None:

        main_layout = QVBoxLayout(self)

        card = QFrame()
        card.setObjectName("Card")

        card_layout = QVBoxLayout(card)
        card_layout.setSpacing(15)

        title = QLabel("PBO-MIS")
        title.setStyleSheet(
            "font-size:24px;font-weight:bold;color:#1976D2;"
        )

        subtitle = QLabel(
            "Provincial Partnership Office\n"
            "Management Information System"
        )

        self.username = QLineEdit()
        self.username.setPlaceholderText("Username")

        self.password = QLineEdit()
        self.password.setPlaceholderText("Password")
        self.password.setEchoMode(QLineEdit.Password)

        self.login_button = QPushButton("LOGIN")

        card_layout.addWidget(title)
        card_layout.addWidget(subtitle)
        card_layout.addSpacing(20)
        card_layout.addWidget(self.username)
        card_layout.addWidget(self.password)
        card_layout.addSpacing(10)
        card_layout.addWidget(self.login_button)

        main_layout.addStretch()
        main_layout.addWidget(card)
        main_layout.addStretch()