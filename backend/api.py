from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from data.generator import random_walk_prices
from strategies.rsi_strategy import RSIStrategy
from strategies.macd_strategy import MACDStrategy
from strategies.momentum_strategy import MomentumStrategy
from portfolio.portfolio import Portfolio
from engine.engine import Engine

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/run")
def run(strategy: str = "rsi"):
    df = random_walk_prices(steps=500)

    if strategy == "rsi":
        strat = RSIStrategy()
    elif strategy == "macd":
        strat = MACDStrategy()
    else:
        strat = MomentumStrategy()

    portfolio = Portfolio()
    engine = Engine(strat, portfolio)
    trades, timeline = engine.run(df)

    return {
        "prices": df['close'].tolist(),
        "trades": trades,
        "timeline": timeline,   # NEW
        "final_equity": portfolio.total_equity("TICK", df['close'].iloc[-1]),
    }
