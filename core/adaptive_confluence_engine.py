import pandas as pd
import numpy as np


class AdaptiveConfluenceEngine:

    def __init__(self):
        self.previous_score = None

    # -------------------------------------------------
    # Helper Indicators
    # -------------------------------------------------

    def _ema(self, series, span):
        return series.ewm(span=span, adjust=False).mean()

    def _atr(self, df, period=14):
        high_low = df["High"] - df["Low"]
        high_close = np.abs(df["High"] - df["Close"].shift())
        low_close = np.abs(df["Low"] - df["Close"].shift())

        ranges = pd.concat([high_low, high_close, low_close], axis=1)
        true_range = ranges.max(axis=1)

        return true_range.rolling(period).mean()

    # -------------------------------------------------
    # Core Adaptive Calculation
    # -------------------------------------------------

    def calculate(self, df, market_bias, volatility_state):

        
        if len(df) < 30:
            return 0, 100, "Insufficient data"

        close = df["Close"]

        # ===============================
        # 1️⃣ Structure Score (Trend)
        # ===============================
        ema20 = self._ema(close, 20)
        ema50 = self._ema(close, 50)

        structure_score = 50

        if ema20.iloc[-1] > ema50.iloc[-1]:
            structure_score += 15
        else:
            structure_score -= 15

        # ===============================
        # 2️⃣ Momentum Score
        # ===============================
        momentum = close.pct_change().rolling(5).mean().iloc[-1]
        momentum_score = 50 + (momentum * 500)

        # ===============================
        # 3️⃣ Volatility Expansion
        # ===============================
        atr_short = self._atr(df, 5).iloc[-1]
        atr_long = self._atr(df, 20).iloc[-1]

        if atr_long == 0 or np.isnan(atr_long):
            vol_ratio = 1
        else:
            vol_ratio = atr_short / atr_long

        if vol_ratio > 1.5:
            vol_adjustment = 10
        elif vol_ratio < 0.8:
            vol_adjustment = -10
        else:
            vol_adjustment = 0

        # ===============================
        # 4️⃣ Regime Drift Detection
        # ===============================
        slope_now = ema20.iloc[-1] - ema20.iloc[-5]
        slope_prev = ema20.iloc[-6] - ema20.iloc[-10]

        if slope_now * slope_prev < 0:
            regime_shift = True
        else:
            regime_shift = False

        regime_adjustment = -10 if regime_shift else 0

        # ===============================
        # Final Confluence Score
        # ===============================
        score = (
            (structure_score * 0.4)
            + (momentum_score * 0.4)
            + (50 * 0.2)
            + vol_adjustment
            + regime_adjustment
        )

        score = max(0, min(100, score))

        # ===============================
        # Dynamic Threshold
        # ===============================
        threshold = 55

        if volatility_state == "HIGH":
            threshold += 5

        if market_bias == "BEARISH":
            threshold += 5

        if regime_shift:
            threshold += 5

        # ===============================
        # Acceleration Adjustment
        # ===============================
        delta = 0
        if self.previous_score is not None:
            delta = score - self.previous_score

        # Acceleration logic
        if delta > 5:
            threshold -= 5     # allow earlier entry
        elif delta < -5:
            threshold += 5     # become more strict

        threshold = max(45, min(75, threshold))

        self.previous_score = score
        
        
        # ===============================
        # Score Momentum Tracking
        # ===============================
        delta = 0
        if self.previous_score is not None:
            delta = score - self.previous_score

        self.previous_score = score

        # ===============================
        # Commentary Engine
        # ===============================
        commentary_lines = []

        commentary_lines.append(f"Market Bias       : {market_bias}")
        commentary_lines.append(f"Volatility State  : {volatility_state}")
        commentary_lines.append(f"Volatility Ratio  : {round(vol_ratio,2)}")
        commentary_lines.append(f"Regime Shift      : {regime_shift}")
        commentary_lines.append(f"Score Momentum    : {round(delta,2)}")
        commentary_lines.append(f"Confluence Score  : {round(score,2)}")
        commentary_lines.append(f"Threshold         : {threshold}")

        if score >= threshold:
            commentary_lines.append("Assessment        : Strong alignment — trade permitted.")
        else:
            commentary_lines.append("Assessment        : Conviction building — waiting for confirmation.")

        commentary = "\n".join(commentary_lines)

        return round(score, 2), threshold, commentary