class MomentumStrategy:
    def __init__(self, window=20):
        self.window = window
        self.position = 0

    def on_data(self, df, idx):
        if idx < self.window:
            return None

        momentum = df['close'].iloc[idx] - df['close'].iloc[idx - self.window]

        if momentum > 0 and self.position <= 0:
            self.position = 1
            return {"side": "buy", "size": 1}

        if momentum < 0 and self.position >= 0:
            self.position = -1
            return {"side": "sell", "size": 1}

        return None