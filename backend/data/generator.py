import numpy as np
import pandas as pd


def random_walk_prices(start=100.0, steps=1000, mu=0.0, sigma=0.5, seed=42):
    rng = np.random.default_rng(seed)
    returns = rng.normal(loc=mu, scale=sigma, size=steps)
    price = start * np.exp(np.cumsum(returns / 100))
    return pd.DataFrame({"close": price})