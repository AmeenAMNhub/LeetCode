# https://leetcode.com/problems/reshape-data-pivot/
import pandas as pd


def pivotTable(weather: pd.DataFrame) -> pd.DataFrame:
    # Use months as rows and cities as columns.
    return weather.pivot(index="month", columns="city", values="temperature")
