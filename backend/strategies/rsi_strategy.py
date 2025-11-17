import pandas as pd


class RSIStrategy:
    def __init__(self, period=14, overbought=70, oversold=30):
        self.period = period
        self.overbought = overbought
        self.oversold = oversold
        self.position = 0


    def compute_rsi(self, prices):
        delta = prices.diff()
        gain = (delta.where(delta > 0, 0)).rolling(self.period).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(self.period).mean()
        rs = gain / loss
        return 100 - (100 / (1 + rs))


    def on_data(self, df, idx):
        if idx < self.period:
            return None
        rsi = self.compute_rsi(df['close']).iloc[idx]


        if rsi < self.oversold and self.position <= 0:
            self.position = 1
            return {"side": "buy", "size": 1}


        if rsi > self.overbought and self.position >= 0:
            self.position = -1
            return {"side": "sell", "size": 1}


        return None