"""
Qualification Dialog
PBO-MIS Version 1.0

Provides Add/Edit Qualification dialog.
"""

from PySide6.QtCore import QDate
from PySide6.QtWidgets import (
    QComboBox,
    QDateEdit,
    QDialog,
    QDialogButtonBox,
    QFormLayout,
    QLineEdit,
    QMessageBox,
    QSpinBox,
    QVBoxLayout,
)

from app.models.qualification import Qualification
from app.services.qualification_service import QualificationService


class QualificationDialog(QDialog):
def __init__(self, qualification=None, parent=None):
    super().__init__(parent)

    print("QualificationDialog started")

    self.service = QualificationService()
    self.qualification = qualification

    self.setWindowTitle(
        "Edit Qualification"
        if qualification
        else "Add Qualification"
    )

        self.resize(500, 450)

        layout = QVBoxLayout(self)
        form = QFormLayout()

        # --------------------------------------------------
        # Qualification Code
        # --------------------------------------------------

        self.code = QLineEdit()
        form.addRow("Qualification Code:", self.code)

        # --------------------------------------------------
        # Qualification Title
        # --------------------------------------------------

        self.title = QLineEdit()
        form.addRow("Qualification Title:", self.title)

        # --------------------------------------------------
        # Training Type
        # --------------------------------------------------

        self.training_type = QComboBox()
        self.training_type.addItems(
            [
                "IBT",
                "CBTP",
                "MTP",
                "FLD",
            ]
        )
        form.addRow("Training Type:", self.training_type)

        # --------------------------------------------------
        # Registration No.
        # --------------------------------------------------

        self.registration_no = QLineEdit()
        form.addRow("Registration No.:", self.registration_no)

        # --------------------------------------------------
        # Registration Date
        # --------------------------------------------------

        self.registration_date = QDateEdit()
        self.registration_date.setCalendarPopup(True)
        self.registration_date.setDate(QDate.currentDate())
        form.addRow("Registration Date:", self.registration_date)

        # --------------------------------------------------
        # Expiration Date
        # --------------------------------------------------

        self.expiration_date = QDateEdit()
        self.expiration_date.setCalendarPopup(True)
        self.expiration_date.setDate(QDate.currentDate().addYears(5))
        form.addRow("Expiration Date:", self.expiration_date)

        # --------------------------------------------------
        # Duration
        # --------------------------------------------------

        self.duration = QSpinBox()
        self.duration.setMaximum(5000)
        self.duration.setSuffix(" Hours")
        form.addRow("Nominal Duration:", self.duration)

        # --------------------------------------------------
        # Assigned Trainer
        # --------------------------------------------------

        self.trainer = QComboBox()
        self.trainer.addItem("Select Trainer")
        form.addRow("Assigned Trainer:", self.trainer)

        # --------------------------------------------------
        # Status
        # --------------------------------------------------

        self.status = QComboBox()
        self.status.addItems(
            [
                "Active",
                "Expired",
                "Inactive",
            ]
        )

        form.addRow("Status:", self.status)

        layout.addLayout(form)

        self.buttons = QDialogButtonBox(
            QDialogButtonBox.Save |
            QDialogButtonBox.Cancel
        )

        self.buttons.accepted.connect(self.save_qualification)
        self.buttons.rejected.connect(self.reject)

        layout.addWidget(self.buttons)

        # Populate when editing
        if self.qualification:
            self.populate_fields()

    # --------------------------------------------------
    # Populate Fields
    # --------------------------------------------------

    def populate_fields(self):

        q = self.qualification

        self.code.setText(q.code)
        self.title.setText(q.title)

        self.training_type.setCurrentText(
            q.training_type
        )

        self.registration_no.setText(
            q.program_registration_no or ""
        )

        if q.registration_date:
            self.registration_date.setDate(
                QDate(
                    q.registration_date.year,
                    q.registration_date.month,
                    q.registration_date.day,
                )
            )

        if q.expiration_date:
            self.expiration_date.setDate(
                QDate(
                    q.expiration_date.year,
                    q.expiration_date.month,
                    q.expiration_date.day,
                )
            )

        self.duration.setValue(
            q.nominal_duration
        )

        if q.assigned_trainer:
            self.trainer.setCurrentText(
                q.assigned_trainer
            )

        self.status.setCurrentText(
            q.status
        )

    # --------------------------------------------------
    # Validation
    # --------------------------------------------------

    def validate_form(self):

        if not self.code.text().strip():

            QMessageBox.warning(
                self,
                "Validation Error",
                "Qualification Code is required.",
            )

            self.code.setFocus()

            return False

        if not self.title.text().strip():

            QMessageBox.warning(
                self,
                "Validation Error",
                "Qualification Title is required.",
            )

            self.title.setFocus()

            return False

        return True

    # --------------------------------------------------
    # Save
    # --------------------------------------------------

    def save_qualification(self):

        if not self.validate_form():
            return

        trainer = self.trainer.currentText()

        if trainer == "Select Trainer":
            trainer = ""

        # -----------------------------
        # ADD MODE
        # -----------------------------

        if self.qualification is None:

            qualification = Qualification(
                code=self.code.text().strip(),
                title=self.title.text().strip(),
                training_type=self.training_type.currentText(),
                program_registration_no=self.registration_no.text().strip(),
                registration_date=self.registration_date.date().toPython(),
                expiration_date=self.expiration_date.date().toPython(),
                nominal_duration=self.duration.value(),
                assigned_trainer=trainer,
                status=self.status.currentText(),
            )

            try:
                self.service.create(qualification)

            except Exception as exc:

                QMessageBox.warning(
                    self,
                    "Validation Error",
                    str(exc),
                )

                return

        # -----------------------------
        # EDIT MODE
        # -----------------------------

        else:

            q = self.qualification

            q.code = self.code.text().strip()
            q.title = self.title.text().strip()
            q.training_type = self.training_type.currentText()
            q.program_registration_no = (
                self.registration_no.text().strip()
            )

            q.registration_date = (
                self.registration_date.date().toPython()
            )

            q.expiration_date = (
                self.expiration_date.date().toPython()
            )

            q.nominal_duration = self.duration.value()
            q.assigned_trainer = trainer
            q.status = self.status.currentText()

            self.service.update(q)

        QMessageBox.information(
            self,
            "Success",
            "Qualification saved successfully.",
        )

        self.accept()