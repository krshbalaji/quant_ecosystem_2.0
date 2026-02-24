class OpportunityEngine:

    def __init__(self, event_bus, risk_engine):
        self.event_bus = event_bus
        self.risk_engine = risk_engine
        self.active = False
        self.volatility_flag = False
        self.bias = "NEUTRAL"

        self.event_bus.subscribe("HIGH_VOLATILITY", self.enable_volatility)
        self.event_bus.subscribe("HIGH_IMPACT_DAY", self.enable_event_mode)

    def enable_volatility(self, _=None):
        self.volatility_flag = True

    def enable_event_mode(self, _=None):
        self.active = True

    def evaluate_opportunity(self):
        if self.risk_engine.get_mode() in ["PROTECT", "HALTED"]:
            return False

        if self.volatility_flag or self.active:
            return True

        return False

        if self.market_intel.bias == "BULLISH":
            opportunity_probability = 0.7
        elif self.market_intel.bias == "BEARISH":
            opportunity_probability = 0.5
        else:
            opportunity_probability = 0.4