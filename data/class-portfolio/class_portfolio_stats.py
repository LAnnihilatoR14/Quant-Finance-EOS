"""Class portfolio statistics using a complete daily price CSV.

Input: class_prices_wide.csv, with date, SPY, PEP and all 16 class tickers.
Equal dollars invested on September 1; no rebalancing.
Requires pandas and numpy. Rejects missing data rather than treating gaps as daily returns.
"""
import sys
import numpy as np
import pandas as pd

CLASS = ["ORCL", "SOFI", "CEG", "NVDA", "ELF", "CROX", "JNJ", "WMT", "GILD",
         "NBIX", "LLY", "TTWO", "CVX", "AAPL", "PLTR", "AVGO"]
START = "2026-09-01"
RF_ANNUAL = 0.040486
path = sys.argv[1] if len(sys.argv) > 1 else "class_prices_wide.csv"
px = pd.read_csv(path, parse_dates=["date"]).set_index("date").sort_index()
px.columns = [c.strip().upper() for c in px.columns]
need = CLASS + ["SPY", "PEP"]
if not set(need).issubset(px.columns):
    sys.exit("Missing columns: " + str(set(need)-set(px.columns)))
hold = px.loc[px.index >= START, need]
expected = pd.read_csv("class_prices_template.csv", parse_dates=["date"])
expected = expected.loc[expected.date >= START, "date"]
if hold.index.has_duplicates or list(hold.index) != list(expected):
    sys.exit("Date coverage does not match the complete template.")
if hold.isna().any().any() or (hold <= 0).any().any():
    sys.exit("Missing or invalid prices; complete the dataset first.")

def portfolio_value(tickers):
    shares = (1 / len(tickers)) / hold[tickers].iloc[0]
    return (hold[tickers] * shares).sum(axis=1)

def stats(series, spy_ret):
    r = series.pct_change().dropna()
    vol = r.std() * np.sqrt(252)
    return {"return_pct": (series.iloc[-1] / series.iloc[0] - 1) * 100,
            "volatility_pct": vol * 100,
            "beta_vs_SPY": r.cov(spy_ret) / spy_ret.var(),
            "corr_vs_SPY": r.corr(spy_ret),
            "sharpe": (r.mean() * 252 - RF_ANNUAL) / vol if vol else np.nan,
            "max_drawdown_pct": ((series / series.cummax() - 1).min()) * 100,
            "n_returns": len(r)}

spy_ret = hold["SPY"].pct_change().dropna()
versions = {"Class portfolio (16, actual)": CLASS,
            "Class portfolio with PEP instead of TTWO": [t if t != "TTWO" else "PEP" for t in CLASS],
            "Class portfolio without TTWO (15)": [t for t in CLASS if t != "TTWO"]}
vals = {name: portfolio_value(tk) for name, tk in versions.items()}
vals["SPY"] = hold["SPY"] / hold["SPY"].iloc[0]
summary = pd.DataFrame({k: stats(v, spy_ret) for k, v in vals.items()}).T
print(summary.round(3).to_string())
rets = hold.pct_change().dropna()
rows = []
for t in CLASS + ["PEP"]:
    rest = portfolio_value([c for c in CLASS if c != t]).pct_change().dropna()
    values = stats(hold[t], spy_ret)
    values["corr_vs_rest_of_class"] = rets[t].corr(rest)
    rows.append(pd.Series(values, name=t))
per = pd.DataFrame(rows)
out = pd.DataFrame(vals)
out.join(out.pct_change().add_suffix(" daily return")).to_csv("class_portfolio_daily.csv")
per.to_csv("class_stock_stats.csv")
rets[CLASS + ["PEP", "SPY"]].corr().round(4).to_csv("class_correlation_matrix.csv")
summary.to_csv("class_portfolio_summary.csv")
