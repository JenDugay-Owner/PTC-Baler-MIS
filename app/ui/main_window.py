"""
Main Application Window
PBO-MIS Version 0.1
Enterprise Application Shell
"""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QPushButton,
    QStackedWidget,
    QStatusBar,
    QVBoxLayout,
    QWidget,
)

from app.ui.dashboard import DashboardPage
from app.modules.qualifications.qualification_page import QualificationPage
from app.ui.theme import APP_STYLE


class MainWindow(QMainWindow):
    """Permanent application shell."""

    def __init__(self):
        super().__init__()
        self.setWindowTitle(
            "TESDA Provincial Training Center – Baler | "
            "Partnership-Based Organization Management Information System"
        )
        self.resize(1400, 800)
        self.setMinimumSize(1200, 700)
        self.setStyleSheet(APP_STYLE)

        central = QWidget()
        self.setCentralWidget(central)

        root = QVBoxLayout(central)
        root.setContentsMargins(10, 10, 10, 10)
        root.setSpacing(10)

        header = QLabel(
            "TESDA Provincial Training Center – Baler\n"
            "Partnership-Based Organization Management Information System\n"
            "Version 0.1"
        )
        header.setObjectName("Header")
        header.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        header.setStyleSheet(
            "font-size:22px;font-weight:bold;padding:10px;"
        )
        root.addWidget(header)

        body = QHBoxLayout()
        body.setSpacing(10)

        body.addWidget(self._build_navigation())
        self.pages = self._build_pages()
        body.addWidget(self.pages, 1)

        root.addLayout(body)

        status = QStatusBar()
        status.showMessage("Ready")
        self.setStatusBar(status)

    def _build_navigation(self):
        nav = QFrame()
        nav.setObjectName("NavigationPanel")
        nav.setFixedWidth(230)

        layout = QVBoxLayout(nav)
        layout.setSpacing(8)

        title = QLabel("MENU")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size:18px;font-weight:bold;padding:10px;")
        layout.addWidget(title)

        self.dashboard_btn = QPushButton("🏠 Dashboard")
        self.dashboard_btn.clicked.connect(self.show_dashboard)
        layout.addWidget(self.dashboard_btn)

        self.qual_btn = QPushButton("📚 Qualifications")
        self.qual_btn.clicked.connect(self.show_qualifications)
        layout.addWidget(self.qual_btn)

        for text in (
            "👨‍🏫 Trainers",
            "🤝 Partners",
            "📄 MOA / MOU",
            "📊 Reports",
            "⚙ Settings",
        ):
            btn = QPushButton(text)
            btn.clicked.connect(
                lambda checked=False, name=text: self.show_placeholder(name)
            )
            layout.addWidget(btn)

        layout.addStretch()
        return nav

    def _build_pages(self):
        pages = QStackedWidget()

        self.dashboard_page = DashboardPage()
        self.qualification_page = QualificationPage()

        pages.addWidget(self.dashboard_page)
        pages.addWidget(self.qualification_page)

        placeholder = QWidget()
        v = QVBoxLayout(placeholder)
        self.placeholder_label = QLabel("Module under development.")
        self.placeholder_label.setAlignment(Qt.AlignCenter)
        self.placeholder_label.setStyleSheet(
            "font-size:20px;font-weight:bold;color:#666;"
        )
        v.addStretch()
        v.addWidget(self.placeholder_label)
        v.addStretch()

        pages.addWidget(placeholder)

        return pages

    def show_dashboard(self):
        self.pages.setCurrentIndex(0)
        self.statusBar().showMessage("Dashboard")

    def show_qualifications(self):
        self.pages.setCurrentIndex(1)
        self.statusBar().showMessage("Qualifications")

    def show_placeholder(self, name):
        self.placeholder_label.setText(
            f"{name}\n\nThis module will be available in a future release."
        )
        self.pages.setCurrentIndex(2)
        self.statusBar().showMessage(name)