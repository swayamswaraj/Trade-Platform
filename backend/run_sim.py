from data.generator import random_walk_prices
from strategies.sma_cross import SMACross
from portfolio.portfolio import Portfolio
from engine.engine import Engine

print("Generating synthetic market data...")
df = random_walk_prices(start=100, steps=1000, sigma=1.0)

strategy = SMACross(short=10, long=50)
portfolio = Portfolio(cash=10000)
engine = Engine(strategy, portfolio, symbol="TICK")

print("Running simulation...")
trades = engine.run(df)

print("\n===== Simulation Complete =====")
final_price = df['close'].iloc[-1]
print("Final Price:", final_price)
print("Final Equity:", portfolio.total_equity({"TICK": final_price}))
print("Realized PnL:", portfolio.realized_pnl)
print("Open Positions:", portfolio.positions)
print("Total Trades:", len(trades))
