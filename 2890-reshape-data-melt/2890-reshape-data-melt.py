# https://leetcode.com/problems/reshape-data-melt/
import pandas as pd


def meltTable(report: pd.DataFrame) -> pd.DataFrame:
    # Keep the product name and turn the quarter columns into rows.
    return report.melt(
        id_vars="product",
        value_vars=["quarter_1", "quarter_2", "quarter_3", "quarter_4"],
        var_name="quarter",
        value_name="sales",
    )
