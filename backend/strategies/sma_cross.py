import pandas as pd

class SMACross:
    """
    Simple Moving Average Crossover Strategy:
    - Buy when short MA crosses above long MA
    - Sell when short MA crosses below long MA
    """
    def __init__(self, short=10, long=50):
        assert short < long
        self.short = short
        self.long = long
        self.position = 0  # -1, 0, +1

    def on_data(self, df: pd.DataFrame, idx: int):
        if idx < self.long:
            return None

        short_ma = df['close'].rolling(self.short).mean().iloc[idx]
        long_ma = df['close'].rolling(self.long).mean().iloc[idx]

        if short_ma > long_ma and self.position <= 0:
            self.position = 1
            return {"side": "buy", "size": 1}

        elif short_ma < long_ma and self.position >= 0:
            self.position = -1
            return {"side": "sell", "size": 1}

        return None
