class RiskEngine:

    def __init__(self, event_bus=None):

        self.event_bus = event_bus
        
        # Risk metrics
        self.daily_pnl = 0
        self.max_drawdown = -5

        # Modes
        self.defensive_mode = False
        self.hard_halt = False
        self.halted = False

    # --------------------------------
    # Reset each morning
    # --------------------------------
    def reset_day(self):
        self.daily_pnl = 0
        self.defensive_mode = False
        self.hard_halt = False
        self.halted = False
        print("🔄 Risk engine reset for new day")

    # --------------------------------
    # Update after each trade
    # --------------------------------
    def update_after_trade(self, trade_result):

        self.daily_pnl += trade_result

        # Defensive trigger
        if self.daily_pnl <= -2 and not self.defensive_mode:
            self.defensive_mode = True
            print("[RISK] Switching to DEFENSIVE mode")

        # Hard halt trigger
        if self.daily_pnl <= self.max_drawdown:
            self.hard_halt = True
            self.halted = True
            print("[RISK] Hard halt triggered")
            return True

        return False