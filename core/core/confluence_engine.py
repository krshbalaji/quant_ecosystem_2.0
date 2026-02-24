class ConfluenceEngine:
    def __init__(self):
        pass

    def calculate_conviction(
        self,
        regime_score,
        structure_score,
        momentum_score,
        volume_score=50,
        pattern_score=50,
        indicator_score=50,
    ):

        weights = {
            "regime": 0.25,
            "structure": 0.20,
            "momentum": 0.20,
            "volume": 0.15,
            "pattern": 0.10,
            "indicator": 0.10,
        }

        total_score = (
            regime_score * weights["regime"]
            + structure_score * weights["structure"]
            + momentum_score * weights["momentum"]
            + volume_score * weights["volume"]
            + pattern_score * weights["pattern"]
            + indicator_score * weights["indicator"]
        )

        return round(total_score, 2)