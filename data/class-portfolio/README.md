# Class portfolio data: recovered for the Quant Finance EOS project

Recovered on Dec 13, 2026 from Andres's earlier Catalyst Desk chat (Oct 2026) and the class
**Portfolio Monitor** artifact. Missing observations are not fabricated.

## What was recovered

### Class portfolio composition: 16 stocks — `class_holdings.csv`

ORCL, SOFI, CEG, NVDA, ELF, CROX, JNJ, WMT, GILD, NBIX, LLY, TTWO, CVX, AAPL, PLTR, AVGO.

Acquisition date: September 1, 2026. Acquisition prices are September 1 closing prices recorded in the class Portfolio Monitor screenshot. The seven available Monitor dataset checks (AAPL, CEG, AVGO, CROX, CVX, ELF, GILD) agreed. TTWO's 216.68 matches the original September 1 price. Student names are omitted.

### Weights — `class_portfolio_weights.csv`

Equal initial dollar weights (6.25% each) are inferred, not documented. September 9 weights agree within 0.05 percentage points with the equal-dollar buy-and-hold calculation. Share quantities and dollar amounts were unavailable. Confirm actual portfolio composition and weighting with the teacher.

### Historical prices — `class_historical_prices.csv`

| Ticker(s) | Dates available | Price type | Source |
|---|---|---|---|
| 15 class stocks excluding TTWO | Sep 1 and Sep 9 only | Unadjusted close | Portfolio Monitor screenshots |
| TTWO | Sep 1–Dec 11 (72 sessions) | Close; no dividend | Excel STOCKHISTORY; Dec 9–11 Stock Analysis |
| SPY | Sep 1–Dec 11 | Adjusted close | Yahoo Finance; Dec 9–11 Stock Analysis |
| PEP | Sep 1–Dec 11 | Adjusted close | Yahoo Finance screenshots |

The original wide series is included in `original_TTWO_SPY_XLC_PEP_daily.csv`.

The older export lacks daily prices for the other 15 stocks except September 1 and 9. The August 7–September 4 Portfolio Monitor artifact was not exported. Earlier race-tab results used stale September data and are not reliable.

### Later recovery

The project subsequently recovered the November 2–December 11 class adjusted-price series (29 sessions) and December 11 raw closing-price snapshots. These are in `class_recent_adjusted_prices.csv` and `class_dec11_snapshot.csv`; `class_recent_metrics.json` and `class_candidate_correlations.csv` document the short-window results. Run `python verify_recent.py` to reproduce the fixed-weight risk comparison. The full August–December class series remains missing.

### Complete the full data window

In a blank Microsoft 365 Excel sheet use the columns in `class_prices_template.csv`.

- A2: `=STOCKHISTORY("SPY",DATE(2026,8,3),DATE(2026,12,11),0,0,0,1)`
- C2: `=STOCKHISTORY("PEP",DATE(2026,8,3),DATE(2026,12,11),0,0,1)`
- D2 through S2: same formula as C2 with each class ticker.
- Format dates yyyy-mm-dd and save the completed sheet as `class_prices_wide.csv`.

STOCKHISTORY returns unadjusted closes. Use consistent price treatment and disclose the exclusion of dividends, or obtain adjusted prices from a consistent source.

Run `python class_portfolio_stats.py` with pandas and numpy to compare equal-dollar buy-and-hold portfolios from September 1, including a hypothetical replacement of TTWO with PEP. The separate November–December test uses estimated fixed December weights, not this buy-and-hold methodology.

### Transfer note

Text datasets in this repository were transferred or reconstructed from the embedded publication data and original project records. Numerical values are preserved to their documented precision; formatting may differ from the ZIP originals.
