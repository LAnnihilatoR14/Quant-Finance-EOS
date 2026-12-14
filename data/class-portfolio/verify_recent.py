"""Reproduce the November 2–December 11 class-risk estimates. Requires pandas/numpy."""
from pathlib import Path
import pandas as pd
import numpy as np
p = Path(__file__).resolve().parent
prices = pd.read_csv(p/'class_recent_adjusted_prices.csv', index_col='date')
w = pd.read_csv(p/'class_dec11_snapshot.csv', index_col='ticker')['dec11_weight_pct']/100
r = prices.pct_change().dropna()
before = r[w.index] @ w
after = before + w['TTWO']*(r.PEP-r.TTWO)
for name, series in [('Before', before), ('After', after)]:
    print(name, 'annualized volatility (%)', series.std()*np.sqrt(252)*100, 'beta', series.cov(r.SPY)/r.SPY.var())
print('PEP correlation with class:', r.PEP.corr(before))
print('PEP weight after full replacement (%):', 100*w['TTWO'])
