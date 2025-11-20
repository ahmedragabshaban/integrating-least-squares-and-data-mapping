import logging
from typing import Tuple

import pandas as pd

from database import DatabaseManager
from exceptions import DataValidationError
from models import TrainingRow, IdealRow

logger = logging.getLogger(__name__)


class DataLoader:
    """
    Handles loading CSV files (train, ideal, test) and writing them to SQLite.
    Uses pandas for convenience.
    """

    def __init__(self, db_manager: DatabaseManager) -> None:
        self.db_manager = db_manager

    def load_training_data(self, training_path: str) -> pd.DataFrame:
        """
        Load training data from train.csv.

        Expected columns: x, y1, y2, y3, y4
        """
        try:
            df = pd.read_csv(training_path)
        except Exception as exc:  # noqa: BLE001
            raise DataValidationError(f"Failed to read training CSV: {training_path}") from exc

        expected = {"x", "y1", "y2", "y3", "y4"}
        if not expected.issubset(df.columns):
            raise DataValidationError(
                f"Training CSV must contain columns {expected}, got {df.columns}."
            )

        df.to_sql(
            TrainingRow.__tablename__,
            self.db_manager.engine,
            if_exists="replace",
            index=False,
        )
        logger.info("Training data loaded and saved to DB.")
        return df

    def load_ideal_functions(self, ideal_path: str) -> pd.DataFrame:
        """
        Load ideal functions from ideal.csv.

        Expected columns: x, y1..y50
        """
        try:
            df = pd.read_csv(ideal_path)
        except Exception as exc:  # noqa: BLE001
            raise DataValidationError(f"Failed to read ideal CSV: {ideal_path}") from exc

        if "x" not in df.columns:
            raise DataValidationError("Ideal CSV must contain column 'x'.")

        df.to_sql(
            IdealRow.__tablename__,
            self.db_manager.engine,
            if_exists="replace",
            index=False,
        )
        logger.info("Ideal functions loaded and saved to DB.")
        return df

    def load_test_data(self, test_path: str) -> pd.DataFrame:
        """
        Load test data from test.csv.

        Expected columns: x, y
        """
        try:
            df = pd.read_csv(test_path)
        except Exception as exc:  # noqa: BLE001
            raise DataValidationError(f"Failed to read test CSV: {test_path}") from exc

        expected = {"x", "y"}
        if not expected.issubset(df.columns):
            raise DataValidationError(
                f"Test CSV must contain columns {expected}, got {df.columns}."
            )

        logger.info("Test data loaded successfully.")
        return df

    def load_all(
        self, training_path: str, ideal_path: str, test_path: str
    ) -> Tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
        """
        Convenience: load all three datasets.
        """
        train_df = self.load_training_data(training_path)
        ideal_df = self.load_ideal_functions(ideal_path)
        test_df = self.load_test_data(test_path)
        return train_df, ideal_df, test_df
