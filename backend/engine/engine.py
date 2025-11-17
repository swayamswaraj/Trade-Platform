class Engine:
    def __init__(self, strategy, portfolio, symbol="TICK"):
        self.strategy = strategy
        self.portfolio = portfolio
        self.symbol = symbol

    def run(self, df):
        trades = []
        timeline = []   # NEW: Track per-tick P&L

        for idx in range(len(df)):
            price = float(df['close'].iloc[idx])
            signal = self.strategy.on_data(df, idx)

            if signal:
                self.portfolio.update_fill(self.symbol, signal["side"], signal["size"], price)
                trades.append({"idx": idx, **signal, "price": price})

            # Append P&L snapshot
            timeline.append({
                "idx": idx,
                "price": price,
                "unrealized": self.portfolio.unrealized_pnl(self.symbol, price),
                "realized": self.portfolio.realized_pnl,
                "exposure": self.portfolio.exposure(self.symbol, price),
                "equity": self.portfolio.total_equity(self.symbol, price)
            })

        return trades, timeline
