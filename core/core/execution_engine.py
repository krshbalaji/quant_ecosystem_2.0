import random
from core.structure_engine import StructureEngine
from core.momentum_engine import MomentumEngine
from core.confluence_engine import ConfluenceEngine

class ExecutionEngine:

    def __init__(
        self,
        strategy_manager,
        risk_engine,
        performance_engine,
        market_intel,
        capital_allocator,
        data_engine
    ):
        self.strategy_manager = strategy_manager
        self.risk_engine = risk_engine
        self.performance_engine = performance_engine
        self.market_intel = market_intel
        self.capital_allocator = capital_allocator
        self.data_engine = data_engine

        self.halted = False

        self.structure_engine = StructureEngine()
        self.momentum_engine = MomentumEngine()
        self.confluence_engine = ConfluenceEngine()


    # --------------------------------
    # Main trading loop
    # --------------------------------
    def run_cycle(self):
        
        data = self.data_engine.fetch_multi(["^NSEI"], interval="5m", period="30d")
        df = data["^NSEI"]

        structure_score = self.structure_engine.calculate_structure_score(df)
        momentum_score = self.momentum_engine.calculate_momentum_score(df)

        regime_score = 70 if market_bias == "BULLISH" else 40

        conviction = self.confluence_engine.calculate_conviction(
            regime_score,
            structure_score,
            momentum_score,
        )

        print(f"[CONFLUENCE] Score: {conviction}")

        if conviction > 65:
            execute_trade()
        else:
            print("[FILTER] Conviction too low, skipping trade.")
        
        
        if self.halted:
            print("🛑 Trading halted — ending session.")
            return

        print("\n[EXECUTION] New trading cycle")

        sys_cap, opp_cap = self.capital_allocator.allocate()
        print(f"[CAPITAL] Systematic: {sys_cap}% | Opportunity: {opp_cap}%")

        live_strategies = self.strategy_manager.get_live_strategies()

        if not live_strategies:
            print("[EXECUTION] No live strategies")
            return

        for name, data in live_strategies.items():

            print(f"Running {name}")

            # Simulate trade
            trade_result = self.performance_engine.simulate_trade()
            print(f"Trade Result: {trade_result}%")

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