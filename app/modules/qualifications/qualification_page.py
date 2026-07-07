"""
Qualification Registry Page
PBO-MIS Version 1.0
"""

from app.modules.qualifications.qualification_dialog import QualificationDialog
from app.services.qualification_service import QualificationService

from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QLineEdit,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QDialog,
)


class QualificationPage(QWidget):
    """Qualification Registry Screen."""

    def __init__(self):
        super().__init__()

        self.service = QualificationService()

        self.build_ui()
        self.connect_signals()
        self.load_data()

    # ---------------------------------------------------------
    # Signals
    # ---------------------------------------------------------

    def connect_signals(self):
        self.add_button.clicked.connect(self.open_add_dialog)
        self.refresh_button.clicked.connect(self.load_data)
        self.search_box.textChanged.connect(self.filter_table)

    # ---------------------------------------------------------
    # Dialog
    # ---------------------------------------------------------

    def open_add_dialog(self):
        dialog = QualificationDialog(self)

        if dialog.exec() == QDialog.Accepted:
            self.load_data()

    # ---------------------------------------------------------
    # Load Data
    # ---------------------------------------------------------

    def load_data(self):
        records = self.service.get_all()

        self.table.setUpdatesEnabled(False)
        self.table.setRowCount(len(records))

        for row, record in enumerate(records):

            self.table.setItem(
                row,
                0,
                QTableWidgetItem(record.code),
            )

            self.table.setItem(
                row,
                1,
                QTableWidgetItem(record.title),
            )

            self.table.setItem(
                row,
                2,
                QTableWidgetItem(record.training_type),
            )

            self.table.setItem(
                row,
                3,
                QTableWidgetItem(
                    record.program_registration_no or ""
                ),
            )

            self.table.setItem(
                row,
                4,
                QTableWidgetItem(
                    record.registration_date.strftime("%Y-%m-%d")
                    if record.registration_date
                    else ""
                ),
            )

            self.table.setItem(
                row,
                5,
                QTableWidgetItem(
                    record.expiration_date.strftime("%Y-%m-%d")
                    if record.expiration_date
                    else ""
                ),
            )

            self.table.setItem(
                row,
                6,
                QTableWidgetItem(str(record.nominal_duration)),
            )

            self.table.setItem(
                row,
                7,
                QTableWidgetItem(
                    record.assigned_trainer or ""
                ),
            )

            self.table.setItem(
                row,
                8,
                QTableWidgetItem(record.status),
            )

        self.table.setUpdatesEnabled(True)

        # Preserve search after refresh
        self.filter_table()

    # ---------------------------------------------------------
    # Search
    # ---------------------------------------------------------

    def filter_table(self):
        keyword = self.search_box.text().strip().lower()

        for row in range(self.table.rowCount()):

            visible = False

            for column in range(self.table.columnCount()):

                item = self.table.item(row, column)

                if item and keyword in item.text().lower():
                    visible = True
                    break

            self.table.setRowHidden(row, not visible)

    # ---------------------------------------------------------
    # UI
    # ---------------------------------------------------------

    def build_ui(self):

        layout = QVBoxLayout(self)
        layout.setContentsMargins(15, 15, 15, 15)
        layout.setSpacing(12)

        # --------------------------------------------------
        # Title
        # --------------------------------------------------

        title = QLabel("Qualification Registry")
        title.setStyleSheet("""
            font-size:24px;
            font-weight:bold;
        """)

        layout.addWidget(title)

        subtitle = QLabel(
            "Manage all TESDA Registered Qualifications offered by "
            "Provincial Training Center – Baler."
        )

        subtitle.setStyleSheet("color:gray;")
        layout.addWidget(subtitle)

        # --------------------------------------------------
        # Toolbar
        # --------------------------------------------------

        toolbar = QHBoxLayout()

        self.add_button = QPushButton("➕ Add")
        self.edit_button = QPushButton("✏ Edit")
        self.delete_button = QPushButton("🗑 Delete")
        self.refresh_button = QPushButton("🔄 Refresh")

        toolbar.addWidget(self.add_button)
        toolbar.addWidget(self.edit_button)
        toolbar.addWidget(self.delete_button)
        toolbar.addWidget(self.refresh_button)

        toolbar.addStretch()

        self.search_box = QLineEdit()
        self.search_box.setPlaceholderText("Search qualification...")
        self.search_box.setMaximumWidth(300)

        toolbar.addWidget(self.search_box)

        layout.addLayout(toolbar)

        # --------------------------------------------------
        # Table
        # --------------------------------------------------

        self.table = QTableWidget()

        self.table.setColumnCount(9)

        self.table.setHorizontalHeaderLabels([
            "Qualification Code",
            "Qualification Title",
            "Training Type",
            "Registration No.",
            "Registration Date",
            "Expiration Date",
            "Nominal Duration",
            "Assigned Trainer",
            "Status",
        ])

        header = self.table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.Stretch)

        self.table.setAlternatingRowColors(True)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setSelectionMode(QTableWidget.SingleSelection)
        self.table.verticalHeader().setVisible(False)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)

        layout.addWidget(self.table)