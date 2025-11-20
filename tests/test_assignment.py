import os
import unittest

import pandas as pd

from database import SQLiteManager
from selector import IdealFunctionSelector, SelectedIdealFunction
from mapper import TestDataMapper


class TestAssignmentLogic(unittest.TestCase):
    def setUp(self) -> None:
        self.db_path = "test_assignment.db"
        if os.path.exists(self.db_path):
            os.remove(self.db_path)
        self.db = SQLiteManager(self.db_path)

        # Simple synthetic training data
        self.training_df = pd.DataFrame(
            {
                "x": [0, 1, 2],
                "y1": [0, 1, 4],  # ~x^2
                "y2": [1, 2, 3],
                "y3": [0, 0, 0],
                "y4": [1, 1, 1],
            }
        )

        # Simple ideal data
        self.ideal_df = pd.DataFrame(
            {
                "x": [0, 1, 2],
                "y1": [0, 1, 4],
                "y2": [1, 2, 3],
                "y3": [0, 0.1, 0],
                "y4": [1, 1.1, 1],
            }
        )

    def test_selector_picks_correct_ideal(self):
        selector = IdealFunctionSelector(self.training_df, self.ideal_df)
        selected = selector.select_best_ideals()

        self.assertEqual(selected["y1"].ideal_col, "y1")
        self.assertEqual(selected["y2"].ideal_col, "y2")

    def test_mapper_maps_points(self):
        selected = {
            "y1": SelectedIdealFunction("y1", "y1", max_deviation=0.0),
        }

        test_df = pd.DataFrame(
            {
                "x": [0, 1, 2],
                "y": [0, 1, 4],
            }
        )

        mapper = TestDataMapper(test_df, self.ideal_df, selected, self.db)
        mapped_df = mapper.map_test_points()

        self.assertEqual(len(mapped_df), 3)
        self.assertTrue((mapped_df["ideal_function"] == "y1").all())
        self.assertTrue((mapped_df["delta_y"] == 0).all())


if __name__ == "__main__":
    unittest.main()
