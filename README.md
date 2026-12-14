# Catalyst Desk — Quantitative Finance EOS 2026

Miami Streamline briefing. Open `index.html` locally, or publish the repository root as a static site. No build step, npm install, backend or login is needed. Financial data is frozen as of December 11, 2026.

## Publish using GitHub Pages
1. Extract this ZIP. Create a public repository at https://github.com/new (e.g. catalyst-desk-eos).
2. Upload the **contents** of this folder, not the ZIP itself. Keep index.html at the repository root and preserve data/ and spreadsheets/. Commit to main.
3. Settings → Pages → Build and deployment → Deploy from a branch → main → /(root) → Save.
4. Open the generated public Pages URL and check video playback, font loading and DCF controls. The site should open without login. Alternatively import the repository at https://vercel.com/new using the Other framework preset (no build command); vercel.json sets the referrer policy.

## Before publication
Open locally or append `?edit=1` to the hosted URL to access editing controls. The AI-assisted development record is included in Section 10 and `BUILD_LOG.md`. Add your own student-maintained log URL and personal assessments under Student inputs, save, then use Export site to replace index.html in GitHub. Local browser changes alone do not update the published file. Editing controls are hidden on the normal public view; DCF scenario controls remain interactive. Do not misrepresent AI-assisted work as your own. The supplied verdict wording is preserved with its provenance disclosure. See AUDIT.md for limitations. The student confirmed that the supplied Excel workbook was the DCF template received from class.

## Contents
- index.html: standalone site, styling, embedded data and calculations
- data/: original candidate CSV plus aligned equity and observed Treasury point exports
- spreadsheets/: original TTWO and PEP workbooks (unchanged)
- MODEL_VERIFICATION.md: independent calculation and Excel cache reconciliation
- REASONING_REFERENCE.md: AI-assisted evidence and stress-test notes
- SOURCES.md: source register and dates
- AUDIT.md: remaining limitations and technical test results
- BUILD_LOG.md: AI-assisted development record, also embedded in Section 10

Submission: send public website URL and repository URL, actual personal build log link and the DCF workbook if required. Deadline December 14, 2026 at 11:30 AM.

## Video playback
The standard YouTube iframe is inserted directly on click, without requiring the external IFrame JavaScript API. The published HTTP(S) website sends the normal browser referrer. Playback depends on YouTube allowing the video to be embedded and the viewer's network/browser allowing the request. Local file previews cannot supply a reliable HTTP referrer.

**Mac local preview:** unzip this folder, open Terminal, type `cd ` (with a trailing space), drag the extracted folder into Terminal and press Return. Run `python3 -m http.server 8000 --bind 127.0.0.1`, then open http://localhost:8000 in Chrome or Safari. Press Play video in section 2. Alternatively run the included `Open_Catalyst_Desk.command` from Terminal using `bash` followed by its path. Stop the server with Control-C. On GitHub Pages or Vercel, no local server is required. If the embedded player fails, try the reload button or direct YouTube link. Actual streaming has not been verified in the restricted test environment.

## Class portfolio recovery and August extension
The supplied class-portfolio.zip is preserved in data/class-portfolio/ as its component files. All 16 holdings and Sep 1/Sep 9 snapshots are recovered; TTWO duplicate entry agrees exactly. Equal weights of 6.25% are inferred, not confirmed. Sep 1–9 class price return is +1.74%, equal initial dollars. 15 holdings lack the daily series needed for full class risk. No missing observations are fabricated. The class calculator accepts a complete 93-row CSV, requires consistent price convention, and simulates a historical replacement from acquisition, not a realized trade. For an immediate December trade current weights would need to be calculated. Sector exposure is an initial equal-weight scenario. Use class_prices_template.csv and original README for the Excel retrieval steps. The augmented six-series risk panel uses the separately retrieved August closes with September adjustment-factor alignment; verify corporate actions. All original valuation assumptions and verdicts are unchanged.

## Latest class analysis
Section 8 now contains built-in class-wide risk and date-slider heatmap using November 2–December 11. No upload required. Full August–December importer remains optional. See source and audit notes.


## December 14 final rubric cross-check
Earlier coverage/status statements are historical and superseded by the latest update: six individual series cover August 3–December 11 (derived August adjustment factors remain unverified), and all 16 holdings have 29 daily observations from November 2–December 11. Candidate screening now includes PG, KO and PEP correlations with the current-weight class and the other 15 holdings, using the 28 common daily returns. Correlations with full class: PG 0.175, KO 0.008, PEP 0.181. See `data/class-portfolio/class_candidate_correlations.csv`. No financial assumptions or student decision wording changed.

## Latest update
Publication version includes official GAAP earnings and macroeconomic evidence. All earlier status descriptions are historical; see the final dated section of AUDIT.md. The site remains a static website ready for upload, not a deployed URL.
