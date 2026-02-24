class AllocationEngine:

    def __init__(self):
        self.base_systematic = 0.8
        self.base_opportunity = 0.2

    def adjust_for_volatility(self, volatility):
        if volatility == "HIGH":
            return 0.5, 0.1
        return self.base_systematic, self.base_opportunity

    def adjust_for_strategy_signal(self, signal, current_alloc):

        if signal == "STRONG":
            return min(current_alloc + 0.1, 1.0)

        if signal == "WEAK":
            return max(current_alloc - 0.1, 0.1)

        return current_alloc

    def adjust_allocation(self, daily_pnl):
        if daily_pnl > 2:
            self.systematic = 90
            self.opportunity = 30
        elif daily_pnl < -2:
            self.systematic = 50
            self.opportunity = 10
        else:
            self.systematic = 80
            self.opportunity = 20    