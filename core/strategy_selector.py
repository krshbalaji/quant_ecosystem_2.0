class StrategySelector:

    def __init__(self, strategy_manager):
        self.strategy_manager = strategy_manager
        self.max_per_type = 2

    def select_top_strategies(self):
        grouped = {}

        for name, data in self.strategy_manager.strategies.items():
            if data["state"] != "LIVE":
                continue

            if data["winrate"] < self.strategy_manager.winrate_threshold:
                continue

            trade_type = data["trade_type"]
            grouped.setdefault(trade_type, []).append((name, data["winrate"]))

        selected = []

        for trade_type, strategies in grouped.items():
            strategies.sort(key=lambda x: x[1], reverse=True)
            top = strategies[:self.max_per_type]

            for name, _ in top:
                selected.append(name)

        return selected