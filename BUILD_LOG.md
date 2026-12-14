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

At this development stage, August equity observations, full class portfolio weights and independently written student assessments were not supplied. On December 14, the student clarified that the supplied Excel workbook was the DCF template received from class. The exact date of the Moody’s action and some historical multiples remain unverified. At that stage the public website had not been deployed. GitHub Pages deployment succeeded on December 14; direct live browser rendering, external fonts and video playback still require a manual check.

Student review: add original source-access dates, corrections personally identified and personal reflections before representing this as a student-maintained build log.

## Class portfolio recovery and August extension
The supplied class-portfolio.zip is preserved in data/class-portfolio/ as its component files. All 16 holdings and Sep 1/Sep 9 snapshots are recovered; TTWO duplicate entry agrees exactly. Equal weights of 6.25% are inferred, not confirmed. Sep 1–9 class price return is +1.74%, equal initial dollars. 15 holdings lack the daily series needed for full class risk. No missing observations are fabricated. The class calculator accepts a complete 93-row CSV, requires consistent price convention, and simulates a historical replacement from acquisition, not a realized trade. For an immediate December trade current weights would need to be calculated. Sector exposure is an initial equal-weight scenario. Use class_prices_template.csv and original README for the Excel retrieval steps. The augmented six-series risk panel uses the separately retrieved August closes with September adjustment-factor alignment; verify corporate actions. All original valuation assumptions and verdicts are unchanged.

## Dec 14 class portfolio extension (AI-assisted)
Recovered 29 daily rows for each missing holding from public historical tables; built class-wide current-weight risk comparison, price-only holding-period snapshot and daily return heatmap. Earlier dates remain incomplete. All data and methods require student review.

### December 14 technical source cross-check (AI-assisted)
Added official quarterly GAAP margin calculations, December Fed policy decision and projections, PEP quarterly volume/core-margin evidence, and TTWO correlation with the other class holdings. No model assumptions or student decision wording changed. See SOURCES.md and AUDIT.md for evidence and remaining limitations.

## Final publication and decision review — December 14, 2026

AI-assisted retrospective summary of confirmed decisions and actual project actions. This is not a student-authored personal reflection or a substitute for the required independent log.

| Decision or development | Evidence and rationale documented in the project |
|---|---|
| Sell TTWO | Andres selected a $240 target based on assumed $10 forward EPS and a 24x multiple. That is 3.47% price upside at the December 11 close, compared with historical annualized volatility of 44.00%. He chose GTA VI Online's launch and recurrent consumer spending growth exceeding 20% year over year as the reconsideration trigger. |
| Select PEP | Andres selected a $155 target, informed by the $160.01 base DCF and approximately $151 multiple-based estimate. The selected peer comparison implies a 21.10% forward P/E discount. Coca-Cola and P&G had lower correlations with TTWO, so valuation and potential return, not correlation alone, informed the documented choice. |
| Forecast and stress-test | The approved bear/base/bull cases use 1%/3%/4.5% annual revenue growth and 14.5%/16%/17% operating margins, with WACC at 7.25%. The base assumptions are close to supplied Q3 organic growth (3.1%) and TTM margin (16.05%). These are assumptions rather than verified forecasts. The base value falls to $126.93 with a one-point WACC increase. Andres identified this as his greatest concern. |
| Portfolio impact | Andres chose full replacement of his TTWO position, not the entire class portfolio. The observed holding volatility comparison is 44.00% versus 22.28%. For the separate 28-return class sample, estimated fixed-weight volatility moves from 29.64% to 28.83% and beta from 0.992 to 0.968. The limited sample and estimated weights do not prove future diversification benefits. |
| Publication | Andres authorized the GitHub integration, uploaded the ZIP containing both Excel workbooks, and enabled GitHub Pages. AI assisted in transferring the text files, extracting and checksum-verifying the workbooks, correcting the class-template description, and checking successful deployment. |
| Risks and bear case | The student identified interest rates as his primary risk. AI proposed demand/pricing weakness and margin compression as risks two and three and drafted the evidence-based bear argument and counterargument. These additions are disclosed as AI-assisted analysis for student review. |

### Final technical verification

- Recalculated the four DCF values independently from the published assumptions: $114.76, $160.01, $185.89 and $126.93 for bear, base, bull and base plus one percentage point WACC. These match documented Excel caches; Excel was not rerun in this check.
- Recomputed the class risk estimates from the uploaded daily CSV and embedded estimated weights. The before/after volatility and beta matched the published values.
- Confirmed the repository includes both original Excel workbooks, the underlying datasets and documentation, and that the deployment containing the completed risk section succeeded.
- Remaining limitations: full-window daily class history, exact September 1 TTWO valuation multiples, incomplete daily Treasury observations, two original source dates and unconfirmed live video playback/duration. Source values and the class-template lineage have not all been independently verified by the student.

### Student reflection to complete personally

The student should add their own brief account of what they learned from the DCF sensitivity test, which AI suggestion they accepted or rejected and why, and which original sources they personally checked. No personal reflection, source access, or independent authorship is claimed on the student's behalf.
