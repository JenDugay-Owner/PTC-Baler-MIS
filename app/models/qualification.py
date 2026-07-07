"""
Qualification ORM Model
PBO-MIS Version 1.0

Represents a TESDA Registered Qualification.
"""

from datetime import datetime
from datetime import date

from sqlalchemy import Date
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import String

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column

from app.core.database import Base


class Qualification(Base):
    """
    TESDA Qualification Master Table
    """

    __tablename__ = "qualifications"

    # ---------------------------------------------------------
    # Primary Key
    # ---------------------------------------------------------

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )

    # ---------------------------------------------------------
    # Qualification Information
    # ---------------------------------------------------------

    code: Mapped[str] = mapped_column(
        String(30),
        unique=True,
        nullable=False,
    )

    title: Mapped[str] = mapped_column(
        String(200),
        nullable=False,
    )

    training_type: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
    )

    program_registration_no: Mapped[str] = mapped_column(
        String(100),
        nullable=True,
    )

    registration_date: Mapped[date] = mapped_column(
        Date,
        nullable=True,
    )

    expiration_date: Mapped[date] = mapped_column(
        Date,
        nullable=True,
    )

    nominal_duration: Mapped[int] = mapped_column(
        Integer,
        default=0,
    )

    assigned_trainer: Mapped[str] = mapped_column(
        String(150),
        nullable=True,
    )

    status: Mapped[str] = mapped_column(
        String(30),
        default="Active",
    )

    # ---------------------------------------------------------
    # Audit Trail
    # ---------------------------------------------------------

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.now,
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.now,
        onupdate=datetime.now,
    )

    def __repr__(self):

        return (
            f"<Qualification("
            f"id={self.id}, "
            f"code='{self.code}', "
            f"title='{self.title}'"
            f")>"
        )