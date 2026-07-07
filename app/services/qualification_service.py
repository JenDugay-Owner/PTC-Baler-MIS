"""
Qualification Service
PBO-MIS Version 1.0

Contains business rules for Qualification.
"""

from app.models.qualification import Qualification
from app.repositories.qualification_repository import QualificationRepository


class QualificationService:
    """Business logic for Qualification."""

    def __init__(self):
        self.repository = QualificationRepository()

    # ---------------------------------------------------------
    # CREATE
    # ---------------------------------------------------------

    def create(self, qualification: Qualification):

        # Required Fields
        if not qualification.code.strip():
            raise ValueError("Qualification Code is required.")

        if not qualification.title.strip():
            raise ValueError("Qualification Title is required.")

        # Duplicate Qualification Code
        if self.repository.get_by_code(qualification.code):
            raise ValueError(
                f"Qualification Code '{qualification.code}' already exists."
            )

        return self.repository.add(qualification)

    # ---------------------------------------------------------
    # READ
    # ---------------------------------------------------------

    def get_all(self):
        return self.repository.get_all()

    def search(self, keyword):
        return self.repository.search(keyword)

    def count(self):
        return self.repository.count()

    # ---------------------------------------------------------
    # UPDATE
    # ---------------------------------------------------------

    def update(self, qualification: Qualification):
        self.repository.update(qualification)

    # ---------------------------------------------------------
    # DELETE
    # ---------------------------------------------------------

    def delete(self, record_id: int):
        self.repository.delete(record_id)