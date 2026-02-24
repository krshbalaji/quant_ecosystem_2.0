class StrategyManager:

    def __init__(self, event_bus=None):
        self.strategies = {}
        self.event_bus = event_bus

    # -----------------------------
    # Register new strategy
    # -----------------------------
    def register(self, name, category):
        self.strategies[name] = {
            "category": category,
            "state": "REGISTERED",
            "winrate": 0,
            "avg_return": 0,
            "trade_count": 0
        }
        print(f"[STRATEGY] Registered {name} ({category})")

    # -----------------------------
    # Promote / change state
    # -----------------------------
    def promote(self, name, new_state):
        if name in self.strategies:
            self.strategies[name]["state"] = new_state
            print(f"[STRATEGY] {name} moved to {new_state}")

            if self.event_bus:
                self.event_bus.emit(
                    "strategy_state_changed",
                    {"name": name, "state": new_state}
                )

    # -----------------------------
    # Update performance stats
    # -----------------------------
    def update_performance(self, name, winrate, last_trade):

        if name not in self.strategies:
            return

        data = self.strategies[name]

        data["winrate"] = winrate
        data["avg_return"] = last_trade
        data["trade_count"] += 1

    # -----------------------------
    # Get live strategies
    # -----------------------------
    def get_live_strategies(self):
        return {
            name: data
            for name, data in self.strategies.items()
            if data["state"] == "LIVE"
        }

    # -----------------------------
    # Snapshot (debug)
    # -----------------------------
    def snapshot(self):
        return self.strategies