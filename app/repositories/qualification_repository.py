"""
Qualification Repository
PBO-MIS Version 1.0

Provides all database operations for Qualification.
"""

from typing import List

from sqlalchemy import func, select

from app.core.database import get_session
from app.models.qualification import Qualification


class QualificationRepository:

    @staticmethod
    def add(qualification: Qualification) -> Qualification:

        with get_session() as session:
            session.add(qualification)
            session.commit()
            session.refresh(qualification)
            return qualification

    @staticmethod
    def get_all() -> List[Qualification]:

        with get_session() as session:

            statement = (
                select(Qualification)
                .order_by(Qualification.title)
            )

            return list(session.scalars(statement))

    @staticmethod
    def get_by_id(record_id: int):

        with get_session() as session:
            return session.get(Qualification, record_id)

    @staticmethod
    def get_by_code(code: str):

        with get_session() as session:

            statement = (
                select(Qualification)
                .where(Qualification.code == code)
            )

            return session.scalar(statement)

    @staticmethod
    def search(keyword: str) -> List[Qualification]:

        keyword = f"%{keyword}%"

        with get_session() as session:

            statement = (
                select(Qualification)
                .where(
                    Qualification.code.ilike(keyword)
                    | Qualification.title.ilike(keyword)
                )
                .order_by(Qualification.title)
            )

            return list(session.scalars(statement))

    @staticmethod
    def count() -> int:

        with get_session() as session:

            statement = (
                select(func.count())
                .select_from(Qualification)
            )

            return session.scalar(statement) or 0

    @staticmethod
    def update(record: Qualification):

        with get_session() as session:
            session.merge(record)
            session.commit()

    @staticmethod
    def delete(record_id: int):

        with get_session() as session:

            record = session.get(Qualification, record_id)

            if record:
                session.delete(record)
                session.commit()