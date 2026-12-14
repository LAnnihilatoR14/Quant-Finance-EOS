# Source register and technical cross-check

SOURCE CROSS-CHECK — December 13, 2026
Technical audit, not the student build log or written verdict.

MATCHED: Dec 9–11 TTWO/SPY/XLC prices (240.51/225.80/231.96; 724.75/703.50/705.29; 111.34/109.53/110.98). Sources: https://stockanalysis.com/stocks/ttwo/history/ ; https://stockanalysis.com/etf/spy/history/ ; https://stockanalysis.com/etf/xlc/history/
MATCHED: PEP/KO/KDP/MDLZ forward PE and EV/EBITDA 15.82/11.76, 27.14/24.71, 13.45/14.57, 19.56/14.22 (Stock Analysis statistics, Dec 11 closes).
MATCHED: PEP cash-flow D&A $4.176B, OCF $14.569B, FCF $10.471B; FY2023–25 dividends $6.682B/$7.229B/$7.638B; TTM $7.881B. https://stockanalysis.com/stocks/pep/financials/cash-flow-statement/
MATCHED: PEP A+/A1 stable ratings (October 9 EUR senior notes, not assumed USD borrowing yield). https://www.sec.gov/Archives/edgar/data/77476/000110465926115063/tm2626837d3_fwp.htm
MATCHED: FRED Dec 10 DGS10 4.93%, DTB3 4.25%, released Dec 11. https://fred.stlouisfed.org/series/DGS10 ; https://fred.stlouisfed.org/series/DTB3
INDEXED MATCH: Yahoo 5Y monthly beta TTWO 0.82, PEP 0.31. Yahoo direct access limited. NTES 10.74/7.80, TTWO Sep 30 28.42/34.83. Yahoo current TTWO 19.33/42.19, not original Dec 9 23.72/42.20.
DISCREPANCY: Stock Analysis TTWO 21.18/61.61, NTES 11.29/6.68; provider-dependent ratios. PEP 1.364B balance-sheet shares vs 1.38B statistics page; keep dated balance-sheet input. D&A $4.176B cash-flow vs $3.407B EBITDA definition; keep approved 4.25% forecast proxy. No valuation assumption changed.
MATCHED: TTWO Q2 bookings $1.60B, -18%, FY27 guide $8.0–8.2B; recurrent spending 81% of bookings, not revenue. https://www.sec.gov/Archives/edgar/data/946581/000162828026072175/ttwo2q27earningsrelease.htm
MATCHED: PEP Q3 reported sales +5.6%, organic +3.1%, GAAP EPS +17%, core EPS +2%. https://www.sec.gov/Archives/edgar/data/77476/000007747626000050/q320268-kxexhibit991.htm
PENDING: exact dates for historical Nintendo/Sony ratios and original TTWO balance-sheet collection; student review of all sources and screenshot transcription. No claim of independent student verification. Public playback and deployment pending.


## Credit rating addendum
Moody’s Baa1/stable upgrade was reported December 7, 2026 by [Investing.com](https://uk.investing.com/news/stock-market-news/moodys-upgrades-taketwo-to-baa1-on-record-grand-theft-auto-vi-launch-5022871). [Moody’s indexed action](https://ratings.moodys.com/news-and-research/416471). The agency action date is not independently established. The date is the secondary reporting date, not the agency action date.

## Coverage
Equity observations: Sep 1–Dec 11, 72 prices / 71 returns. August equity prices are absent. Treasury CSV is the five supplied observed points, not Claude’s reported full daily download. All source observations are as supplied; original source confirmation is the student’s responsibility.

See the embedded site source register for individual links and dates.

## Class portfolio recovery and August extension
The supplied class-portfolio.zip is preserved in data/class-portfolio/ as its component files. All 16 holdings and Sep 1/Sep 9 snapshots are recovered; TTWO duplicate entry agrees exactly. Equal weights of 6.25% are inferred, not confirmed. Sep 1–9 class price return is +1.74%, equal initial dollars. 15 holdings lack the daily series needed for full class risk. No missing observations are fabricated. The class calculator accepts a complete 93-row CSV, requires consistent price convention, and simulates a historical replacement from acquisition, not a realized trade. For an immediate December trade current weights would need to be calculated. Sector exposure is an initial equal-weight scenario. Use class_prices_template.csv and original README for the Excel retrieval steps. The augmented six-series risk panel uses the separately retrieved August closes with September adjustment-factor alignment; verify corporate actions. All original valuation assumptions and verdicts are unchanged.

## December 14 class portfolio extension
Adjusted close observations (Nov 2–Dec 11, 2026) transcribed from Stock Analysis historical tables, which identify S&P Global Market Intelligence as provider. Accessed Dec 14, 2026. TTWO, PEP and SPY reused from existing project daily files. Cross-provider adjusted-price conventions may differ; check before submission.
- [ORCL historical prices](https://stockanalysis.com/stocks/orcl/history/)
- [SOFI historical prices](https://stockanalysis.com/stocks/sofi/history/)
- [CEG historical prices](https://stockanalysis.com/stocks/ceg/history/)
- [NVDA historical prices](https://stockanalysis.com/stocks/nvda/history/)
- [ELF historical prices](https://stockanalysis.com/stocks/elf/history/)
- [CROX historical prices](https://stockanalysis.com/stocks/crox/history/)
- [JNJ historical prices](https://stockanalysis.com/stocks/jnj/history/)
- [WMT historical prices](https://stockanalysis.com/stocks/wmt/history/)
- [GILD historical prices](https://stockanalysis.com/stocks/gild/history/)
- [NBIX historical prices](https://stockanalysis.com/stocks/nbix/history/)
- [LLY historical prices](https://stockanalysis.com/stocks/lly/history/)
- [CVX historical prices](https://stockanalysis.com/stocks/cvx/history/)
- [AAPL historical prices](https://stockanalysis.com/stocks/aapl/history/)
- [PLTR historical prices](https://stockanalysis.com/stocks/pltr/history/)
- [AVGO historical prices](https://stockanalysis.com/stocks/avgo/history/)

Original class entry prices are from the supplied Portfolio Monitor export; no classmates’ data or code was copied. December weights assume equal initial dollars, using price-only growth (dividends excluded).


## December 14 final rubric cross-check
Earlier coverage/status statements are historical and superseded by the latest update: six individual series cover August 3–December 11 (derived August adjustment factors remain unverified), and all 16 holdings have 29 daily observations from November 2–December 11. Candidate screening now includes PG, KO and PEP correlations with the current-weight class and the other 15 holdings, using the 28 common daily returns. Correlations with full class: PG 0.175, KO 0.008, PEP 0.181. See `data/class-portfolio/class_candidate_correlations.csv`. No financial assumptions or student decision wording changed.

## December 14 publication cross-check — earnings, macro and portfolio
- Official Take-Two Q2 FY27 earnings release (Nov 9): https://ir.take2games.com/node/32676 . GAAP revenue $1,497.0M / $1,773.8M; gross profit $860.4M / $980.5M; operating losses $117.5M / $98.0M; net losses $54.0M / $133.9M (current/prior year). Gross and operating margins computed from these figures. Recurrent spending was 81% of bookings AND, separately, 81% of GAAP revenue.
- Fed Dec 9 target range 4.00–4.25% (+25 bp): https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm . Median end-2027 policy-rate projection 4.6%, September 4.1%: https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20261209.htm . Conditional projections, not WACC assumptions.
- PepsiCo October 8 Q3 release: https://www.sec.gov/Archives/edgar/data/77476/000007747626000050/q320268-kxexhibit991.htm . GAAP operating margin 16.9% vs 14.9%, core margin 16.9% vs 17.3%; food volume +1%, beverage volume +3%, North American beverage volume −2%.
- All three primary source pages accessed Dec 14, 2026 by AI for source cross-checking, not represented as the student's independent research.
- Added TTWO correlation with other 15 holdings (0.190) on the same 28-return recent class sample. No DCF assumptions, price observations, verdicts or allocations changed.
- Class portfolio uses recovered 16 distinct tickers and estimated weights; actual duplicated student positions are not independently confirmed. Longer price-history parameter requests were not accessible.
- Original exact Sep 1 valuation multiples and complete August–December class history still not recovered. The student confirmed that the supplied Excel workbook was the DCF template received from class. Student-authored verdict/log and source review remain independent-work requirements. Public video playback, duration and actual publication not verified.
