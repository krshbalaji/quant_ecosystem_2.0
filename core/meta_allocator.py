class MetaAllocator:

    def allocate(self, regime):

        base_weights = {
            "TRENDING_BULL": {
                "Trend": 0.6,
                "MeanReversion": 0.2,
                "Scalping": 0.2
            },
            "BEAR": {
                "Trend": 0.1,
                "MeanReversion": 0.5,
                "Scalping": 0.4
            },
            "HIGH_VOL": {
                "Trend": 0.2,
                "MeanReversion": 0.5,
                "Scalping": 0.3
            },
            "SIDEWAYS": {
                "Trend": 0.3,
                "MeanReversion": 0.4,
                "Scalping": 0.3
            }
        }

        return base_weights.get(regime, {})