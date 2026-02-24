import numpy as np


class MomentumEngine:
    def __init__(self, window=10):
        self.window = window

    def calculate_momentum_score(self, df):
        if len(df) < self.window:
            return 50

        close = df["Close"]

        start_price = close.iloc[-self.window]
        end_price = close.iloc[-1]

        slope = (end_price - start_price) / self.window

        atr = (df["High"] - df["Low"]).rolling(self.window).mean().iloc[-1]

        if atr == 0:
            return 50

        normalized_slope = slope / atr

        score = min(100, abs(normalized_slope) * 50)

        return round(score, 2)