import numpy as np


class RegimeEngine:

    def __init__(self, market_series):

        self.market = market_series

    def detect(self):

        sma200 = self.market.rolling(200).mean()
        vol = self.market.pct_change().rolling(20).std()

        current_price = self.market.iloc[-1]
        current_sma200 = sma200.iloc[-1]
        current_vol = vol.iloc[-1]

        if current_price > current_sma200 and current_vol < 0.02:
            return "TRENDING_BULL"

        elif current_price < current_sma200:
            return "BEAR"

        elif current_vol > 0.025:
            return "HIGH_VOL"

        else:
            return "SIDEWAYS"