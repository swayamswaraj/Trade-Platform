class MACDStrategy:
    def __init__(self, fast=12, slow=26, signal=9):
        self.fast = fast
        self.slow = slow
        self.signal = signal
        self.position = 0

    def on_data(self, df, idx):
        if idx < self.slow:
            return None

        close = df['close']
        ema_fast = close.ewm(span=self.fast).mean()
        ema_slow = close.ewm(span=self.slow).mean()
        macd = ema_fast - ema_slow
        signal_line = macd.ewm(span=self.signal).mean()

        if macd.iloc[idx] > signal_line.iloc[idx] and self.position <= 0:
            self.position = 1
            return {"side": "buy", "size": 1}

        if macd.iloc[idx] < signal_line.iloc[idx] and self.position >= 0:
            self.position = -1
            return {"side": "sell", "size": 1}

        return None