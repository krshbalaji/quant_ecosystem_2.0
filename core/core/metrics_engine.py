import numpy as np


class MetricsEngine:

    def __init__(self, equity_curve):

        self.equity_curve = equity_curve

    def total_return(self):

        return (
            self.equity_curve[-1] / self.equity_curve[0] - 1
        ) * 100

    def sharpe_ratio(self):

        returns = np.diff(self.equity_curve) / self.equity_curve[:-1]
        return np.mean(returns) / np.std(returns) * np.sqrt(252)

    def max_drawdown(self):

        peak = self.equity_curve[0]
        max_dd = 0

        for value in self.equity_curve:
            peak = max(peak, value)
            dd = (peak - value) / peak
            max_dd = max(max_dd, dd)

        return max_dd * 100