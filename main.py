"""
Steps:
1. Create SQLite DB
2. Load train.csv, ideal.csv, test.csv into DB + DataFrames
3. Select 4 best ideal functions using least squares
4. Map test data to selected ideals using sqrt(2) rule
5. Visualize all data with Bokeh
"""

import logging
import os

from database import SQLiteManager
from data_loader import DataLoader
from selector import IdealFunctionSelector
from mapper import TestDataMapper
from visualizer import Visualizer

logging.basicConfig(
    level=logging.INFO,
    format="[%(levelname)s] %(asctime)s - %(name)s - %(message)s",
)
logger = logging.getLogger(__name__)


def run_pipeline(
    training_path: str = "data/train.csv",
    ideal_path: str = "data/ideal.csv",
    test_path: str = "data/test.csv",
    db_path: str = "assignment.db",
) -> None:

    # Check that files exist
    for file in [training_path, ideal_path, test_path]:
        if not os.path.exists(file):
            raise FileNotFoundError(f" File not found: {file}")

    logger.info("✔ All input CSV files found. Starting pipeline...")

    db = SQLiteManager(db_path)
    db.create_all_tables()

    loader = DataLoader(db)
    train_df, ideal_df, test_df = loader.load_all(
        training_path, ideal_path, test_path
    )

    selector = IdealFunctionSelector(train_df, ideal_df)
    selected = selector.select_best_ideals()
    logger.info("Selected ideals: %s", selected)

    mapper = TestDataMapper(test_df, ideal_df, selected, db)
    mapped_df = mapper.map_test_points()

    visualizer = Visualizer(train_df, ideal_df, mapped_df, selected)
    visualizer.create_plots("plots.html")

    logger.info("🎉 Pipeline completed successfully.")
    logger.info("📁 Output files created: assignment.db, plots.html")


if __name__ == "__main__":
    run_pipeline()
