# https://leetcode.com/problems/method-chaining/
import pandas as pd


def findHeavyAnimals(animals: pd.DataFrame) -> pd.DataFrame:
    # Filter, sort, and select the name column in one chain.
    return (animals.loc[animals["weight"] > 100]
            .sort_values("weight", ascending=False)[["name"]])
