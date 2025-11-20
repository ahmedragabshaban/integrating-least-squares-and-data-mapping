import math
from dataclasses import dataclass
from typing import Dict, List

import pandas as pd

from exceptions import DataValidationError


@dataclass
class SelectedIdealFunction:
    """
    Holds mapping from a training column (y1..y4) to an ideal column (y1..y50)
    and the maximum deviation between them on training data.
    """
    train_col: str
    ideal_col: str
    max_deviation: float


class IdealFunctionSelector:
    """
    Selects the best 4 ideal functions for the 4 training functions
    based on least squares (sum of squared deviations).
    """

    def __init__(self, training_df: pd.DataFrame, ideal_df: pd.DataFrame) -> None:
        self.training_df = training_df
        self.ideal_df = ideal_df

    def _get_train_cols(self) -> List[str]:
        cols = [c for c in self.training_df.columns if c.startswith("y")]
        if len(cols) < 4:
            raise DataValidationError(
                "Training data must contain at least 4 y-columns (y1..y4)."
            )
        # strictly use the first four
        return cols[:4]

    def _get_ideal_cols(self) -> List[str]:
        # كل الأعمدة ماعدا x في ideal.csv
        return [c for c in self.ideal_df.columns if c != "x"]

    def select_best_ideals(self) -> Dict[str, SelectedIdealFunction]:
        """
        For each training column y1..y4:
          - find ideal column minimizing SSE
          - compute max absolute deviation for that pair
        """
        train_cols = self._get_train_cols()
        ideal_cols = self._get_ideal_cols()

        # Merge on x, ensuring suffixes for overlapping column names
        merged = self.training_df.merge(
            self.ideal_df, on="x", suffixes=("_tr", "_id")
        )
        if merged.empty:
            raise DataValidationError(
                "No overlapping x-values between training and ideal data."
            )

        # Determine the effective merged column name for each ideal function
        ideal_merged_name: Dict[str, str] = {}
        for icol in ideal_cols:
            if f"{icol}_id" in merged.columns:
                ideal_merged_name[icol] = f"{icol}_id"
            elif icol in merged.columns:
                ideal_merged_name[icol] = icol
            else:
                continue

        if not ideal_merged_name:
            raise DataValidationError("No ideal columns found after merging.")

        result: Dict[str, SelectedIdealFunction] = {}

        for tcol in train_cols:
            best_ideal = None
            best_error = math.inf
            best_max_dev = math.inf

            train_values = merged[f"{tcol}_tr"]

            for icol, mname in ideal_merged_name.items():
                ideal_values = merged[mname]
                diff = train_values - ideal_values
                sse = float((diff ** 2).sum())
                if sse < best_error:
                    best_error = sse
                    best_max_dev = float(diff.abs().max())
                    best_ideal = icol

            if best_ideal is None:
                raise DataValidationError(
                    f"Could not determine ideal function for {tcol}."
                )

            result[tcol] = SelectedIdealFunction(
                train_col=tcol,
                ideal_col=best_ideal,
                max_deviation=best_max_dev,
            )

        return result
