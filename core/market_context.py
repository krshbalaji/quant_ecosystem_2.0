class MarketContext:

    def __init__(self, event_bus):
        self.event_bus = event_bus
        self.volatility = "NORMAL"
        self.event_day = False
        self.global_bias = "NEUTRAL"

    def update_context(self, volatility, event_day, global_bias):
        self.volatility = volatility
        self.event_day = event_day
        self.global_bias = global_bias

        print(f"[MARKET] Volatility: {volatility} | Bias: {global_bias}")

        if event_day:
            print("[MARKET] Event-heavy day detected")
            self.event_bus.publish("HIGH_IMPACT_DAY")

        if volatility == "HIGH":
            self.event_bus.publish("HIGH_VOLATILITY")