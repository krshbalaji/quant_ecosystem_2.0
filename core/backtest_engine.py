class BacktestEngine:

    def __init__(self, data_engine, metrics_engine):
        self.data_engine = data_engine
        self.metrics_engine = metrics_engine

    def run(self):


        print("[BACKTEST] Starting benchmark backtest")

        starting_equity = 100000
        equity = starting_equity
        equity_curve = []
        returns = []

        df = self.data_engine.fetch_multi(["^NSEI"], interval="1d", period="1y")
        df = df["^NSEI"]
        
        if df is None or len(df) < 2:
            print("[BACKTEST] Not enough data")
            return None

        close_prices = df["Close"]

        for i in range(1, len(close_prices)):
            r = (close_prices.iloc[i] / close_prices.iloc[i - 1]) - 1
            returns.append(r)

            equity *= (1 + r)
            equity_curve.append(equity)

        total_return = ((equity / starting_equity) - 1) * 100
        sharpe = self.metrics_engine.calculate_sharpe(returns)
        max_dd = self.metrics_engine.calculate_drawdown(equity_curve)

        print("[BACKTEST] Completed")

        return {
            "total_return": total_return,
            "sharpe": sharpe,
            "max_dd": max_dd
        }