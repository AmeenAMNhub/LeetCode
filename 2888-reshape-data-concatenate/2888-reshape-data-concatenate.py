# https://leetcode.com/problems/reshape-data-concatenate/
import pandas as pd

def concatenateTables(df1: pd.DataFrame, df2: pd.DataFrame) -> pd.DataFrame:
    # Stack rows from df1 first, then df2, with a fresh index.
    return pd.concat((df1, df2), axis=0, ignore_index=True)
