# Model verification addendum — December 13, 2026

The attached workbook was inspected directly. Cached Excel formula results were compared with an independent five-year FCFF calculation from the approved inputs and with the numerical references embedded in the available Miami Review website. Claude reported testing the newer website in a browser; that newer code was not supplied here. No financial assumptions were changed.

| Scenario | Excel cell | Cached Excel | Independent calculation | Website reference | Result |
|---|---|---:|---:|---:|---|
| Bear | DCF!B11 | $114.76 | $114.76 | $114.76 | Match |
| Base | DCF!B23 | $160.01 | $160.01 | $160.01 | Match |
| Bull | DCF!B35 | $185.89 | $185.89 | $185.89 | Match |
| Base +1 pp WACC | DCF!B24 | $126.93 | $126.93 | $126.93 | Match |

The workbook implements a five-year FCFF model. On December 14, the student confirmed that the supplied Excel workbook was the DCF template received from class; no separate blank-template comparison has been performed. Base sensitivity center is Sensitivity!D6; base +1 pp is Sensitivity!D8. Calculation uses revenue × operating margin × (1 − tax), plus depreciation, minus capex and incremental working capital; discounts five years of FCFF and terminal value, subtracts net debt and divides by shares. Formula caches were inspected, not recalculated by Excel itself. All four independent calculations agree to the cent.

## Scope and source issues
- Investment measurement window: September 1 to December 11, 2026, 72 prices / 71 returns. August equity prices are absent from the supplied dataset. Do not fill missing observations with synthetic values; label the limitation and keep since-acquisition returns distinct from any full-window risk statistics.
- Replacing TTWO with PEP reduces observed holding volatility from 44.00% to 22.28% and beta from 0.340 to −0.062. This is not proof of diversification of the entire class portfolio. The 50/50 illustration has volatility 27.57% and beta 0.139, with correlation 0.310. Class holdings and weights are unavailable.
- Moody's Baa1/stable TTWO upgrade was reported by Investing.com on December 7, 2026; the agency's action date itself was not independently established. Label as reported December 7 rather than claiming a verified agency action date. Primary source: https://ratings.moodys.com/news-and-research/416471 ; dated secondary report: https://uk.investing.com/news/stock-market-news/moodys-upgrades-taketwo-to-baa1-on-record-grand-theft-auto-vi-launch-5022871 . AI cross-check only; student should open sources personally.
- TTWO September 30 valuation is a quarter-end proxy, not a September 1 purchase-date multiple.
- Source dates distinguish report date, observation date, and access date. Do not fill unknown dates with guesses.
- The supplied verdict is AI-assisted wording confirmed by the student; teacher requires independent authorship. Do not remove disclosure to imply otherwise.

## Class-wide model
Independent pandas calculations from `data/class-portfolio/class_recent_adjusted_prices.csv` and `class_dec11_snapshot.csv` match browser calculations. See `class_recent_metrics.json`. Current weights are estimated from unadjusted entry/latest price ratios and risk uses 28 adjusted-close daily returns, with fixed estimated current weights.


## December 14 final rubric cross-check
Earlier coverage/status statements are historical and superseded by the latest update: six individual series cover August 3–December 11 (derived August adjustment factors remain unverified), and all 16 holdings have 29 daily observations from November 2–December 11. Candidate screening now includes PG, KO and PEP correlations with the current-weight class and the other 15 holdings, using the 28 common daily returns. Correlations with full class: PG 0.175, KO 0.008, PEP 0.181. See `data/class-portfolio/class_candidate_correlations.csv`. No financial assumptions or student decision wording changed.
