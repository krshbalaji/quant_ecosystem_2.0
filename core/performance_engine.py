import random


class PerformanceEngine:

    def __init__(self):
        self.trade_history = {}

    # --------------------------------
    # Simulate trade result
    # --------------------------------
    def simulate_trade(self):
        # Random return between -3% and +3%
        return round(random.uniform(-3, 3), 2)

    # --------------------------------
    # Track performance & calculate winrate
    # --------------------------------
    def calculate_winrate(self, strategy_name, trade_result):

        if strategy_name not in self.trade_history:
            self.trade_history[strategy_name] = []

        self.trade_history[strategy_name].append(trade_result)

        trades = self.trade_history[strategy_name]
        wins = [t for t in trades if t > 0]

        winrate = (len(wins) / len(trades)) * 100

        return round(winrate, 2)