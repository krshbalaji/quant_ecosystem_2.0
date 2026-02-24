import yfinance as yf
import pandas as pd
import os


class DataEngine:

    def __init__(self, cache_dir="data_cache"):
        self.cache_dir = cache_dir
        os.makedirs(cache_dir, exist_ok=True)

    def fetch_symbol(self, symbol, interval="1d", period="5y", use_cache=True):

        cache_file = f"{self.cache_dir}/{symbol}_{interval}_{period}.csv"

        if use_cache and os.path.exists(cache_file):
            print(f"[DATA] Loading cached: {symbol}")
            df = pd.read_csv(cache_file, index_col=0, parse_dates=True)
            df = df.apply(pd.to_numeric, errors="coerce")
            df.dropna(inplace=True)
            return df

        print(f"[DATA] Downloading: {symbol}")

        df = yf.download(
            symbol,
            interval=interval,
            period=period,
            auto_adjust=True,
            progress=False
        )

        # Flatten multi-index columns if they exist
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)

        df = df.apply(pd.to_numeric, errors="coerce")
        df.dropna(inplace=True)

        df.to_csv(cache_file)

        return df

    def fetch_multi(self, symbols, interval="1d", period="5y"):
        data = {}
        for symbol in symbols:
            data[symbol] = self.fetch_symbol(symbol, interval, period)
        return data