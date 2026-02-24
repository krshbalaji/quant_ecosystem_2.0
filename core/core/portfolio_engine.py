class PortfolioEngine:

    def __init__(self, initial_capital=1_000_000):

        self.initial_capital = initial_capital
        self.cash = initial_capital
        self.positions = {}
        self.equity_curve = []
        self.max_equity = initial_capital
        self.max_drawdown = 0

    def update_equity(self, total_value):

        self.equity_curve.append(total_value)

        if total_value > self.max_equity:
            self.max_equity = total_value

        drawdown = (self.max_equity - total_value) / self.max_equity
        self.max_drawdown = max(self.max_drawdown, drawdown)

    def current_equity(self):
        return self.equity_curve[-1] if self.equity_curve else self.initial_capital