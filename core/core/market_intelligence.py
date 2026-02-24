import random


class MarketIntelligence:

    def __init__(self, event_bus):
        self.event_bus = event_bus
        self.volatility = "NORMAL"
        self.bias = "NEUTRAL"
        self.high_impact_day = False

    def pre_market_analysis(self):
        print("🌍 [INTEL] Running global market analysis")

        self.volatility = random.choice(["NORMAL", "HIGH"])
        self.bias = random.choice(["BULLISH", "BEARISH", "NEUTRAL"])
        self.high_impact_day = random.choice([True, False])

        print(f"🌍 Volatility: {self.volatility}")
        print(f"🌍 Bias: {self.bias}")

        if self.high_impact_day:
            print("🌍 High impact event day detected")
            self.event_bus.emit("HIGH_IMPACT_DAY")