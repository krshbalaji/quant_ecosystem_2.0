import pandas as pd
import numpy as np


class BacktestEngine:

    def __init__(self, data, portfolio):
        self.data = data
        self.portfolio = portfolio

    def run(self):

        print("[BACKTEST] Starting trend + regime + vol backtest")

        # --- Build close matrix ---
        close_prices = []

        for symbol, df in self.data.items():
            close_prices.append(df["Close"].rename(symbol))

        combined = pd.concat(close_prices, axis=1).dropna()

        # --- Regime Filter (^NSEI as market proxy) ---
        market = combined["^NSEI"]
        market_200 = market.rolling(200).mean()

        # --- Trend signals ---
        signals = pd.DataFrame(index=combined.index)

        for symbol in combined.columns:

            price = combined[symbol]
            sma50 = price.rolling(50).mean()
            sma200 = price.rolling(200).mean()

            trend_signal = sma50 > sma200
            regime_signal = market > market_200

            signals[symbol] = trend_signal & regime_signal

        # --- Compute returns ---
        returns = combined.pct_change().dropna()
        signals = signals.shift(1).loc[returns.index]

        # --- Backtest loop ---
        for date in returns.index:

            active_positions = signals.loc[date]
            daily_returns = returns.loc[date]

            if active_positions.sum() == 0:
                self.portfolio.update_equity(self.portfolio.current_equity())
                continue

            active_symbols = active_positions[active_positions].index
            active_returns = daily_returns[active_symbols]

            # 20-day rolling volatility
            rolling_vol = returns[active_symbols].rolling(20).std().loc[date]

            rolling_vol = rolling_vol.replace(0, np.nan).dropna()
            active_returns = active_returns[rolling_vol.index]

            if len(active_returns) == 0:
                self.portfolio.update_equity(self.portfolio.current_equity())
                continue

            weights = 1 / rolling_vol
            weights = weights / weights.sum()

            portfolio_return = (active_returns * weights).sum()

            equity = self.portfolio.current_equity()
            new_equity = equity * (1 + portfolio_return)

            self.portfolio.update_equity(new_equity)

        print("[BACKTEST] Completed")