from typing import Dict

import pandas as pd
from bokeh.plotting import figure, output_file, save
from bokeh.layouts import column
from bokeh.models import Legend

from selector import SelectedIdealFunction


class Visualizer:
    """
    Visualizes:
    - training data
    - selected ideal functions
    - mapped test points
    using Bokeh.
    """

    def __init__(
        self,
        training_df: pd.DataFrame,
        ideal_df: pd.DataFrame,
        mapped_df: pd.DataFrame,
        selected: Dict[str, SelectedIdealFunction],
    ) -> None:
        self.training_df = training_df
        self.ideal_df = ideal_df
        self.mapped_df = mapped_df
        self.selected = selected

    def create_plots(self, output_html: str = "plots.html") -> None:
        output_file(output_html, title="Programming with Python – Plots")

        # Plot 1: training vs selected ideals
        p1 = figure(
            title="Training Data vs Selected Ideal Functions",
            x_axis_label="x",
            y_axis_label="y",
            width=800,
            height=400,
        )

        legend_items = []

        for tcol in ["y1", "y2", "y3", "y4"]:
            r = p1.circle(
                self.training_df["x"],
                self.training_df[tcol],
                size=4,
            )
            legend_items.append((f"training {tcol}", [r]))

        for sel in self.selected.values():
            icol = sel.ideal_col
            r = p1.line(
                self.ideal_df["x"],
                self.ideal_df[icol],
                line_width=2,
            )
            legend_items.append((f"ideal {icol}", [r]))

        legend = Legend(items=legend_items, location="top_left")
        p1.add_layout(legend, "right")

        # Plot 2: mapped test points vs ideals
        p2 = figure(
            title="Mapped Test Points and Ideal Functions",
            x_axis_label="x",
            y_axis_label="y",
            width=800,
            height=400,
        )

        legend_items2 = []

        for sel in self.selected.values():
            icol = sel.ideal_col
            r = p2.line(
                self.ideal_df["x"],
                self.ideal_df[icol],
                line_width=2,
            )
            legend_items2.append((f"ideal {icol}", [r]))

        if not self.mapped_df.empty:
            r_test = p2.triangle(
                self.mapped_df["x"],
                self.mapped_df["y"],
                size=6,
            )
            legend_items2.append(("mapped test points", [r_test]))

        legend2 = Legend(items=legend_items2, location="top_left")
        p2.add_layout(legend2, "right")

        layout = column(p1, p2)
        save(layout)
