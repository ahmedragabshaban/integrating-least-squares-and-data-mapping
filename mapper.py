import math
import logging
from typing import Dict, Set

import pandas as pd

from database import DatabaseManager
from models import TestMappingRow
from selector import SelectedIdealFunction

logger = logging.getLogger(__name__)


class TestDataMapper:
    """
    Maps test points (x,y) to selected ideal functions
    using criterion:
        |y_test - y_ideal(x)| <= max_train_deviation * sqrt(2)
    """

    def __init__(
        self,
        test_df: pd.DataFrame,
        ideal_df: pd.DataFrame,
        selected: Dict[str, SelectedIdealFunction],
        db_manager: DatabaseManager,
    ) -> None:
        self.test_df = test_df
        self.ideal_df = ideal_df
        self.selected = selected
        self.db_manager = db_manager

    def map_test_points(self) -> pd.DataFrame:
        """
        Returns DataFrame: x, y, delta_y, ideal_function
        and writes it to SQLite.
        """
        selected_cols: Set[str] = {v.ideal_col for v in self.selected.values()}
        ideal_subset = self.ideal_df[["x", *selected_cols]]

        merged = self.test_df.merge(ideal_subset, on="x", how="left")

        rows = []

        for _, row in merged.iterrows():
            x_val = float(row["x"])
            y_val = float(row["y"])

            best_func = None
            best_delta = math.inf

            for sel in self.selected.values():
                ideal_col = sel.ideal_col
                max_train_dev = sel.max_deviation
                threshold = max_train_dev * math.sqrt(2.0)

                y_ideal = row.get(ideal_col)
                if pd.isna(y_ideal):
                    continue

                delta = abs(y_val - float(y_ideal))
                if delta <= threshold and delta < best_delta:
                    best_delta = delta
                    best_func = ideal_col

            if best_func is not None:
                rows.append(
                    {
                        "x": x_val,
                        "y": y_val,
                        "delta_y": best_delta,
                        "ideal_function": best_func,
                    }
                )

        mapped_df = pd.DataFrame(rows)
        mapped_df.to_sql(
            TestMappingRow.__tablename__,
            self.db_manager.engine,
            if_exists="replace",
            index=False,
        )
        logger.info("Mapped %d test points.", len(mapped_df))
        return mapped_df
