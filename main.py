from core.event_bus import EventBus
from core.strategy_manager import StrategyManager
from core.performance_engine import PerformanceEngine
from core.risk_engine import RiskEngine
from core.capital_allocator import CapitalAllocator
from core.market_intelligence import MarketIntelligence
from core.execution_engine import ExecutionEngine
from core.system_guardian import SystemGuardian
from core.data_engine import DataEngine
from core.adaptive_confluence_engine import AdaptiveConfluenceEngine

# ----------------------------------------
# DATA FETCH (ONE TIME ONLY)
# ----------------------------------------

data_engine = DataEngine()

data_dict = data_engine.fetch_multi(
    ["^NSEI"],
    interval="5m",
    period="30d"
)

full_df = data_dict["^NSEI"]

print(full_df.tail())

def main():

    print("🔥 Quant EcoSystem 2.0 Booting...")
    print("Initializing intelligent core...\n")

    # Event system
    event_bus = EventBus()

    # Core engines
    strategy_manager = StrategyManager(event_bus)
    performance_engine = PerformanceEngine()
    risk_engine = RiskEngine(event_bus)
    capital_allocator = CapitalAllocator(risk_engine)
    market_intel = MarketIntelligence(event_bus)

    # Guardian
    guardian = SystemGuardian(
        event_bus,
        risk_engine,
        market_intel,
        strategy_manager
    )

    guardian.morning_check()
    risk_engine.reset_day()

    # Register strategies
    strategy_manager.register("Alpha", "Intraday")
    strategy_manager.register("Beta", "Swing")
    strategy_manager.register("Gamma", "Scalping")

    guardian.activate_initial_strategies(strategy_manager)

    # ✅ CREATE CONFLUENCE ENGINE HERE
    confluence_engine = AdaptiveConfluenceEngine()

    # ✅ NOW CREATE EXECUTION ENGINE
    execution_engine = ExecutionEngine(
        strategy_manager,
        risk_engine,
        capital_allocator,
        confluence_engine,
        market_intel,
        data_engine,
        full_df
    )

    for _ in range(5):
        if execution_engine.halted:
            print("🛑 Trading halted — ending session.")
            break
        execution_engine.run_cycle()

    print("✅ Intelligent core operational.")

   
if __name__ == "__main__":
    main()


from core.backtest_engine import BacktestEngine
from core.metrics_engine import MetricsEngine

symbols = [
    "^NSEI",
    "^NSEBANK",
    "RELIANCE.NS",
    "HDFCBANK.NS"
]

metrics_engine = MetricsEngine()


backtest_engine = BacktestEngine(
    data_engine,
    metrics_engine
)



results = backtest_engine.run()

if results:
    print("\n========== BACKTEST SUMMARY ==========")
    print(f"Total Return   : {results['total_return']:.2f}%")
    print(f"Sharpe Ratio   : {results['sharpe']:.2f}")
    print(f"Max Drawdown   : {results['max_dd']:.2f}%")
    print("======================================\n")