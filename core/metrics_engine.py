import numpy as np


class MetricsEngine:

    def calculate_sharpe(self, returns):
        if len(returns) == 0:
            return 0.0

        returns = np.array(returns)

        mean_return = np.mean(returns)
        std_return = np.std(returns)

        if std_return == 0:
            return 0.0

        sharpe = (mean_return / std_return) * np.sqrt(252)
        return sharpe

    def calculate_drawdown(self, equity_curve):
        if len(equity_curve) == 0:
            return 0.0

        peak = equity_curve[0]
        max_dd = 0

        for value in equity_curve:
            if value > peak:
                peak = value

            dd = (peak - value) / peak
            if dd > max_dd:
                max_dd = dd

        return max_dd * 100