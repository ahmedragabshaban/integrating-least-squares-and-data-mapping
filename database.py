import logging
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.exc import SQLAlchemyError

from models import Base
from exceptions import DatabaseError

logger = logging.getLogger(__name__)


class DatabaseManager:
    """
    Base class for database operations.
    """

    def __init__(self, db_url: str) -> None:
        self.db_url = db_url
        self.engine = create_engine(db_url)
        self.Session = sessionmaker(bind=self.engine)

    def create_all_tables(self) -> None:
        """Create all tables in the database."""
        try:
            Base.metadata.create_all(self.engine)
            logger.info("All tables created successfully.")
        except SQLAlchemyError as exc:
            logger.error("Failed to create tables: %s", exc)
            raise DatabaseError("Failed to create tables.") from exc


class SQLiteManager(DatabaseManager):
    """
    SQLite-specific database manager (inheritance from DatabaseManager).
    """

    def __init__(self, db_path: str = "assignment.db") -> None:
        db_url = f"sqlite:///{db_path}"
        super().__init__(db_url)
        logger.info("Using SQLite database at: %s", db_path)
