# Final merge audit — December 13, 2026

Base: supplied Miami Review deployment ZIP. Add-on: supplied Claude Final Addon ZIP. Claude’s separate revised repo was described in chat but not supplied, so its exact code, updated TTWO workbook and full daily Treasury data cannot be included or claimed as verified. The latest available Miami files were used, with the reported public/edit-mode behavior reproduced. Financial assumptions, source equity observations, original verdicts, Poiret One design and selected video preserved. No personal judgments or build log were fabricated.

| Requirement | Status |
|---|---|
| Verdict, targets, trigger | Supplied wording preserved; AI-assisted provenance remains. Independent authorship required by rubric. |
| Related video | Embedded, direct fallback; live playback and duration not verified. |
| Price chart | TTWO, PEP and SPY; Sep 1–Dec 11 acquisition series plus separate Aug 3–Dec 11 derived alignment for six series. |
| Risk and return | Short-window calculations; risk for the supplied holding only. |
| Business fundamentals | Three-year data/charts and AI-assisted evidence; student assessments incomplete. |
| Interactive DCF | Three scenarios; model values independently reconciled against workbook caches. Student confirmed that the supplied Excel workbook was the class DCF template; original blank-template structure has not been independently compared. |
| Credit and rates | Rating reporting date clarified; 1 pp stress; five Treasury observation points, not full daily series. |
| Portfolio impact | 100% PEP replacement reduces historical position volatility; hypothetical mix separately shown. All holdings recovered, inferred initial equal weights, incomplete daily class prices. |
| Model verification | Excel cache comparison and beta method explanation. No claim Excel was rerun. |
| Sources and build log | Source register and embedded AI-assisted development record (`BUILD_LOG.md`); independent student-maintained log URL not supplied. Source dates and values need student verification. |

Additional limitations: missing exact acquisition-date TTWO multiples (Sep 30 proxy); some historical peer dates and source transcriptions remain unconfirmed. No GitHub or Vercel account connection or actual hosted URL supplied. User must publish, verify external font and video, and submit. The technical notes do not replace the student-written verdict, risk ranking, build log or personal source verification.

## Local browser tests of merged version
Chromium rendered the actual merged HTML in memory (direct HTTP and file navigation were blocked by the test environment). All ten sections rendered; bear/base/bull and +1 pp WACC returned $114.76/$160.01/$185.89/$126.93. All four reconciliation rows matched. Scenario switching, invalid discount-rate guard, reset, 50%/100% portfolio controls, $240 target calculator, edit dialog, public-view CSS and desktop/390px layout passed. No uncaught JavaScript errors. Video iframe source confirmed; external playback and font loading were not tested. Relative file targets exist; hosted routing has not been tested.

## Build log integration
The supplied project record was reconstructed with AI assistance and embedded in Section 10, with a matching BUILD_LOG.md in the repository. No independent student authorship or source-access dates were inferred. Existing verdict, video, calculations and design were retained.

## Video player repair
Replaced eager iframe with click-to-load YouTube IFrame API player, explicit origin/referrer, local preview link, timeout/error fallback and official article link. No financial data or design outside the video section changed. Actual external video playback is not verified in this environment.

### In-page playback update
Standard click-to-play YouTube iframe replaces API-dependent initialization; local HTTP launcher added. Actual remote streaming is unverified because outbound access is blocked.

## Class portfolio recovery and August extension
The supplied class-portfolio.zip is preserved in data/class-portfolio/ as its component files. All 16 holdings and Sep 1/Sep 9 snapshots are recovered; TTWO duplicate entry agrees exactly. Equal weights of 6.25% are inferred, not confirmed. Sep 1–9 class price return is +1.74%, equal initial dollars. 15 holdings lack the daily series needed for full class risk. No missing observations are fabricated. The class calculator accepts a complete 93-row CSV, requires consistent price convention, and simulates a historical replacement from acquisition, not a realized trade. For an immediate December trade current weights would need to be calculated. Sector exposure is an initial equal-weight scenario. Use class_prices_template.csv and original README for the Excel retrieval steps. The augmented six-series risk panel uses the separately retrieved August closes with September adjustment-factor alignment; verify corporate actions. All original valuation assumptions and verdicts are unchanged.

Browser check of class update: ten sections rendered, $160.01 base DCF preserved, synthetic complete CSV accepted and slider recalculated, incomplete two-row CSV rejected, 390px viewport had no overflow, no uncaught JS errors. Synthetic data used only in test, not shipped as market data. External video/font not tested.

## Dec 14 class risk update
Supersedes the prior missing-class-risk status for the November 2–December 11 window only. 29 daily price rows and 28 returns across all 16 stocks, SPY and PEP. Full August–December class-wide risk remains unavailable. Current weights inferred from Sept 1 and Dec 11 price ratios, dividends excluded. Portfolio risk uses fixed estimated December weights; no future returns predicted.
{
  "start": "2026-11-02",
  "end": "2026-12-11",
  "observations": 29,
  "returns": 28,
  "before": {
    "volatility_pct": 29.644307825901173,
    "beta": 0.9915618121546649
  },
  "after": {
    "volatility_pct": 28.830483736605604,
    "beta": 0.9681725802056192
  },
  "pep_corr_class": 0.1814956912081717,
  "pep_corr_ex_tt": 0.11365879878892318,
  "ttwo_weight_pct": 6.8039298543995335,
  "class_since_purchase_price_return_pct": -1.6635642730559175
}

Browser check: system Chromium rendered all ten sections with outbound traffic blocked. Risk output agreed with independent Python values (29.64% to 28.83%, beta 0.992 to 0.968); zero replacement restores original risk; 17 tiles including PEP; date slider selects November 2; DCF base $160.01; 390px viewport without overflow; no uncaught JavaScript errors. Hosted playback/font not verified.


## December 14 final rubric cross-check
Earlier coverage/status statements are historical and superseded by the latest update: six individual series cover August 3–December 11 (derived August adjustment factors remain unverified), and all 16 holdings have 29 daily observations from November 2–December 11. Candidate screening now includes PG, KO and PEP correlations with the current-weight class and the other 15 holdings, using the 28 common daily returns. Correlations with full class: PG 0.175, KO 0.008, PEP 0.181. See `data/class-portfolio/class_candidate_correlations.csv`. No financial assumptions or student decision wording changed.

Final fresh Chromium check: ten sections render; desktop and 390px mobile layout; class allocation at 0% restores before-trade risk and 100% reproduces the verified after-trade metrics; date slider selects November 2. New candidate class comparison is based on matching observations from the existing candidate and class CSVs. External playback and font loading not tested; no publication performed.

## December 14 publication cross-check — earnings, macro and portfolio
- Official Take-Two Q2 FY27 earnings release (Nov 9): https://ir.take2games.com/node/32676 . GAAP revenue $1,497.0M / $1,773.8M; gross profit $860.4M / $980.5M; operating losses $117.5M / $98.0M; net losses $54.0M / $133.9M (current/prior year). Gross and operating margins computed from these figures. Recurrent spending was 81% of bookings AND, separately, 81% of GAAP revenue.
- Fed Dec 9 target range 4.00–4.25% (+25 bp): https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm . Median end-2027 policy-rate projection 4.6%, September 4.1%: https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20261209.htm . Conditional projections, not WACC assumptions.
- PepsiCo October 8 Q3 release: https://www.sec.gov/Archives/edgar/data/77476/000007747626000050/q320268-kxexhibit991.htm . GAAP operating margin 16.9% vs 14.9%, core margin 16.9% vs 17.3%; food volume +1%, beverage volume +3%, North American beverage volume −2%.
- All three primary source pages accessed Dec 14, 2026 by AI for source cross-checking, not represented as the student's independent research.
- Added TTWO correlation with other 15 holdings (0.190) on the same 28-return recent class sample. No DCF assumptions, price observations, verdicts or allocations changed.
- Class portfolio uses recovered 16 distinct tickers and estimated weights; actual duplicated student positions are not independently confirmed. Longer price-history parameter requests were not accessible.
- Original exact Sep 1 valuation multiples and complete August–December class history still not recovered. Student confirmed on December 14 that the supplied Excel workbook was the DCF template received from class. Student-authored verdict/log and source review remain independent-work requirements. Public video playback, duration and actual publication not verified.

Final Chromium check: local HTTP navigation was blocked by the environment; the exact HTML was rendered in memory. Ten sections, new earnings/Fed data, $160.01 base DCF, TTWO rest correlation 0.190, class risk before/after and zero-weight reset all rendered as expected. No uncaught JS errors, no horizontal overflow at 1440px or 390px. Remote playback and fonts remain unverified.
