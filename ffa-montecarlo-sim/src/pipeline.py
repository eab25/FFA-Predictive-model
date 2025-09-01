import numpy as np
import pandas as pd

def run_pipeline(hist_df, tenors, delivery_month, n_paths=5000, seed=42):
    np.random.seed(seed)
    fwd0 = hist_df[tenors].iloc[-1].values
    T = 252
    sim = np.tile(fwd0, (n_paths, 1)) * np.exp(
        np.random.normal(scale=0.1, size=(n_paths, len(fwd0)))
    )
    avg_settle = sim
    payoff = avg_settle - fwd0
    port = payoff.sum(axis=1)
    var95 = np.quantile(port, 0.05)
    cvar95 = port[port <= var95].mean()
    return {
        "fwd0": fwd0,
        "avg_settle": avg_settle,
        "VaR95": var95,
        "CVaR95": cvar95,
    }
