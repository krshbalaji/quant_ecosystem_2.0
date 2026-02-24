import random
from core.structure_engine import StructureEngine
from core.momentum_engine import MomentumEngine
from core.adaptive_confluence_engine import AdaptiveConfluenceEngine

class ExecutionEngine:

    def __init__(
        self,
        strategy_manager,
        risk_engine,
        capital_allocator,
        confluence_engine,
        market_intel,
        data_engine,
        full_df
    ):
        self.strategy_manager = strategy_manager
        self.risk_engine = risk_engine
        self.capital_allocator = capital_allocator
        self.confluence_engine = confluence_engine
        self.market_intel = market_intel
        self.data_engine = data_engine
        self.full_df = full_df
        
        self.drawdown = 0
        self.current_index = 50  # start after minimum candles
        self.halted = False

        self.structure_engine = StructureEngine()
        self.momentum_engine = MomentumEngine()
        
            
        
    # --------------------------------
    # Main trading loop
    # --------------------------------
    def run_cycle(self):
        
        if self.current_index >= len(self.full_df):
            print("📉 End of simulation data.")
            return

        df = self.full_df.iloc[:self.current_index]
        self.current_index += 1

        score, threshold, commentary = self.confluence_engine.calculate(
            df,
            self.market_intel.bias,
            self.market_intel.volatility
        )

        score, threshold, commentary = self.confluence_engine.calculate(
            df,
            self.market_intel.bias,
            self.market_intel.volatility
        )
        
        print(f"[CONFLUENCE] Score: {score}")
        print("\n[COMMENTARY]")
        print(commentary)

        if score < threshold:
            print("[FILTER] Skipping trade due to low conviction.")
            return
        
        if self.halted:
            print("🛑 Trading halted — ending session.")
            return

        print("\n[EXECUTION] New trading cycle")

        sys_cap, opp_cap = self.capital_allocator.allocate()
        print(f"[CAPITAL] Systematic: {sys_cap}% | Opportunity: {opp_cap}%")

        # -----------------------------
        # Stage 4 — Institutional Defensive Profile
        # -----------------------------
        if self.drawdown > 0.08:
            sys_cap *= 0.6
            opp_cap *= 0.6
            print("[INSTITUTIONAL] Severe drawdown — exposure reduced 40%")

        elif self.drawdown > 0.05:
            sys_cap *= 0.8
            opp_cap *= 0.8
            print("[INSTITUTIONAL] Moderate drawdown — exposure reduced 20%")    

        live_strategies = self.strategy_manager.get_live_strategies()

        if not live_strategies:
            print("[EXECUTION] No live strategies")
            return

        for name, data in live_strategies.items():

            print(f"Running {name}")

            # Simulate trade
            trade_result = self.performance_engine.simulate_trade()
            print(f"Trade Result: {trade_result:.2f}%")

            # Update risk
            halt_requested = self.risk_engine.update_after_trade(trade_result)

            if halt_requested:
                print("[EXECUTION] Trading HALTED by Risk Engine")
                self.halted = True
                return

            # Update performance stats
            new_winrate = self.performance_engine.calculate_winrate(
                name,
                trade_result
            )

            self.strategy_manager.update_performance(
                name,
                new_winrate,
                trade_result
            )

        print("[EXECUTION] Cycle complete")

        # -----------------------------
        # Update Institutional Drawdown
        # -----------------------------
        if self.peak_equity > 0:
            self.drawdown = (self.peak_equity - self.equity) / self.peak_equity