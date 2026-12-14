# Catalyst Desk — Build log / development record
**Project:** Quantitative Finance EOS 2026  
**Student:** Andres  
**Compiled:** December 13, 2026  

AI-assisted reconstruction of the project development record, assembled from the conversation, supplied files and technical audits. Dates describe the project stages, not a claim of independent daily logging. This record is not a substitute for the student-maintained log required by the assignment.

## Development timeline

### December 9 — TTWO valuation and risk
Initial historical return, volatility, beta, peer multiples and reverse DCF work. The Dec. 9 valuation observations were retained as dated snapshots rather than represented as Dec. 11 values.

### December 11 — Website and model update
Updated the equity analysis through the December 11 close. The website framework linked the price series, risk measures and valuation calculations.

### December 12 — Candidate screening
Compared PepsiCo, Coca-Cola and Procter & Gamble using supplied historical prices and valuation evidence. Separated the acquisition window from the requested full August–December window.

### December 13 — PEP DCF and investment decision
Reviewed PepsiCo financial statements and challenged the forecast assumptions. Andres selected TTWO SELL ($240), PEP BUY ($155), and full replacement with PEP. He approved the three DCF scenarios and chose interest-rate sensitivity as his primary risk.

### December 13 — Website revisions and verification
Implemented the requested Miami Art Deco styling, Poiret One headings, the selected PepsiCo interview, and the supplied verdict. Reconciled cached spreadsheet outputs against independent calculations. Prepared a static repository with supporting files and source documentation.

## AI prompts (paraphrased, not verbatim)

- Compare volatility, beta and correlations of candidate investments.
- Build an interactive bear/base/bull DCF and WACC sensitivity test.
- Challenge growth, operating margins and discount-rate assumptions.
- Verify the website outputs against the spreadsheet and identify source inconsistencies.
- Apply the Miami Streamline design, change the heading font to Poiret One, embed the video and organize the GitHub repository.

## Corrections and checks

- **Price series and beta:** Adjusted prices were used for the return comparison. The short-window beta calculation was distinguished from Yahoo’s five-year monthly beta.
- **Reverse DCF:** An earlier formula issue was corrected; remaining cash-flow-definition and discount-rate limitations were documented rather than hidden.
- **Operating cash flow:** Corrected an earlier attribution of the free cash flow improvement to capital expenditure. Approximately 89% of the increase came from operating cash flow.
- **Recurring spending:** Corrected the denominator: TTWO recurrent consumer spending was 81% of bookings, not revenue.
- **Valuation assumptions:** The initial bull estimate of $274.86 fell to $185.89 after revising assumptions. Kept WACC constant across the final scenarios.
- **Credit and valuation sources:** Distinguished provider-specific multiples and dated observations. December 7 is the reported TTWO upgrade date, not a verified Moody’s action date.

## Source register and timing

- **Yahoo Finance:** Supplied adjusted price observations and external beta comparisons; direct access was limited during cross-checking.
- **Stock Analysis:** Financial statement figures and peer multiples; dates vary by observation. See source register.
- **SEC and company investor relations:** Earnings releases and credit evidence; see linked filings in SOURCES.md.
- **FRED:** Treasury yield observations; Dec. 10 rates released Dec. 11. Full daily series not supplied to this version.
- **PepsiCo video:** Selected interview: https://www.youtube.com/watch?v=kl3bj5eEQ-E; hosted playback and duration remain to be tested.

See [SOURCES.md](SOURCES.md) for exact links and available dates. Unknown original access dates are not invented.

## Model verification

| Scenario | Value per share |
|---|---:|
| Bear | $114.76 |
| Base | $160.01 |
| Bull | $185.89 |
| Base +1 percentage point WACC | $126.93 |

The independent calculations agree to the cent with the workbook’s cached results. See [MODEL_VERIFICATION.md](MODEL_VERIFICATION.md).

## Reflection reference

Andres identified DCF assumption sensitivity as a key lesson. The base value moves from $160.01 to $126.93 when WACC rises from 7.25% to 8.25%; the revised bull value is $185.89. These are supporting examples for his own reflection, not a claim that he independently wrote this entry.

## AI assistance and student decisions

ChatGPT and Claude assisted with coding, formulas, research and source cross-checking, technical audits, explanations, stress-testing and drafting portions of the verdict and supporting analysis. Andres provided research material, chose the investments, price targets, allocation and reconsideration trigger, and approved the final model assumptions. This record was assembled with AI assistance.

## Classmate acknowledgment

Brandon’s Treasury yield chart from an earlier market briefing inspired the credit and interest-rate chart.

## Limitations and remaining student work

At this development stage, August equity observations, full class portfolio weights and independently written student assessments were not supplied. On December 14, the student clarified that the supplied Excel workbook was the DCF template received from class. The exact date of the Moody’s action and some historical multiples remain unverified. The public website, external fonts and video playback have not been tested on a hosted URL.

Student review: add original source-access dates, corrections personally identified and personal reflections before representing this as a student-maintained build log.

## Class portfolio recovery and August extension
The supplied class-portfolio.zip is preserved in data/class-portfolio/ as its component files. All 16 holdings and Sep 1/Sep 9 snapshots are recovered; TTWO duplicate entry agrees exactly. Equal weights of 6.25% are inferred, not confirmed. Sep 1–9 class price return is +1.74%, equal initial dollars. 15 holdings lack the daily series needed for full class risk. No missing observations are fabricated. The class calculator accepts a complete 93-row CSV, requires consistent price convention, and simulates a historical replacement from acquisition, not a realized trade. For an immediate December trade current weights would need to be calculated. Sector exposure is an initial equal-weight scenario. Use class_prices_template.csv and original README for the Excel retrieval steps. The augmented six-series risk panel uses the separately retrieved August closes with September adjustment-factor alignment; verify corporate actions. All original valuation assumptions and verdicts are unchanged.

## Dec 14 class portfolio extension (AI-assisted)
Recovered 29 daily rows for each missing holding from public historical tables; built class-wide current-weight risk comparison, price-only holding-period snapshot and daily return heatmap. Earlier dates remain incomplete. All data and methods require student review.

### December 14 technical source cross-check (AI-assisted)
Added official quarterly GAAP margin calculations, December Fed policy decision and projections, PEP quarterly volume/core-margin evidence, and TTWO correlation with the other class holdings. No model assumptions or student decision wording changed. See SOURCES.md and AUDIT.md for evidence and remaining limitations.
