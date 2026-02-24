from core.market_intelligence import MarketIntelligence


class SystemGuardian:

    def __init__(self, event_bus, risk_engine, market_intel, strategy_manager):
        self.event_bus = event_bus
        self.risk_engine = risk_engine
        self.market_intel = market_intel
        self.strategy_manager = strategy_manager

    def morning_check(self):
        print("\n🛠  [GUARDIAN] Starting 7:30 System Diagnostic")

        self._check_strategy_integrity()
        self._check_risk_status()
        self._reset_intraday_flags()

        # 8:30 pre-market intelligence
        self.market_intel.pre_market_analysis()

        print("🟢 [GUARDIAN] System Ready For Market\n")
    
    def activate_initial_strategies(self, strategy_manager):
        
        for name in strategy_manager.strategies.keys():
            strategy_manager.promote(name, "LIVE")

    def _check_strategy_integrity(self):
        for name, data in self.strategy_manager.strategies.items():
            if data["state"] == "LIVE" and data["winrate"] == 0:
                print(f"⚠ Strategy {name} has no performance data")

            if data["state"] == "SUSPENDED":
                print(f"⚠ Strategy {name} suspended from previous session")

    def _check_risk_status(self):
        if self.risk_engine.defensive_mode:
            print("⚠ Defensive trading mode active")

        if self.risk_engine.halted:
            print("🛑 Trading halted by Risk Engine")

        if self.risk_engine.daily_pnl < 0:
            print("⚠ Previous day drawdown detected")

    def _reset_intraday_flags(self):
        self.risk_engine.daily_drawdown = 0
        self.risk_engine.consecutive_losses = 0
        self.risk_engine.mode = "NORMAL"
        print("🔄 Risk engine reset for new day")