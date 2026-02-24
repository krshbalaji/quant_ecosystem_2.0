import pandas as pd
import numpy as np


class StructureEngine:
    def __init__(self, lookback=20):
        self.lookback = lookback

    def calculate_structure_score(self, df: pd.DataFrame):
        """
        Returns structure score between 0 and 100
        """

        if len(df) < self.lookback:
            return 50

        recent = df[-self.lookback:]

        highs = recent["High"]
        lows = recent["Low"]

        higher_highs = sum(highs.diff() > 0)
        lower_lows = sum(lows.diff() < 0)

        trend_strength = abs(higher_highs - lower_lows)

        score = min(100, (trend_strength / self.lookback) * 100)

        return round(score, 2)