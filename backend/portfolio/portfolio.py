from dataclasses import dataclass

@dataclass
class Position:
    size: float = 0.0
    avg_price: float = 0.0

class Portfolio:
    def __init__(self, cash=10000.0):
        self.cash = cash
        self.positions = {}
        self.realized_pnl = 0.0

    def update_fill(self, symbol, side, size, price):
        pos = self.positions.get(symbol, Position())
        qty = size if side == "buy" else -size
        new_size = pos.size + qty

        # If no previous position: set avg price
        if pos.size == 0:
            pos.avg_price = price

        # Same direction (increase position)
        elif pos.size * new_size > 0:
            pos.avg_price = (pos.avg_price * pos.size + price * qty) / new_size

        # Opposite direction (closing position)
        else:
            closed = min(abs(qty), abs(pos.size))
            pnl = closed * (price - pos.avg_price) * (1 if pos.size > 0 else -1)
            self.realized_pnl += pnl

        pos.size = new_size
        self.positions[symbol] = pos
        self.cash -= qty * price

    # NEW — compute unrealized P&L
    def unrealized_pnl(self, symbol, price):
        if symbol not in self.positions:
            return 0.0
        pos = self.positions[symbol]
        return pos.size * (price - pos.avg_price)

    # NEW — total portfolio exposure (= abs(position_value))
    def exposure(self, symbol, price):
        if symbol not in self.positions:
            return 0.0
        pos = self.positions[symbol]
        return abs(pos.size * price)

    # NEW — total equity
    def total_equity(self, symbol, price):
        return (
            self.cash +
            self.realized_pnl +
            self.unrealized_pnl(symbol, price)
        )
