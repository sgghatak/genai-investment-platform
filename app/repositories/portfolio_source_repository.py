from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database.models import PortfolioSource


class PortfolioSourceRepository:
    """
    Repository for PortfolioSource database operations.
    """

    def __init__(self, session: Session):
        self.session = session

    def create(self, source: PortfolioSource) -> PortfolioSource:
        """
        Create a new portfolio source.
        """
        try:
            self.session.add(source)
            self.session.commit()
            self.session.refresh(source)
            return source
        except Exception:
            self.session.rollback()
            raise

    def get_by_id(self, source_id: UUID) -> PortfolioSource | None:
        """
        Get a portfolio source by its ID.
        """
        stmt = select(PortfolioSource).where(
            PortfolioSource.id == source_id
        )

        return self.session.scalar(stmt)

    def list_all(self) -> list[PortfolioSource]:
        """
        Return all portfolio sources ordered by name.
        """
        stmt = (
            select(PortfolioSource)
            .order_by(PortfolioSource.name)
        )

        return list(self.session.scalars(stmt))

    def update(self, source: PortfolioSource) -> PortfolioSource:
        """
        Persist changes made to an existing portfolio source.
        """
        try:
            self.session.commit()
            self.session.refresh(source)
            return source
        except Exception:
            self.session.rollback()
            raise

    def delete(self, source: PortfolioSource) -> None:
        """
        Delete a portfolio source.
        """
        try:
            self.session.delete(source)
            self.session.commit()
        except Exception:
            self.session.rollback()
            raise