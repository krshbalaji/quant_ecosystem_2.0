class CommentaryEngine:

    def generate(self, regime, strategy_weights, benchmark_return, strategy_return):

        commentary = []

        commentary.append(f"Market Regime Detected : {regime}")

        if strategy_return < benchmark_return:
            commentary.append(
                "Performance under benchmark. Consider adjusting exposure or loosening filters."
            )

        if regime == "HIGH_VOL":
            commentary.append(
                "High volatility detected. Favor mean reversion and reduce breakout exposure."
            )

        if regime == "TRENDING_BULL":
            commentary.append(
                "Bull trend confirmed. Increase trend strategy weight."
            )

        commentary.append(f"Strategy Weights Applied: {strategy_weights}")

        return commentary