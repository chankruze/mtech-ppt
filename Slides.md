# IPO Radar: Pre-Dissertation Presentation (slide content)

How to use this file in PowerPoint:

- Each `## Slide N` block is one slide.
- **Title** is the slide title, **On slide** is the text to put on the slide, and **Visual** names the image in `assets/` to insert.
- **Speaker notes** go in the notes pane, so you can say more than the slide shows.
- Keep 3–6 bullets per slide. The notes carry the detail.

Suggested theme (it matches the sample deck): dark title bar with a coloured slide title, white content area, a sans-serif font (Calibri or Segoe UI), 28–32 pt titles, 18–20 pt bullets. Charts use blue (#2A78D6) for the model and orange (#EB6834) for baselines/GMP. Keep that pairing on every slide.

---

## Slide 1: Title

**On slide**
- **IPO Radar: A Data Pipeline and Calibrated Forecasting System for Indian Mainboard IPOs**
- Project Guide: Mr. Sibananda Behera, Course Coordinator
- Submitted by: Chandan Kumar Mandal (2507289004)
- MASTER OF TECHNOLOGY IN COMPUTER SCIENCE AND ENGINEERING (ARTIFICIAL INTELLIGENCE AND MACHINE LEARNING)
- TRIDENT ACADEMY OF TECHNOLOGY, BHUBANESWAR

**Visual:** college logo (top-left), as in the sample deck.

**Speaker notes:** Good morning. My pre-dissertation project is IPO Radar, a system that collects public data on Indian IPOs, analyses it, and produces daily forecasts of how an IPO will list and perform, with honest uncertainty and a measured track record.

---

## Slide 2: Overview

**On slide** (two columns)
- Abstract · Introduction · Problem Statement · Objectives
- Literature Survey · Research Gaps
- Methodology · System Architecture · Data
- Algorithms: Conformal Quantile Regression, GMP Blend, Calibration
- Implementation · Testing
- Results · Performance Analysis · Case Study
- Comparison with Existing Solutions
- Conclusion · Future Scope · References

**Speaker notes:** This is the flow of the talk: the problem and the literature first, then how the system is built, then results with their limitations, then the dissertation plan.

---

## Slide 3: Abstract

**On slide**
- Indian IPO information is scattered across exchanges, 300–600-page offer documents (RHPs) and an unofficial grey-market premium (GMP)
- IPO Radar: an automated pipeline over **4 public sources**, with **501 IPOs (Oct 2019–Nov 2026)** and **3.7 M price bars**
- Interpretable models (ridge, conformalized quantile regression, learned GMP blend, logistic), adopted **only if they beat every baseline out of sample**
- Listing price: **MAE 12.9 vs 14.8 for GMP (−13%)**, 86% direction, calibrated 80% intervals
- P(listing below issue): **Brier 0.124 vs 0.157** for the base rate
- Runs daily on a local server: PDF report, Telegram/Slack messages, dashboard, exportable models

**Speaker notes:** The key idea is honest evaluation. Every number I will show comes from walk-forward testing on IPOs the model had not seen. I will also show where the model does not help, which matters as much as where it does.

---

## Slide 4: Introduction

**On slide**
- IPOs are popular with retail investors in India, and many issues are subscribed many times over
- Listing gains are positive **on average**, but the spread is wide: median close **+12%**, yet **27% closed below the issue price** (our data, n = 475)
- An investor needs the **chance of a loss** and the **range** of outcomes, not just an average
- Existing tools show data (GMP, subscription), but no measured forecasts or uncertainty
- Goal: one verifiable record per IPO, with calibrated forecasts and a public track record

**Visual:** `assets/figures/fig4_2_listing_gain_distribution.png` (right half of the slide)

**Speaker notes:** This histogram is the motivation. Most IPOs list higher, but one in four closes below the price you paid, so a single number such as the GMP or an average gain is not enough.

---

## Slide 5: Problem Statement

**On slide**
Design, build and evaluate an automated system that produces **honest, verifiable, probabilistic forecasts** of the listing-day and post-listing returns of Indian mainboard IPOs, **from public data only**.

Sub-problems:
- No official API: collect lawfully from exchange, regulator and aggregator sources
- Conflicting, changing values across sources
- Fundamentals locked in long PDFs (varying scales and bases)
- **Look-ahead bias** in features and training
- **Calibrated** intervals and loss probabilities
- Unattended daily operation on modest hardware

**Speaker notes:** The hardest parts were not the models. They were making sure the data is correct and point-in-time, and that the evaluation contains no hidden leakage.

---

## Slide 6: Objectives

**On slide**
1. **Reliable data pipeline:** polite collectors, raw snapshots, reconciliation
2. **Document intelligence:** extract and verify RHP financials, peer valuation, citation-checked AI reading
3. **Calibrated forecasting:** 7 horizons (listing → 12 months), 80% intervals, P(below issue)
4. **Honest evaluation:** walk-forward, reproducible backtests, live outcome tracking
5. **Delivery:** daily PDF and messages, dashboard, shareable model artifacts

**Speaker notes:** Each objective maps to a part of the system I will show. The evaluation objective connects them all: nothing is adopted unless it is measured.

---

## Slide 7: Literature Survey

**On slide** (table)

| Area | Key works | Takeaway |
|---|---|---|
| IPO underpricing | Ibbotson 1975; Rock 1986; Ritter 1991; Loughran & Ritter 1995 | Positive first-day mean, long-run underperformance |
| Indian IPOs | Krishnamurti & Kumar 2002; Ghosh 2005; Sahoo & Rajib 2010; Neupane & Poshakwale 2012 | Large listing gains; subscription matters |
| Grey markets | Löffler et al. 2005; Cornelli et al. 2006 | Pre-IPO prices are informative → GMP as baseline |
| ML for IPOs | Reber et al. 2005; Quintana et al. 2005; Baba & Sevil 2020 | Point forecasts, offline, rarely benchmarked |
| Uncertainty | Koenker & Bassett 1978; Vovk et al. 2005; Romano et al. 2019; Platt 1999 | Quantile regression, conformal intervals, calibration |
| Evaluation | Bergmeir & Benítez 2012; López de Prado 2018 | Time-ordered testing; avoid leakage |

**Speaker notes:** Finance tells us what drives listing gains. The pre-IPO market literature tells us GMP is a strong benchmark. Machine learning studies exist, but they are offline and report point forecasts. The conformal prediction literature gives the tool for honest intervals.

---

## Slide 8: Research Gaps

**On slide**
- No **deployed** system that forecasts new IPOs and publishes its own accuracy
- **Point forecasts** only, with no calibrated intervals or loss probabilities
- The market's own estimate (**GMP**) is not used as a benchmark
- **Look-ahead leakage** from random splits and unobservable long-horizon labels
- **Unverified fundamentals**, with LLM extraction that can invent numbers
- Little attention to **missing data and regime drift**

**Speaker notes:** These six gaps define the contributions. In particular, a model that cannot beat GMP has no practical value, so I treat GMP as the bar to clear.

---

## Slide 9: Methodology

**On slide** (diagram only, with 1-line caption)
- Collect → Reconcile → Extract and verify → Point-in-time features → Candidate models → Walk-forward evaluation → Select and calibrate → Forecast and assess → Report → Track outcomes → (weekly) retrain

**Visual:** `assets/figures/fig3_6_methodology.png`

**Speaker notes:** This mirrors the methodology slide in a standard project deck, but note the loop at the end: every week the system retrains on the outcomes it has tracked and re-runs the backtest, so its accuracy is continuously re-measured.

---

## Slide 10: System Architecture

**On slide**
- 4 layers: **sources → ingestion → analysis engines → outputs**
- PostgreSQL 16: 41 tables, 31 migrations, append-only histories
- Modular monolith in Python (~24 k lines), CLI jobs plus a web app

**Visual:** `assets/figures/fig3_1_architecture.png`

**Speaker notes:** Collectors never touch the database. They return typed results that the ingestion service stores, along with the raw response. The engines then read the stored data, and the outputs only display what is stored, so a report can never say more than the evidence.

---

## Slide 11: Data Sources and Dataset

**On slide**
- **BSE** (official subscription, documents) · **SEBI** (RHP PDFs) · **NSE archives** (prices, announcements) · **InvestorGain** (GMP, unofficial)
- Rate limits; **stop on 403/429/CAPTCHA**; no bypassing; Groww excluded by its terms
- 501 IPOs · 238 k PDF pages · 130 k financial facts (94.3% of checks pass)
- Outcomes: listing open/close, 5 sessions, 30/90/180/365 days, **corporate-action adjusted**

**Visual:** `assets/figures/fig4_1_ipos_per_year.png` and `assets/figures/fig4_3_feature_coverage.png` side by side

**Speaker notes:** Note the feature coverage chart: GMP exists for only 45% of historical IPOs, and fundamentals for at most 40%. The models must treat "missing" as information, and this explains some of the results later.

---

## Slide 12: Proposed Approach: Point-in-Time Features and Walk-Forward Testing

**On slide**
- Prediction time = **eve of listing**; every feature dated **before** the listing day
- Features: GMP %, subscription (final only), issue size, OFS %, P/E, Nifty momentum and volatility, IPO-market heat, fundamentals (optional)
- Expanding window, test blocks of 30 IPOs
- Train only on outcomes **observable before** each test block (a 12-month return is known a year later)

**Visual:** `assets/figures/fig3_7_walk_forward.png`

**Speaker notes:** I found this leak in my own first version: long-horizon outcomes were used before they existed. Fixing it reduced the 12-month test set from 233 to 143 IPOs and lowered the coverage from 75% to 70%. Published studies with random splits likely overstate accuracy for the same reason.

---

## Slide 13: Algorithms: Conformalized Quantile Regression and GMP Blend

**On slide**
- **Quantile regression** (10th/50th/90th lines, IRLS): the interval adapts to each IPO
- **Conformalized** (Romano et al. 2019): widen by the held-out error quantile → target 80% coverage
- **Group margins:** IPOs with and without a GMP quote get different margins
- **Blend:** move the median toward the GMP-implied gain by a weight *w* ∈ {0, .25, .5, .75, 1} **learned on held-out IPOs**
- Plus baselines (mean, GMP, valuation), ridge, logistic P(below issue), and `+fund` variants

**Visual:** small code box with `_blended()` from report Listing 3.2, or a simple drawing: quantile band → shifted toward the GMP diamond

**Speaker notes:** The blend was added after a live failure. Foodlink's GMP collapsed from ₹21 to ₹1, but the quantile model still said +18%, because most training IPOs predate GMP data. The blend learns how much to trust GMP; for the listing price it currently chooses full weight.

---

## Slide 14: Model Selection and Calibration

**On slide**
- **Adoption rule:** a candidate is used only if its out-of-sample MAE beats **every** baseline
- **Per-horizon inputs:** fundamentals kept only where they help (adding them everywhere raised the listing MAE from 15.0 to 19.1)
- **Interval widening:** if coverage < 75%, try the 85%/90% levels; adopt the narrowest reaching 78% at ≤ 5% MAE cost
- **Platt scaling** for P(below issue): adopted only if it lowers the out-of-sample Brier score
- Calibration status shown on every forecast: *calibrated / biased / miscalibrated*

**Speaker notes:** Every correction is itself tested out of sample. Widening passed the test and was adopted. Platt scaling failed it and was rejected. I report both.

---

## Slide 15: Implementation: Pipeline, Reports and Dashboard

**On slide**
- Daily 12-step pipeline on server cron: retries, timeouts, catch-up runs
- PDF report with charts (GMP history; forecast vs issue price with intervals)
- One Telegram/Slack message per open or upcoming IPO
- Dashboard (FastAPI, HTTPS, login, CSRF): Today, IPO detail, Performance, Models
- Each trained model exported as JSON plus a standalone `predictor.py`

**Visual:** `assets/screenshots/daily_report_charts.png` (left) and a dashboard screenshot (right; see README for the shot list)

**Speaker notes:** The report shows the 80% interval as a bar, the forecast as a dot and the GMP-implied gain as a diamond. GMP is always labelled unofficial, and every output carries a not-investment-advice disclaimer.

---

## Slide 16: Testing

**On slide**
- **794 automated tests**: 594 unit + 200 integration on PostgreSQL; ruff + mypy `--strict`
- **Leakage tests:** features unchanged by post-listing data; folds use only observable outcomes
- **Reproducibility:** each backtest stores the code version, dataset hash and every prediction; exported models predict exactly like live ones
- **Safety:** stop on 403/CAPTCHA; secrets redacted; no certainty language; the engine never approves every IPO; no spam for old listings

**Visual:** small table of 5–6 test cases from report Table 4.2

**Speaker notes:** Beyond normal software tests, I test the evaluation itself, because a leak there would make every result meaningless.

---

## Slide 17: Results: Accuracy per Horizon

**On slide**
- Adopted model **beats every baseline at all 7 horizons** (out of sample)
- Listing price **12.9 vs 14.8** (GMP) · 5 sessions **19.9 vs 26.6** · 30 days **24.7 vs 30.6**
- 6- and 12-month forecasts are **too optimistic** (bias +18 and +27): labelled *biased*, not used for decisions

**Visual:** `assets/figures/fig5_1_mae_by_horizon.png`

**Speaker notes:** The short horizons are useful. The long horizons beat the average but are systematically optimistic, consistent with the long-run IPO underperformance in the literature and with a regime change after 2021, so the system flags them instead of hiding them.

---

## Slide 18: Results: Calibration

**On slide**
- 80% intervals: **82–88%** coverage up to 30 days
- 3 and 6 months covered only 72% → widened: **82%** (90% level) and **79%** (85% level), MAE unchanged
- P(below issue): **Brier 0.124 vs 0.157**; calibrated below 30%, over-confident above 50%
- **Platt scaling: 0.136 → rejected** (no out-of-sample gain)

**Visual:** `assets/figures/fig5_3_coverage.png` (left) and `assets/figures/fig5_5_calibration.png` (right)

**Speaker notes:** Conformal guarantees assume the future looks like the past, and markets drift. So the system measures coverage out of sample and fixes it only where that measurement supports the fix.

---

## Slide 19: Performance Analysis: Where the Model Helps

**On slide**
- 2023–24: model **19–22** vs GMP **26** (many IPOs had no GMP quote)
- 2025–26: model ≈ GMP (**7.6 vs 7.0**, **7.5 vs 7.6**): with complete GMP, no point-estimate gain
- Small issues (< ₹250 Cr): model **worse** than GMP (17.1 vs 15.4)
- The value added: forecasts **without GMP**, calibrated **intervals** and **loss probability**, and later horizons

**Visual:** `assets/figures/fig5_6_mae_by_year.png`

**Speaker notes:** This is the most important honest finding. The 13% headline gain comes mainly from IPOs without a GMP quote. When GMP exists, the model's median equals it, so the model adds the interval and the probability, not a better point estimate.

---

## Slide 20: Case Study: Foodlink F&B (listed 3 Dec 2026)

**On slide**
- GMP (unofficial): ₹21 on 23 Nov → about ₹1 by 29 Nov
- Old model: +18 to +24% → after the blend and group margins: about +1%
- **Last forecast +0.52% (₹191.99); actual open ₹192 (+0.52%)**, inside the interval
- Miss: P(below issue) = 96% → motivated the calibration test (Slide 18)

**Visual:** `assets/figures/fig5_8_foodlink_case.png`

**Speaker notes:** One case proves nothing statistically, but it shows the improvement loop: a live failure led to a change, the change was tested out of sample, and only then deployed.

---

## Slide 21: Comparison with Existing Solutions

**On slide** (table; ✓ yes, ✗ no, ~ partial)

| Capability | Aggregators | Broker apps | Research notes | Academic models | **IPO Radar** |
|---|---|---|---|---|---|
| GMP and subscription | ✓ | ~ | ~ | ✗ | ✓ (labelled unofficial) |
| Verified RHP financials | ~ | ~ | manual | db data | ✓ (94.3% checks pass) |
| Listing forecast with interval | ✗ | ✗ | ✗ | point only | ✓ |
| Loss probability | ✗ | ✗ | ✗ | rare | ✓ |
| Walk-forward, reproducible | ✗ | ✗ | ✗ | rare | ✓ |
| Tracks own accuracy | ✗ | ✗ | ✗ | ✗ | ✓ |
| Exportable model | ✗ | ✗ | ✗ | ~ | ✓ |

**Speaker notes:** Against the market's own estimate, GMP, the model is 13% better overall, 16–43% better for mid-sized and larger issues, and about equal when GMP data is complete.

---

## Slide 22: Conclusion

**On slide**
- Built an auditable, lawful pipeline over 4 public sources, without an official API
- Verified financial extraction from offer documents
- Models beat every baseline at all horizons, out of sample; intervals calibrated after measured widening
- Honest limits: no gain over GMP when GMP is complete; long horizons biased; small issues
- Runs daily as a service: reports, alerts, dashboard, exportable models

**Speaker notes:** The lesson for data science is that careful data engineering and honest evaluation matter as much as the model. A simple model with calibrated uncertainty and a measured record is more useful than a complex one that was never tested on new data.

---

## Slide 23: Future Scope (Dissertation Phase)

**On slide**
- Better loss probabilities: isotonic calibration, features for GMP near zero
- Drift: recency weighting, regime indicators, **adaptive conformal inference**
- Long horizons: excess-return targets, quarterly results (XBRL), lock-in events
- Gradient boosting and random forests under the same adoption rule
- Explainability per IPO; SME and BSE-only IPOs; OCR for scanned pages
- **Several months of live evaluation** compared with the backtest

**Speaker notes:** The dissertation phase will focus on the two weaknesses found here, the over-confident loss probability and the drift at long horizons, and on reporting a live track record alongside the backtest.

---

## Slide 24: References

**On slide** (smaller font; list the 8–10 most cited, full list in the report)
1. J. R. Ritter, "The long-run performance of initial public offerings," *J. Finance*, 46(1), 1991.
2. K. Rock, "Why new issues are underpriced," *J. Financial Economics*, 15, 1986.
3. G. Löffler, P. F. Panther, E. Theissen, "Who knows what when? The information content of pre-IPO market prices," *J. Financial Intermediation*, 14(4), 2005.
4. F. Cornelli, D. Goldreich, A. Ljungqvist, "Investor sentiment and pre-IPO markets," *J. Finance*, 61(3), 2006.
5. S. Neupane, S. S. Poshakwale, "Transparency in IPO mechanism," *J. Banking & Finance*, 36(7), 2012.
6. B. Baba, G. Sevil, "Predicting IPO initial returns using random forest," *Borsa Istanbul Review*, 20(1), 2020.
7. R. Koenker, G. Bassett, "Regression quantiles," *Econometrica*, 46(1), 1978.
8. Y. Romano, E. Patterson, E. Candès, "Conformalized quantile regression," *NeurIPS*, 2019.
9. J. Platt, "Probabilistic outputs for support vector machines…," *Advances in Large Margin Classifiers*, 1999.
10. M. López de Prado, *Advances in Financial Machine Learning*, Wiley, 2018.

---

## Slide 25: Thank You

**On slide**
- Thank You
- Questions?
- (optional) Disclaimer line: *Research project; not investment advice. GMP is unofficial and speculative.*

---

## Likely viva questions and short answers

- **Why not deep learning?** About 500 IPOs, many with missing features, and a server that can't run NumPy. Simple regularised models are competitive at this sample size and interpretable. Boosting is planned under the same adoption rule.
- **Isn't the model just copying GMP?** For the listing price when a GMP quote exists, yes: the learned weight is 1.0, and the report says so. Its value is the forecast without GMP, the calibrated interval, the loss probability and the later horizons (Slide 19).
- **How do you know there is no leakage?** Features use only data dated before listing, and tests check that post-listing data can't change them. Folds train only on outcomes observable before each test block. Backtests store the code version and dataset hash, so they can be re-run exactly.
- **Why is the 80% interval sometimes 88%?** It is conservative at short horizons. Under-coverage is the riskier error, so the system corrects only under-coverage (below 75%).
- **Is scraping legal?** Only public endpoints are used, within each site's terms and rate limits. The system stops on any access denial and never bypasses protections. Groww was excluded because of its terms, and NSE's protected website is not used (only its public archives).
- **What happens when the model is wrong?** Every forecast is scored against the actual outcome. Weekly and monthly reports publish the live record, and horizons that become biased are labelled and excluded from decisions.
